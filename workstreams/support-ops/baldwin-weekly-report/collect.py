"""Reduce saved Intercom search_conversations pages to one market's conversations.

search_conversations returns full conversation objects, too large to read in
context, so each run saves the pages to files and runs this script on them.
It keeps the market's conversations started in the window, plus any tracker
tickets, and writes one small JSON file with only the fields the report uses.
The market is Baldwin unless --market says otherwise (crmls or rls); the
Baldwin, CRMLS and NYC/RLS weekly trends reports all use this script.

Usage:
  python3 -I collect.py [--market baldwin|crmls|rls] --start EPOCH --end EPOCH --out OUT.json PAGE.json [PAGE.json ...]

A page file may be the raw tool result ({"conversations": [...]}) or a saved
copy wrapping it. --start and --end are Unix seconds; a conversation counts
when start <= created_at < end.
"""

import argparse
import html
import json
import re
from collections import Counter

BALDWIN_VIP_TEAM = 10945385
MLS_STAFF_DOMAIN = "baldwinrealtors.com"

# CRMLS and NYC/RLS, read from the Dec 5 to 11, 2026 week. A conversation counts
# when its MLS attribute is the market's, or when the attribute is blank or
# "Test / Internal" and it went to one of the market's teams, ran through the
# market's Fin workflow, or came from the MLS staff email domain. MLS staff
# ratings never count toward sentiment.
MARKETS = {
    "crmls": {"name": "CRMLS", "teams": {12008067, 12008058},
              "workflow": "crmls", "staff_domain": "crmls.org"},
    "rls": {"name": "RLS", "teams": {11207980},
            "workflow": "nyc perchie", "staff_domain": "rebny.com"},
}
APP = "https://app.intercom.com/a/inbox/trq7czv5/inbox/conversation/"


def strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def subject_key(s):
    # "Re: Challenge accepted: ..." and "RE: [EXTERNAL] Challenge accepted: ..." group together.
    s = strip(s).lower()
    s = re.sub(r"^((re|fw|fwd|automatic reply)\s*:\s*|\[external\]\s*)+", "", s)
    return s.strip()


def is_baldwin(c):
    ca = c.get("custom_attributes") or {}
    if ca.get("MLS") == "Baldwin":
        return True
    if c.get("team_assignee_id") == BALDWIN_VIP_TEAM:
        return True
    if "baldwin" in ((c.get("ai_agent") or {}).get("source_title") or "").lower():
        return True
    return MLS_STAFF_DOMAIN in ((c.get("source") or {}).get("author") or {}).get("email", "")


def sender_email(c):
    return (((c.get("source") or {}).get("author") or {}).get("email") or "").lower()


def is_market(c, m):
    ca = c.get("custom_attributes") or {}
    mls = ca.get("MLS")
    if mls == m["name"]:
        return True
    if mls not in (None, "", "Test / Internal"):
        return False
    if c.get("team_assignee_id") in m["teams"]:
        return True
    if m["workflow"] in ((c.get("ai_agent") or {}).get("source_title") or "").lower():
        return True
    return sender_email(c).endswith("@" + m["staff_domain"])


def load(paths):
    convs = {}
    for p in paths:
        with open(p) as f:
            d = json.load(f)
        d = d.get("content", d) if isinstance(d, dict) else d
        for c in d.get("conversations", []):
            convs[c["id"]] = c
    return convs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--market", choices=["baldwin"] + sorted(MARKETS), default="baldwin")
    ap.add_argument("--start", type=int, required=True)
    ap.add_argument("--end", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("pages", nargs="+")
    a = ap.parse_args()

    convs = load(a.pages)
    if a.market == "baldwin":
        member, staff_domain, label = is_baldwin, MLS_STAFF_DOMAIN, "Baldwin"
    else:
        m = MARKETS[a.market]
        member, staff_domain, label = (lambda c: is_market(c, m)), m["staff_domain"], m["name"]
    in_window = [c for c in convs.values() if not c.get("ticket") and a.start <= c["created_at"] < a.end]
    # Replies to an email campaign often arrive without the MLS attribute,
    # so a subject that 3 or more of the market's conversations share pulls in the rest.
    market_subjects = Counter(subject_key((c.get("source") or {}).get("subject"))
                              for c in in_window if member(c))
    campaign_keys = {s for s, n in market_subjects.items() if s and n >= 3}

    out, trackers = [], []
    for c in convs.values():
        ca = c.get("custom_attributes") or {}
        if c.get("ticket"):
            if "Tracker" in (c["ticket"].get("ticket_type") or ""):
                trackers.append({
                    "id": c["id"], "type": c["ticket"]["ticket_type"], "state": c["ticket"].get("state"),
                    "title": ca.get("_default_title_"), "jira": ca.get("jira_issue_key"),
                    "reports": ca.get("Customer reports"), "created_at": c["created_at"],
                    "linked": [o["id"] for o in c["linked_objects"]["data"] if o["type"] == "conversation"],
                })
            continue
        src = c.get("source") or {}
        if not (a.start <= c["created_at"] < a.end):
            continue
        if not (member(c) or subject_key(src.get("subject")) in campaign_keys):
            continue
        author_email = (src.get("author") or {}).get("email") or ""
        rating = (c.get("conversation_rating") or {}).get("rating")
        ai = c.get("ai_agent") or {}
        out.append({
            "id": c["id"],
            "url": APP + c["id"],
            "created_at": c["created_at"],
            "state": c["state"],
            "type": ca.get("Type of Request"),
            "part": ca.get("Part of the Platform"),
            "title": c.get("title") or ca.get("AI Title"),
            "subject_key": subject_key(src.get("subject")),
            "from_mls_staff": staff_domain in author_email,
            # MLS staff ratings are not reliable, so they never count toward sentiment.
            "member_rating": None if staff_domain in author_email else rating,
            "fin_state": ai.get("resolution_state"),
            "teammate_replied": bool((c.get("statistics") or {}).get("first_admin_reply_at")),
            "jira_link": ca.get("Jira Ticket Link"),
            "linked_tickets": [o["id"] for o in c["linked_objects"]["data"] if o["type"] == "ticket"],
            "snippet": strip(src.get("body"))[:200],
        })

    campaigns = Counter(o["subject_key"] for o in out if o["subject_key"] in campaign_keys)
    for o in out:
        o["campaign"] = o["subject_key"] if o["subject_key"] in campaign_keys else None

    with open(a.out, "w") as f:
        json.dump({"start": a.start, "end": a.end, "conversations": out,
                   "campaigns": campaigns, "trackers": trackers}, f, indent=1)
    test = sum(1 for o in out if o["type"] == "Internal / Test / Spam")
    print(f"{len(out)} {label} conversations ({test} test or spam), "
          f"{len(campaigns)} campaign subject(s), {len(trackers)} tracker tickets")


if __name__ == "__main__":
    main()

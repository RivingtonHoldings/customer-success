"""Chart and text requests for the enhanced weekly support trends deck.

The CRMLS and NYC/RLS weekly decks are copies of "Support trends template,
enhanced (CRMLS and NYC/RLS)" (Google Slides 1kpI5zEvWwGADs063cH1D0Emtv1zKTA9lKTWDbftwXDM),
built on December 16, 2026 from the CRMLS deck that Google Slides' "Enhance this
slide" restyled: dark slides, rounded card images behind each chart, white Inter
text, mint accent. This script draws the three charts inside those cards and
fills the text placeholders. It replaces `slide_data.py shapes` for those decks;
`slide_data.py data` still computes the numbers.

Usage:
  python3 -I deck_shapes.py --data SLIDE_DATA.json --market "CRMLS" \
      --obs "line 1" "line 2" "line 3" "line 4" > REQUESTS.json

Output: {"text": [...], "daily": [...], "trend": [...], "types": [...]}.
Send "text" first (replaceAllText only, no revision guard needed), then each
chart batch in its own update_presentation call, each guarded by a fresh
revisionId.

Rules kept from the team's feedback:
- Themes chart lists only themes with a conversation in either week (at most 5).
- With no earlier week, the themes chart shows this week alone, with no empty
  "earlier week" series.
- The busiest day is drawn in the mint accent; other days in blue.
"""
import argparse
import json

SLIDE1, SLIDE2 = "h5fd9f7b563dd3a42_0_461", "h5fd9f7b563dd3a42_0_229"


def rgb(r, g, b):
    return {"red": r, "green": g, "blue": b}


WHITE = rgb(0.980, 0.992, 0.984)
MUTED = rgb(0.655, 0.769, 0.722)
MINT = rgb(0.314, 0.922, 0.624)
BLUE = rgb(0.231, 0.510, 0.965)
GRAY = rgb(0.580, 0.639, 0.722)

# Geometry in EMU, measured from the enhanced CRMLS deck (Dec 5 to 11, 2026).
DAILY = {"left": 685800, "right": 4038600, "label_y": 4057650, "label_h": 228600,
         "base": 4000500, "max_h": 1028700, "bar_w": 266700, "val_h": 190500}
TREND = {"legend_y": 1257300, "legend_sq_y": 1314450, "legend_x": [4686300, 6248400],
         "row_y": 1676400, "row_step": 533400, "label_x": 4648200, "label_w": 1600200,
         "label_h": 419100, "bar_x": 6362700, "max_w": 1886100, "bar_h": 133350}
TYPES = {"row_y": 1428750, "row_step": 666750, "label_x": 571500, "label_w": 1143000,
         "label_h": 476400, "bar_x": 1828800, "bar_dy": 76200, "bar_h": 324000, "max_w": 1762200}


def box(oid, page, x, y, w, h, kind="TEXT_BOX"):
    return {"createShape": {"objectId": oid, "shapeType": kind, "elementProperties": {
        "pageObjectId": page,
        "size": {"width": {"magnitude": int(w), "unit": "EMU"}, "height": {"magnitude": int(h), "unit": "EMU"}},
        "transform": {"scaleX": 1, "scaleY": 1, "translateX": int(x), "translateY": int(y), "unit": "EMU"}}}}


def text(oid, page, x, y, w, h, s, size, color, bold=False, align=None):
    out = [box(oid, page, x, y, w, h), {"insertText": {"objectId": oid, "text": s}},
           {"updateTextStyle": {"objectId": oid, "textRange": {"type": "ALL"}, "style": {
               "fontFamily": "Inter", "fontSize": {"magnitude": size, "unit": "PT"}, "bold": bold,
               "foregroundColor": {"opaqueColor": {"rgbColor": color}}},
               "fields": "fontFamily,fontSize,bold,foregroundColor"}},
           {"updateShapeProperties": {"objectId": oid, "shapeProperties": {"contentAlignment": "MIDDLE"},
                                      "fields": "contentAlignment"}}]
    if align:
        out.append({"updateParagraphStyle": {"objectId": oid, "textRange": {"type": "ALL"},
                                             "style": {"alignment": align}, "fields": "alignment"}})
    return out


def bar(oid, page, x, y, w, h, color):
    return [box(oid, page, x, y, max(w, 1), h, "RECTANGLE"),
            {"updateShapeProperties": {"objectId": oid, "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {"color": {"rgbColor": color}}},
                "outline": {"propertyState": "NOT_RENDERED"}}, "fields": "shapeBackgroundFill,outline"}}]


def daily(rows):
    days = rows[1:]
    n = len(days)
    slot = (DAILY["right"] - DAILY["left"]) / n
    top = max(v for _, v in days) or 1
    peak = max(range(n), key=lambda i: days[i][1])
    out = []
    for i, (day, v) in enumerate(days):
        x = DAILY["left"] + i * slot
        label = day.split()[0] + " " + day.split()[-1]  # "Sat Dec 5" -> "Sat 5"
        out += text(f"daily_l{i}", SLIDE1, x, DAILY["label_y"], slot, DAILY["label_h"], label, 9, MUTED, align="CENTER")
        h = DAILY["max_h"] * v / top
        if v:
            out += bar(f"daily_b{i}", SLIDE1, x + (slot - DAILY["bar_w"]) / 2, DAILY["base"] - h,
                       DAILY["bar_w"], h, MINT if i == peak else BLUE)
        color = MUTED if not v else (MINT if i == peak else WHITE)
        out += text(f"daily_v{i}", SLIDE1, x, DAILY["base"] - h - DAILY["val_h"] - 19050, slot,
                    DAILY["val_h"], str(v), 10, color, bold=True, align="CENTER")
    return out


def trend(rows):
    head, body = rows[0], rows[1:]
    has_prior = len(head) >= 3 and head[-2] != "No earlier week"
    body = [r for r in body if (r[-1] or (has_prior and r[-2]))][:5]
    top = max([r[-1] for r in body] + ([r[-2] for r in body] if has_prior else []) + [1])
    out = []
    series = [(head[-2], GRAY), (head[-1], BLUE)] if has_prior else [(head[-1], BLUE)]
    for k, (name, color) in enumerate(series):
        x = TREND["legend_x"][k]
        out += bar(f"trend_lg{k}", SLIDE1, x, TREND["legend_sq_y"], 114300, 114300, color)
        out += text(f"trend_lgt{k}", SLIDE1, x + 171450, TREND["legend_y"], 1238400, 228600, name, 10, WHITE)
    for i, r in enumerate(body):
        y = TREND["row_y"] + i * TREND["row_step"]
        out += text(f"trend_l{i}", SLIDE1, TREND["label_x"], y, TREND["label_w"], TREND["label_h"], r[0], 10, WHITE)
        pairs = [(r[-2], 19050, GRAY, False), (r[-1], 209550, BLUE, True)] if has_prior else [(r[-1], 114300, BLUE, True)]
        for j, (v, dy, color, cur) in enumerate(pairs):
            w = TREND["max_w"] * v / top
            if v:
                out += bar(f"trend_b{i}_{j}", SLIDE1, TREND["bar_x"], y + dy, w, TREND["bar_h"], color)
            out += text(f"trend_v{i}_{j}", SLIDE1, TREND["bar_x"] + w + 47625, y + dy - 28575, 285900, 190500,
                        str(v), 9 if not cur else 10, WHITE if (cur and v) else MUTED, bold=cur)
    return out


def types(rows):
    body = rows[1:]
    top = max([v for _, v in body] + [1])
    out = []
    for i, (name, v) in enumerate(body):
        y = TYPES["row_y"] + i * TYPES["row_step"]
        out += text(f"types_l{i}", SLIDE2, TYPES["label_x"], y, TYPES["label_w"], TYPES["label_h"], name, 10, WHITE)
        w = TYPES["max_w"] * v / top
        if v:
            out += bar(f"types_b{i}", SLIDE2, TYPES["bar_x"], y + TYPES["bar_dy"], w, TYPES["bar_h"], BLUE)
        out += text(f"types_v{i}", SLIDE2, TYPES["bar_x"] + w + (57150 if v else 0), y, 428700, TYPES["label_h"],
                    str(v), 11, WHITE if v else MUTED, bold=True)
    return out


def replace(token, value):
    return {"replaceAllText": {"containsText": {"text": token, "matchCase": True}, "replaceText": value}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--market", required=True, help='as shown on the slide, e.g. "CRMLS" or "NYC/RLS"')
    ap.add_argument("--obs", nargs=4, required=True, help="four short takeaway lines")
    a = ap.parse_args()
    d = json.load(open(a.data))
    prior = (f"{d['prior_conversations']} the week before ({d['prior_label']})"
             if d.get("prior_conversations") is not None else "First week of this report")
    txt = [replace("{{COUNT}}", str(d["conversations"])),
           replace("{{LABEL}}", f"new {a.market} conversations"),
           replace("{{PRIOR}}", prior)] + [replace(f"{{{{OBS{i + 1}}}}}", s) for i, s in enumerate(a.obs)]
    print(json.dumps({"text": txt, "daily": daily(d["daily"]), "trend": trend(d["theme_trend"]),
                      "types": types(d["request_types"])}))


if __name__ == "__main__":
    main()

# Help center changes: December A (2026-12-04)

<!-- Status: Update proposal | Trigger: December A launch package https://app.notion.com/p/4218b9e01438808dab92f985d792f7a3 (five release notes, train 2026-12-07) | Enable: all five features are on production for Baldwin; ship confirmation for the 2026-12-07 train is pending | Articles: 4 -->

Release: saved search alert emails open the client's Tag, the charts in the Analytics view on Search download as a PDF, the Zip Code filter excludes zip codes, the Listings widget on the Dashboard filters by a saved search, and the mobile apps updated. Hold Intercom transfer until the December A ship is confirmed for 2026-12-07.

Three of the four articles below have a Notion row at Ready to Transfer that was edited on 2026-12-03 or 2026-12-04. Apply each edit to that Notion page, which is the working copy, before it ports. Nothing was written to Notion or Intercom from this sheet.

## Link a Saved Search to a Tag ([Notion](https://app.notion.com/p/3fd8b9e0143881499020df4b5b281008) · [Live](https://support.perchwell.com/baldwin/en/articles/16221382-link-a-saved-search-to-a-tag))

Baldwin article ID 16221382. Notion row: Ready to Transfer.

- **How saved search listings update in a Tag**: after "When Tag notifications are on, listings added automatically from a linked saved search trigger an email, just like listings added individually." add a new paragraph: "When a linked saved search has email alerts on, the Tag has a contact, and Reactions are on, the links in each saved search alert email open the Tag's public page with the new matching listings. The client can like or dislike those listings there. An alert for a saved search that is not linked to a Tag opens the listings or the search instead."
- **Media**: none.

## Analytics FAQ ([Notion](https://app.notion.com/p/3f98b9e01438813888d6f8496a4df714) · [Live](https://support.perchwell.com/baldwin/en/articles/15200594-analytics-faq))

Baldwin article ID 15200594. Notion row: Live in Intercom.

- **How do I share, export, or print Analytics charts?**: "Click Share in the Analytics view to email a report or export a PDF (Portable Document Format) file, in Portrait or Landscape." -> "Click Share in the Analytics view to export a PDF (Portable Document Format) file, in Portrait or Landscape." (emailing the report from Perchwell does not deliver, PWEB-24003)
- **Media**: none.

## Create a Search with Filters ([Notion](https://app.notion.com/p/3f98b9e014388102af41ea01de363ecf) · [Live](http://support.perchwell.com/baldwin/en/articles/13903380-create-a-search-with-filters))

Baldwin article ID 13903380. Notion row: Ready to Transfer. The quoted line is from the live article as mirrored on 2026-11-04; check it against the Notion page before pasting.

- **Include or exclude filter values with Or, And, or Not**: after "Or is selected by default. For example, select two cities under City and keep Or to find listings in either city." add: "In the Zip Code filter, a zip code you enter also matches hyphenated zip codes that begin with it."
- **Include or exclude filter values with Or, And, or Not**: this section already says Not "Excludes listings that match any selected value." If the Zip Code filter excludes zip codes with this same Not option, no further edit is needed. If the label differs, add one sentence naming it. See Open items.
- **Media**: none.

## Find Listings in the Listings Widget ([Notion](https://app.notion.com/p/3dd8b9e01438813ea9f6cdadffa18871) · [Live](https://support.perchwell.com/baldwin/en/articles/13903171-find-listings-in-the-listings-widget))

Baldwin article ID 13903171. Notion row: Ready to Transfer. The row serves Baldwin and CRMLS; this edit covers the saved search choice only and leaves the CRMLS AOR filter to the CRMLS launch.

- **Narrow the listings in the Listings widget**: "Narrow the listings in the Listings widget in three ways: choose whose listings you see, filter by status and activity, and search for an address." -> "Narrow the listings in the Listings widget in four ways: choose whose listings you see, filter by status and activity, filter by a saved search, and search for an address."
- **Filter by a saved search** (new, placed after "Filter by status and activity"): paste-ready section follows
- **Media**: one screenshot of the Listings widget with the saved search choice open, once the label is confirmed. Alt text: The Listings widget on the Perchwell Dashboard with the list of saved searches open.

### Filter by a saved search

Filter the Listings widget by one of your saved searches to see only the listings that match it. [confirm: the label of the saved search picker and where it sits in the Listings widget]

## No change

- Mobile app articles (Search in the Perchwell Mobile App 14786263, Listing Detail Page in the Perchwell Mobile App 14784837, Mobile App FAQ 15201164): the live articles already name the Home, My Listings, Search, Messages, and Tags navigation and the Map, Listings, and Analytics views, and nothing in them is made false by iOS 11.16.0 or Android 11.13.1 and 11.13.2.
- Analytics Page Overview (13623210): covers the reports on the Analytics page and Export Dashboard, not the Analytics view on Search.
- Share a Tag with Clients (16221617), Create and Edit a Tag (16221240), Tags FAQ (15216706): the alert change is stated once, in Link a Saved Search to a Tag.

## Open items

- [confirm: whether PWEB-24003 is fixed by 2026-12-07; if it is, the Analytics FAQ line keeps "email a report or"] (Analytics FAQ; Erik Tack, Preston Tang)
- [confirm: the labels on production for downloading the charts. The article says Share and the Print icon; QA recorded Actions, then Download PDF, and Actions, then Share Report, then Export PDF. Whether Portrait and Landscape still show is unverified] (Analytics FAQ; Preston Tang)
- [confirm: the on-screen label for excluding a zip code (Not, Exclude, or other), and whether it is the same Or, And, Not dropdown the article already describes] (Create a Search with Filters; Preston Tang)
- [confirm: the label of the saved search picker in the Listings widget and where it sits] (Find Listings in the Listings Widget; Preston Tang)
- Once the picker is confirmed, "check the two settings that control which listings appear" under "Find a listing that is missing from the Listings widget" becomes three settings, with a bullet for the saved search. (Find Listings in the Listings Widget)
- [confirm: whether the dropdown on the saved search form that adds a search to a Tag shipped. If it did, "There is no Tag option when you save a search." is no longer true] (Link a Saved Search to a Tag; Erik Tack)
- [confirm: what an alert opens when one saved search is linked to more than one Tag] (Link a Saved Search to a Tag; Erik Tack)
- [confirm: which links in the alert email open the Tag (the saved search name, each listing, or both). "What a saved search alert email includes" in Set Up Email Alerts for Saved Searches (11112420) and in Receive Alerts About New Listings (11373805) says the saved search name links to the search, and may need one line each once this is known] (Erik Tack)
- [confirm: whether the Filters panel in the iOS release note is the Search Filters screen in the article. If so, one optional line on applied filters showing at the top on iPhone could go under "Set more filters on the Search Filters screen in the mobile app". Android does not show them] (Search in the Perchwell Mobile App)
- The Baldwin mirror was last synced on 2026-11-06 and the CS repo could not fast-forward on 2026-12-04 because of local changes, so quotes were checked against the Notion pages for Link a Saved Search to a Tag, Analytics FAQ, and Find Listings in the Listings Widget only.

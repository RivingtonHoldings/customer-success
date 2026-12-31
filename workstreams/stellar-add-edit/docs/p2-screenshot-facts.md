# Stellar P2 Add/Edit: facts from screenshots and product answers

Captured December 1, 2026 from Tara's staging screenshots (Residential, Single Family Residence, working as a test agent) and answers from the product team relayed by Tara. The team was still changing the P2 configuration, so recheck a label before relying on it in a new article. Nothing here comes from Baldwin (P1).

The screenshots are saved in `confidential/screenshots-2026-12-01/` (git-ignored, because they show staging listings and test accounts). Filenames are numbered in the order Tara took them. The first sixteen screenshots she sent on November 19, 2026 were not saved and are not in that folder.

## Listings page

- Navigation: Listings in the left navigation. Header buttons: Columns, All Filters, New open house, New listing, Actions. An All Filters panel opens on the right.
- Table columns seen: Location (address, city, MLS ID), Standard Status, Mls Status, Property Type, and Actions with a calendar icon, a pencil icon, and a three-dot icon. Product says the status columns are configurable and the final configuration will likely not show both. Do not name either column in an article.
- Standard Status is the normalized RESO status that maps to the MLS status. Examples seen: Standard Status Closed beside MLS Status Sold or Leased; Active; Expired; Canceled; Withdrawn.
- A draft listing shows in a card above the table: address, a Draft label, property type, a pencil icon, and a trash icon. It is not a table row. (`12`, `18`)

## New Listing window

- New listing, upper right of the Listings page, opens a two-step window. (`03`)
- Step 1 of 2, "Choose a property type and listing status": Property Type (required), Property Subtype (optional, unavailable until a type is chosen), Listing Status (required, unavailable until a type is chosen). (`03` to `07`)
- Property Type options seen: Business Opportunity, Commercial, Commercial Lease, Commercial Sale, Land, Residential, Residential Income, Residential Lease, and more below the scroll. Each shows a short description. (`04`)
- Property Subtype options for Residential seen: Farm, Garage Condo, Manufactured Home - Post 1977, Mobile Home - Pre 1976, Modular Home, Single Family Residence, Townhouse, Villa, and others. (`05`, `06`)
- Listing Status options: Active, Coming Soon, Incomplete, Leased, Sold. Tara confirmed every property type offers the same five. (`07`, `41`)
- Step 2 of 2, "Enter the listing address": Street number (a search field, required), Prefix, Street name (required), Unit number, City (required), State (required), Zip Code. Create listing stays dimmed until the required fields are filled. (`08`)
- Typing an address in the Street number field lists matching addresses, and some show a unit count. Selecting one fills Street name, City, State, and Zip Code. (`09`, `10`)
- Create listing opens the Edit Listing tab at a create URL. (`11`)

## Edit Listing tab

- Breadcrumb Listings, then Listing. Two tabs: Edit Listing and History. (`11`)
- Header for a new draft: "Autosaved <time>" and a Draft label beside Submit. There is no Save button. (`11`, `14`)
- Header for a live listing being edited: "Autosaved <time>" and a "Changes not submitted" label beside Submit, with the MLS number at the right. (`33`)
- Left: an Index of sections (Listing information with Property type, Address, Agent / Office Information, Developments & subdivisions, Owner, Other; Media; Property detail; and more). Above the form: a "Search sections or fields" box and a Listing status dropdown. (`11`)
- Right: a Progress panel with a Required count and an Errors count, and a Show required fields only toggle. A new Active Residential draft started at 58 Required and 0 Errors; the count drops as fields are completed (56, then 51 in `13` and `14`). Do not state a fixed number in an article. (`11`, `13`, `14`)
- Each required field carries a Required tag. Number fields have minus and plus buttons and also take typed numbers. Yes/No fields are two buttons. Some fields are searchable dropdowns. (`13`, `14`)
- The PropertyType field is dimmed on a saved draft, so the type cannot be changed there. The modal's Property Subtype appears on this tab as Property Style (required). Product is checking why the names differ. (`11`)
- Office Exclusive section, found by searching "office ex" under Agent / Office Information: two Yes/No fields, Office Exclusive and Office Exclusive with Temporary Exclusion. Delayed Distribution has its own Delayed Distribution Date field, which became required when Delayed Distribution was checked (from the November 19 screenshots). (`17`)

## Drafts

- Autosave: every change autosaves. (`11`, `14`)
- One draft at a time: clicking New listing with a draft open shows an Existing draft window: "You already have a listing draft. Starting a new listing will replace it when you complete this dialog." Buttons: Start new listing, Continue draft. Continue draft reopens the Edit Listing tab. (`18`)
- Product: "Users only have 1 draft at a time, but can have as many draft listings as they need. Listings are not finalized until they are published, and they need to be in a valid starting status to be published." How this squares with the single draft card is unresolved.
- Creating a listing with Incomplete as the status still showed the single Draft card with the Draft label.
- Incomplete, per product: a listing workflow state, so users can enter listings as incomplete, without a formal status, and come back to them later.
- Discard: the trash icon on the draft card opens a browser message "Discard this listing draft and its saved changes?" with Cancel and OK. After OK the draft is gone and nothing confirms. (`16`)

## Submit

- Submit is the green button at the upper right of the Edit Listing tab. (`11`)
- One attempt on a live listing with an empty Listing status (1 Required) ended with "Couldn't submit", a Retry link, and "Changes not submitted". Retry did nothing; Tara believes it was a system error. (`15`)
- A submitted listing from another account shows a green Submitted label and a dimmed Submit button. (`19`)
- Tara submitted a listing successfully (December 2026, after the earlier failure on staging). After Submit, a Submitted status shows at the upper right of the screen, matching the green Submitted label seen on another account's listing (`19`). File `56`: the listing had started as Coming Soon (Residential, Single Family Residence, address in Alabama), all required fields complete, and it was submitted from the Edit Listing tab. The header shows a green Submitted label and a dimmed Submit button; the page stays on the Edit Listing tab; the Progress panel reads "All required fields complete"; Listing status still reads Coming Soon; the History tab sits beside Edit Listing. Tara was assuming a test broker's identity in an admin session on sandbox.app.perchwell.com. Not yet recorded: what the Listings page shows afterward and where the listing appears.
- File `57`: the Listings page after that submit. The draft card above the table is gone (Tara: "The draft is gone after submitting"). The first eight table rows do not include the submitted listing, so where it is listed is not yet known. Columns in this layout: Location, Property Type, Property Sub Type, MLS Status, County Or Parish, City, Last Edit, Actions (calendar icon and eye icon); no Standard Status column. Header: New open house, New listing, a filter icon, Search, a gear icon, and Actions. One table row, 2636 Chatham Cir, carries a small Draft label beside its address even though its MLS Status is Leased; likely seed data, not explained.
- Not yet known: where a submitted listing is listed on the Listings page.

## Newer layout seen later on December 1 (files `20` to `39`)

These screenshots show a different Listings page and address step than files `01` to `19`, so the configuration changed between the two sets. Recheck article 1 against the newer layout before porting.

- Listings page: header buttons are now New open house, New listing, and Actions. A filter icon sits at the upper left of the table, with a Search box and a gear icon at the upper right. Columns seen: Location, Standard Status, Mls Status, Property Type, Property Sub Type, Lot Size Acres, Bedrooms, Actions. Actions now shows a calendar icon and an eye icon, not a pencil and a three-dot icon. The draft card still sits above the table in the newer layout, with the address, a Draft label, the property type, and a pencil icon and a trash icon at the right, so article 1's draft card steps still hold. Only the table's Actions column changed. (`20`, `39`, `42`)
- New Listing step 2 now shows one Address search field (required). When nothing matches it shows "No matches found" and an "Add address manually" link, and an "Add address manually instead" link sits below the field. Create listing stays dimmed. What the manual form shows is not captured yet. (`39`)
- Residential Lease subtypes: 1/2 Duplex, Apartment, Condo - Hotel, Condominium, Dock-Rackominium, Farm, Garage Condo, Manufactured Home - Post 1977, Mobile Home - Pre 1976, Single Family Residence, Townhouse, Villa. The list has a search box. (`20`, `21`)
- Commercial Sale subtypes: Agriculture, Assembly Building, Business, Hotel/Motel, Industrial, Medical Office, Mixed Use, Multi Family (5+), Office, Restaurant, Retail, Unimproved Land, Warehouse. (`22`, `23`)
- Land has no subtypes; the Property Subtype field is dimmed. Tara's report.
- Edit Listing tab for a Residential Lease draft with Active status and the address filled in: Required count 56 with Show required fields only on (Tara believes 58 without it); it read 59 in a later screenshot with the toggle off. Counts vary, so state none. (`24`, `36`)
- Property Style is required and starts empty. (`24`)
- Required fields, by section, for that Residential Lease draft:
  - Address area: State, Zip, County, Country, Floors in Unit/Home. (`25`)
  - Agent / Office Information: List Agent (dimmed, with the note "Record search is not available yet."), Office Exclusive, Office Exclusive with Temporary Exclusion, Occupant Type. (`25`, `26`)
  - Other: Listing Contract Date, Rent Price, Expiration Date, Long Term, Lease Amount Frequency, Application Fee, Date Available, Rent Includes. (`26`, `27`)
  - Media details: Create Free Automatic Virtual Tour. (`27`)
  - Property detail: New Construction (Exterior information); In-Law Suite YN; Interior information (Beds, Full Baths, Half Baths, SqFt Heated, SqFt Total, Furnishings); Legal (Tax ID (Parcel Number), Year Built); Association information (HOA/Comm Assn YN); Lot and building information (Flood Zone Code, Lot Size Square Footage, Lot Size Acres). (`27` to `29`)
  - Syndication settings, Listing distribution: Internet, Delayed Distribution, Third Party, Show Prop Address on Internet, IDX/VOW Display Comments, IDX/VOW AVM. (`30`, `31`)
  - Features: Water Access, Water View, Water Extras, Water Frontage, Heating and Fuel, Air Conditioning, Road Surface Type, Laundry Features, Appliances Included, Interior Features, Green Energy Generation Y/N, Housing for Older Persons, Private Pool, Garage, Carport, Pets Allowed. (`31` to `34`)
  - Remarks/directions: Showing Instructions, Public Remarks, Driving Directions. (`34`, `35`)
  - Documents and Room information have no required fields in the list. (`35`)
- Field types: Yes/No buttons, searchable dropdowns, minus and plus number fields, date pickers ("Select date" with a calendar icon), and plain text fields.
- Room information: a Room details entry table of Property rooms. Each room has Room Type, Closet Type, Room Level, Width, Length, Primary Floor Covering, and Room Features. An Add Property rooms button adds another room and Remove deletes one. Additional Rooms is a separate dropdown. The Room Type note reads "Kitchen, one of Living Room/Great Room/Family Room, and one of Primary Bedroom/Double Primary Bedroom are required room types." Searching "room" in Search sections or fields jumps to it. (`36`, `37`)
- New construction: the New Construction field is a Yes/No field under Property detail, Exterior information. Searching "new con" finds it. (`27`, `38`)

### Manual address form and frames from a Loom (files `40` and `loom-frames-from-pdf/`)

- Step 2 of 2 after choosing to type the address by hand: a "Search for an address instead" link at the top, then Street number (the only field marked required), Prefix, Street name, Unit number, City, State, and Zip Code. Create listing stays dimmed until the required fields are filled. This differs from the first step 2 (`08`), where Street name, City, and State also carried the required marker. (`40`)
- Sixteen frames from a Loom, extracted from a PDF Tara had ChatGPT make. They show only the Listings page and the Step 1 property type and subtype lists, and they match Tara's own screenshots where both exist.
  - Property Subtype is labeled Optional under the field.
  - Business Opportunity, Commercial Lease, and Commercial Sale share one subtype list: Agriculture, Assembly Building, Business, Hotel/Motel, Industrial, Medical Office, Mixed Use, Multi Family (5+), Office, Restaurant, Retail, Unimproved Land, Warehouse.
  - Residential subtypes: 1/2 Duplex, Condo - Hotel, Condominium, Dock-Rackominium, Farm, Garage Condo, Manufactured Home - Post 1977, Mobile Home - Pre 1976, Modular Home, Single Family Residence, Townhouse, and possibly more below the scroll. Residential Lease adds Apartment.
  - Residential Income subtypes: Duplex, Multi Family (5+), Quadruplex, Triplex.
  - Property Type has a search box. Types seen: Business Opportunity, Commercial, Commercial Lease, Commercial Sale, Land, Residential, Residential Income, and Residential Lease below the scroll.
  - The Listings table also shows a Property Sub Type column, for example 1/2 Duplex and Single Family Residence.

### Matching-listing window, status changes, and property type (files `43` to `47`)

- After Create listing with an address that matches existing listings, a "We found records for this address" window opens: "Choose a record to fill in your new listing. You can review and edit every field afterward." It shows "6 results for <address>" in a list; each result shows a price, bedrooms, bathrooms, square footage, and the address, and the prices differ. Buttons: "Skip, fill in myself" and "Autofill with 1 record" (dimmed until a result is chosen). Where the matching listings come from is unconfirmed. (`43`)
- On the Edit Listing tab, the Listing status dropdown is editable on a draft started as Active. It lists Active (checked), Canceled, Expired, Leased, Pending, Sold, Temporarily Off-Market, and Withdrawn. Coming Soon and Incomplete are not in that list. The options may depend on the current status. (`44`)
- Property type cannot be changed on a saved draft (Tara, from testing). The PropertyType field is dimmed. (`45` to `47`)
- A Land draft's Edit Listing tab opens with a "Search for an address" field and a map of the United States when no address was matched; the Required count read 54, then 53 after one change. Tara reports Commercial Sale and Land counts are close to Residential Lease's, which she read as about 55. State no number in an article. (`45` to `47`)
- Product confirmed (relayed by Tara, December 1, 2026): a Sold status will require further fields, but that is not built yet. Starting a listing as Sold today adds nothing to the form. Whether Leased or Coming Soon add fields is not confirmed.
- The New Construction field exists (Yes/No, Property detail, Exterior information). Tara's check for a separate new-construction flow found none; she is confirming with the team.

### Opening and editing a live listing (files `48` to `50`)

- To edit a listing today, click its address in the Listings table, which opens the Edit Listing tab. Product plans an ellipse (three-dot) menu of actions at the far right of each row, but it is not built yet. Add it to article 3 when product ships it. (`48`)
- The calendar icon in the table's Actions column has the hover label "New open house". The eye icon has the hover label "View listing" and opens the listing details page in the same tab. To return to the Listings page, click the browser's back button or Listings in the left navigation. (`48`)
- Searching "price" in Search sections or fields on a live Active listing shows Listing information, Other, with a List Price field (required, number with minus and plus buttons). Its description reads "The current price of the property as determined by the seller and the seller's broker. For auctions, this is the minimum or reserve price." After a change the header reads "Autosaved <time>" and "Changes not submitted" beside Submit, and the MLS number sits at the right. A Residential Lease draft has Rent Price under Other instead. (`49`)
- Submit does not work for Tara on staging, so the result of submitting an edit, including a price change, is unknown.
- A dimmed field shows a not-allowed pointer (a circle with a line through it) on hover and no explanation. Tara is waiting on product for why a field is dimmed.
- A second user's window on a live listing showed no notice that someone else was editing it, and no lock message. (`50`) Product confirmed (relayed by Tara, December 1, 2026) that no edit lock is built. They say the current values for the listing draft should sync across any user who has the form open, including a second tab or several remote users at once. There is no presence indication ("someone else is in here editing with me") and no highlight where someone else changed a value.
- Who can edit a listing, by role and office, is unconfirmed.

### Listing statuses and status changes (Stellar's Discovery Outcomes Document, relayed by Tara, December 1, 2026)

- Product confirmed the Matrix rules apply in P2: Coming Soon lasts 14 days; a Canceled listing can return to Active within 30 days; Withdrawn Conditional needs a Conditions Expiration Date.
- Sold and Leased are the closing statuses, per the MLS Status options. Sold is the label, not Closed.
- The Status Rules tab of the sheet is the status change matrix. Statuses on it: Coming Soon, Active, TOM (Temporarily Off-Market), Withdrawn Conditional, Expired, Pending, Canceled, Sold, Leased. The Edit Listing dropdown on an Active draft read Withdrawn, not Withdrawn Conditional.
- Product, relayed by Tara's colleague (December 2026): the only transition from a Coming Soon listing is to Active, per the validated status change matrix. A Coming Soon listing that accepts an offer goes to Active first, then to Pending (Article 05.11 requires Pending within two business days).
- Coming Soon: allowed only as an initial status, for 14 days; moves to Active automatically on the Coming Soon End Date (automated, manual also permitted). No status can change to Coming Soon.
- Expired: reached only automatically, on the Expiration Date, from Active, TOM, or Withdrawn Conditional.
- Time windows on leaving a status: from Withdrawn Conditional, Expired, or Canceled, most changes are allowed within 30 days; from Sold or Leased, within 3 days. From Active, TOM, and Pending, changes are allowed with no stated limit. Withdrawn Conditional to Canceled happens on the Conditions Expiration Date, within 30 days.
- Sold and Leased cannot change to each other. Pending cannot change to Expired. Sold is also an initial status through Sold Data Entry Only (SDEO).
- Agent Limited has its own block: Withdrawn Conditional is not available, and red edges mark changes that need broker approval. Tentative reading, not verified.
- The sheet's open questions: whether users may delete an SDEO listing they entered; the timeframe Expired listings lock out entirely and whether it depends on account level; whether broker accounts differ.

### Coming Soon draft (files `51` and `52`, Tara, December 1, 2026)

- A draft started as Coming Soon opens on the Edit Listing tab with the Listing status field reading Coming Soon. The header shows Autosaved with the time and a Draft label. Tara's Listing status dropdown on it offers only Active besides Coming Soon.
- Searching "date" in Search sections or fields on that draft finds Listing Contract Date and Expiration Date (Listing information, Other) and Flood Zone Date (Property detail, Lot and building information). There is no Coming Soon End Date field on the form. The matrix names a Coming Soon End Date, so where a member sees or sets it is unconfirmed.
- Listing Contract Date reads "Select date" on one screenshot and 12/1/2026 on the next; whether it fills itself or Tara entered it is unknown.
- The Other section, top to bottom: Ownership (required, just above Other), Listing Contract Date, List Price (required), Expiration Date, Special Sale Provision (required), Listing Type (required), Listing Service Type (required), Seller Representation (required), SW Subdiv Community Name. The Required count read 59 on this draft. Do not state a number in an article.
- Product, via Tara: Coming Soon will probably require photos or documents, but the build is not done (marker). The re-entry after the first Submit stays a marker. Tara does not know whether days on market count during Coming Soon. The 12:00 AM ET day-15 switch is a marker. Tara cannot Submit, so she could not see how a Coming Soon listing looks on the Listings page after submitting.

### Office Exclusive, Temporary Exclusion, and Delayed Distribution (December 1, 2026)

- In P2 the fields are Yes/No: Office Exclusive and Office Exclusive with Temporary Exclusion under Agent / Office Information, and Delayed Distribution under Syndication settings, Listing distribution. (`17`, `25`, `30`)
- Office Exclusive set to Yes adds no field (`53`). Office Exclusive with Temporary Exclusion set to Yes adds a required Temporary Exclusion Date field, with the help text "Enter the date through which this listing is temporarily excluded from public distribution." The form accepted Yes on both fields at once; what both Yes means is unconfirmed. The date field read 12/1/2026; whether Perchwell filled it is unknown. (`54`)
- Delayed Distribution is a required Yes/No field under Syndication settings, Listing distribution (Index: Syndication settings, then Listing distribution). Yes adds a required Delayed Distribution Date field with no help text; it read 12/1/2026 on the screenshot. Tara does not see Delayed Distribution on every property type and asks whether that is a build error; with product. (`30`, `31`, `55`)
- Stellar's Discovery Outcomes Document, Visibility & Syndication Rules tab (read December 2, 2026; Matrix-era, "Confirmed by JA 11/5/26" on the first Office Exclusive line):
  - Office Exclusive: visible only to the listing agent, co-listing agent, and the listing office and firm; not visible outside the firm or to the MLS; not visible to the co-listing office and firm, only the co-listing agent. No public marketing and no time limit. The listing never leaves Matrix and is excluded from all outbound feeds, including Perchwell's (Centris).
  - Temporary Office Exclusive: visible only to the listing agent, their broker, and MLS staff; not to other members, including the same office. A short prep window (new carpet, better photos). Needs an expiration date tied to a signed extension form from the seller. If the date is not extended before it lapses, the listing converts to Office Exclusive automatically, and the conversion is one-way. A listing can stay Temporary Office Exclusive indefinitely. The downstream column says "Not visible until TOE expiration date," which does not fit the conversion to Office Exclusive; unresolved.
  - Delayed Distribution: visible to any Stellar MLS customer but not syndicated to third parties or sites outside Matrix while delayed, for a maximum of 5 calendar days. The date is system-managed and set when the listing becomes Active, and it is never user-editable; a daily job turns the Yes/No field to No once the date is more than 5 days past; an agent can push a listing out early but cannot pull it back once the window closes. Stellar's preferred workflow: when an office sets Delayed Distribution to No in the Broker Portal, the field is locked to No for every listing in that office. Open question at Stellar: whether Centris shows delayed listings. P2 shows an editable required Delayed Distribution Date (`55`), which conflicts with the system-managed date; with product.
- Tara does not know what each option does in P2 or how a listing is released to full MLS entry. Changing the options on a live listing before Submit showed no message.
- Stellar Rules & Regulations, Type of Listing (rules.stellarmls.com, article 0420, page dated September 27, 2026; read December 1, 2026): Office Exclusive and Office Exclusive with Temporary Exclusion listings are available only to the listing broker and the listing office or agent. The listing moves to full MLS entry only on the property owner's written request, which clears the property history and resets ADOM and CDOM to zero. The page names Delayed Distribution only in a list of types that must be disclosed in the proper field. It does not state required dates, signed forms, the length of an exclusion, or deadlines.
- Stellar Rules & Regulations Article 05.11, MLS Listing Options for Property Owners (updated Oct 15, 2026; found by a Perchwell teammate, read December 2026): Office Exclusive, Office Exclusive with Temporary Exclusion, and Delayed Distribution each need the owners of record, the listing broker or authorized associate, and the listing agent to sign the Stellar MLS Options for Property Owners form, with the option selected. The Participant keeps it on file and gives Stellar a copy within two business days of a request, or an automatic Level II fine applies. Page 2 of the form records the Temporary Exclusion Date. No public marketing is permitted for Office Exclusive or Temporary Exclusion; if it happens, release to the full MLS within one business day. Delayed Distribution: fully active in the MLS for 5 calendar days but not sent to IDX or third-party syndication, and noted as Delayed Distribution at entry. Perchwell's team contact says Add/Edit has no required documents that they are aware of, and 05.11 requires no upload in Add/Edit.
- Article 05.11 also covers Coming Soon (up to 14 calendar days; moves to Active automatically on the 15th calendar day; no ADOM or CDOM while Coming Soon; visible to all MLS members and may be syndicated, with public display possibly delayed or restricted; may accept offers, and must be changed to Pending within 2 business days if one is accepted; needs a signed Stellar MLS Coming Soon form; once it leaves Coming Soon it cannot return). Matrix-era; not confirmed for P2; not yet applied to article 5.
- Article 05.01, Submission of Listings (updated Oct 26, 2026): entry within 5 business days of the owner's signature or the Listing Agreement start date, or 1 business day after public marketing ($500 automatic penalty); applies to Active, Delayed Distribution, and Office Exclusive with or without a Temporary Exclusion. New listings go to Incomplete until a front exterior photo is in the first slot, and Incomplete listings are purged after 30 days (also in "Not confirmed for P2" below).
- A ChatGPT summary Tara pasted (December 1) adds, without a source in the rules page above: with Temporary Exclusion, only the listing broker, listing agent, and their permitted assistants can see the listing during the exclusion period; on the exclusion date it becomes a standard Office Exclusive and does not become visible to all Stellar MLS subscribers; both options need the listing entered in Matrix with the seller's signed authorization and neither permits public marketing while excluded. These are Matrix-era, unverified, and not confirmed for P2. The rules page points to article 04.02, Required Signatures on Listings and Changes, for the signed-form question.

### Pending status (files `58`, `59`, `60`, Tara, December 10, 2026)

- Selecting Pending in the Listing status field on an Active listing's Edit Listing tab adds a Status change details section at the top of the form. The left navigation lists Status change details with Contract details and Agents and teams under it. (`58`)
- Contract details, all required: Contract Date (date picker, "Select date"), Expected Closing Date (date and time picker), Contract Status (Contingencies) (searchable dropdown, options not seen), Backups Requested (Yes or No buttons). (`58`)
- Agents and teams: Selling Agent is required (searchable dropdown); Selling Office, Selling Team, and Co Selling Agent are shown without the required mark. More fields sit below. (`58`)
- The Progress panel read "Required fields: 6" with the Show required fields only toggle off. Only five required fields were seen on screen, so one is unaccounted for. Do not state a number in an article. (`58`)
- Header on this listing: "Autosaving..." then "Changes not submitted" beside a dimmed-green Submit button. One later screenshot showed "The request was sent, but its result could not be loaded." in the header; likely a staging hiccup, not stated in the article. (`58`, `60`)
- Searching "contract" finds Status change details > Contract details and Listing information > Listing Information > Listing Contract Date (prefilled, required, 12/10/2026). (`59`)
- Searching "closing" finds Expected Closing Date (required) under Contract details and a Realtor > Closing information section with Closing Agent Name, Closing Company Name, Email, Phone, Fax, and a street field, none marked required. (`60`)
- Tara read the rules: Expected Closing Date is required for Pending. She does not know how to accept a backup offer, what the Contract Status (Contingencies) options are, or where a selling agent ID error shows.
- Contract Status (Contingencies) is a multi-select with checkboxes ("Select one or several options"). Options seen in two scrolled screenshots: Appraisal, Financing, Inspections, Kick Out Clause, Letter Of Intent, No Contingency, Other Contract Contingencies, Pending 3rd Party Appro (cut off), REO Waiting For Signatures, Right of 1st Refusal. The list may continue.
- With Show required fields only on, the Community section shows Association/Manager Contact Name as required and empty (HOA/Comm Assn set to No), which accounts for the sixth required field. (`61`)
- After Submit on the Copperhead Coming Soon listing the header reads Submitted with a dimmed Submit button (see file 56). Not yet seen on a Pending listing.
- Tara, December 10: the Listings table's MLS Status column shows whatever status the listing is in. Contingencies are marked in Contract Status (Contingencies); they are not a separate listing status. "Pending 3rd Party Appro" is all that option shows; her team will confirm the spelling.
- Contract Status (Contingencies) has ten options in all; the last is Right of 1st Refusal. Tara: the cut-off option is Pending 3rd Party Approval. (`64`, `65`)
- An empty required field shows "Please fill out this field." below it, and a filled one shows a green check beside Required. Choosing a Selling Agent shows a card with the agent's name and email (not recorded here). (`64`)
- Hovering the dimmed Submit button on an Active listing with 2 required fields empty shows "Fill in required fields and fix errors to submit"; Submit is blocked until then. (`62`)
- Searching "back" finds only Backups Requested (required Yes or No) under Status change details > Contract details. (`63`)
- Status Rules tab (gid 306017838, read December 10, 2026): Pending is allowed from Active and Temporarily Off-Market, and within 30 days from Withdrawn Conditional and Expired. The tab has no Pending-specific field rules.

### Team answers, December 10, 2026 (Alex Sabel and Andy Trujillo, Perchwell, via Tara)

- Filters on the Listings page do not persist after opening a listing and returning; a teammate is looking at a quick fix so the filter set stays in place. Basic default filtering (for example on-market listings by default) is also under consideration.
- A member cannot go from viewing a listing straight to its add/edit form yet. Product has not focused on those actions yet and says it is coming.
- A change that jumps to the next incomplete field is being merged. P1's Show required filter narrows to required and unanswered fields; the jump is meant to cover that need.
- No specific workflow for accepting a backup offer. The expectation is to change the listing back to Active, then to Pending again to enter the new contract details.
- Backups Requested and Expected Closing Date are local fields with no RESO mapping. Probably not in public feeds; searchable and filterable.
- Selling Agent is a member record picker: a dropdown of all MLS members. The team does not know the "selling agent ID error" and asks what triggers it in P1.
- The roster has no actions after selecting a member, team, or office; product agrees it needs fixing.

## Not confirmed for P2

- Draft retention. Stellar's Matrix rules purge Incomplete listings after 30 days, and say a listing stays Incomplete until a qualifying photo is in the first photo slot. Whether P2 does either is unconfirmed.
- Whether a discarded or replaced draft can be recovered.
- Whether Agent Limited and other roles differ in Add/Edit.

## Sold and Leased status (files 66 to 71, December 11, 2026)

- Source: Tara's P2 staging screenshots. Files 66 to 68: a Pending listing switched to Sold. Files 69 and 70: the same listing switched to Leased. File 71: a Residential Lease listing switched to Leased with Show required fields only on. Files 67, 68, 70, and 71 show a member's name and email on the Selling Agent card; not recorded here.
- Selecting Sold or Leased adds Status change details with four sections: Contract details, Closing details, Agents and teams, Remarks.
- On the Pending listing the Contract details were prefilled from Pending: Contract Date and Expected Closing Date (both required), Contract Status (Contingencies), Backups Requested. Contingencies and Backups carry no Required label here. Selling Agent was prefilled too.
- Sold, Closing details: Sold or Leased Date (required, date), Gifted or Donated (dropdown, not required), Seller Paid Buyer Costs (required, number with minus and plus buttons), Sold Price (required, same stepper), Sold Terms (required, dropdown with search). No currency symbol seen.
- Leased, Closing details: the same, with Leased Price (required) in place of Sold Price. Sold Terms keeps its label on Leased.
- Agents and teams: Selling Agent (required, member picker), then Selling Office, Selling Team, Co Selling Agent, Co Selling Office, Co Selling Team, none required.
- Remarks: Sold Remarks (text box, not required), on both Sold and Leased.
- Progress read "Required fields: 4" for both on the Pending listing: Sold or Leased Date, Seller Paid Buyer Costs, Sold or Leased Price, Sold Terms.
- Residential Lease listing set to Leased, required fields only (7): Contract Date, Expected Lease Date (date and time), Sold or Leased Date, Seller Paid Buyer Costs, Leased Price, Sold Terms, Selling Agent. Contract Date and Expected Lease Date were empty and required, so a listing that was not Pending may need them. The listing's earlier status is not known. The date field reads Expected Lease Date here and Expected Closing Date on the sale listing.
- Status Rules matrix: Active, Temporarily Off-Market, Withdrawn, Expired, Canceled, and Pending can all change to Sold or Leased, so Active to Sold is allowed. Tara confirmed it works in P2.
- Tara: P2 has full Add/Edit on the mobile app; she cannot check Sold or Leased there. She cannot check what happens to photos after closing.
- Not seen: Sold Terms options, Gifted or Donated options, what Seller Paid Buyer Costs takes when the seller paid none, whether Sold adds more fields later (product said a Sold status will need more fields).
- December 11 update (files 72 to 75): Sold Terms is a multi-select ("Select one or several options") with 15 options: Assumed, Cash, Conventional, 1031 Exchange, FHA, Gross Lease, Lease Option / Purchase, Modified Gross, Net Net, Other, Private, Seller Financing, Trust Deed, USDA, VA (scrolled to the end at VA). The system accepts 0 in Seller Paid Buyer Costs (Tara). An Active residential sale listing set straight to Sold, required fields only, shows 7 required: Contract Date, Expected Closing Date (both empty), Sold or Leased Date, Seller Paid Buyer Costs, Sold Price, Sold Terms, Selling Agent (file 75). Tara: Sold and Leased work the same in the mobile app. Photos after closing: not known; not recorded from the Status Rules tab.
- Photos after closing (Discovery Outcomes Document, the tab headed Requirements Identified, gid 994015861, read December 11, 2026): row 11, Closed status transition: no other listing fields are hidden or suppressed once a listing closes; only the non-primary photos are affected, under Media Privacy rules for syndication. Row 10, Media Privacy rules: regardless of third-party image filtering after close, Perchwell must still send all images back to Matrix, because all photos stay visible within Matrix. Row 9: duplicating your own listing carries images over; duplicating someone else's does not. Not stated: what members inside Perchwell see for a closed listing.

### Withdrawn Conditional, Canceled, and Temporarily Off-Market (files 76 to 78, December 14, 2026)

- On a live Active listing's Edit Listing tab, the Listing status dropdown reads Withdrawn Conditional, Canceled, or Temporarily Off-Market. The earlier Active draft dropdown read Withdrawn (file 44), so the label may depend on the screen. Tara decided the articles say Withdrawn (December 14, 2026). (`76`)
- Withdrawn Conditional adds a Status dates section with two required fields, Withdrawn Date and Conditions Exp Date. The Required count read 2. (`76`)
- Canceled adds one required field, Canceled Date. Temporarily Off-Market adds one required field, TOM Date. The Required count read 1 on each. (`77`, `78`)
- Stellar Rules & Regulations, read December 14, 2026: 05.12 B.iv (status changes other than Pending or Sold are filed within two days, excluding weekends and federally recognized holidays, after the signed authorization is received; Level I fine); 05.12 B.v (a listing unavailable for showings of any kind must be Temporarily Off-Market until showings are available, updated 8/2025); 05.12 C (status definitions for Temporarily Off Market, Withdrawn - Conditional, and Cancelled); 05.13 (withdrawal before expiration needs the listing broker's and owner's written agreement, a copy available on request); 05.14 (an Expired listing can return to Active for up to 30 days after expiration if the signed renewal or extension is received and dated within those 30 days); 05.22 (market time may be displayed in advertising).
- DOM Rules tab (December 14, 2026): DOM starts when a listing first becomes Active, counts only while Active, pauses in every other status, carries its own prior value when the same listing returns to Active, and restarts at 0 for a new MLS number (Partially confirmed). CDOM carries DOM from earlier listings of the same property and resets only after more than 60 days off market (Conflicting information; how Property ID is assigned is Open).

### Roster, office changes, and team rules (Discovery Outcomes Document, read December 14, 2026; Matrix-era, "Needs API Verification")

- Roster Data tab: On Roster is a Y/N setting controlling whether a member can be selected as a listing or selling agent; assistants are typically off roster; it does not affect Add/Edit access. Listing Approval Required is a separate broker-controlled setting in the Broker Portal, not inferred from Agent Limited or another access level. CRM office changes propagate to Matrix, but existing listings do not automatically transfer; an agent moving offices may lose edit access to listings the old office keeps. Waived accounts cannot log in or be used to create listings.
- Requirements Identified tab, rows 32 to 36: production credit and team rules (see the article 14 QA file): a team attached to a listing means no individual credit for List Agent 1 and a 50/50 split between the co-list agent and the team; up to two teams per listing side; the team lead must be List Agent 1; the creator is not automatically leader or member; each member is Impersonate or Work On Behalf Of; impersonation only through teams.
- Team Access Rules and Log In As tabs: see the article 14 QA file. Staff log-in-as: MFR Staff, MLS Admin, and System Admin can log in as customer accounts; LSC Staff only within their own association; customers cannot log in as one another except through a team.
- Stellar Rules & Regulations, read December 14, 2026: Article 04.02 B requires the owner's signature (or an emailed e-signature or faxed authorization) on all status changes, price changes, listing extensions, and changes in terms, with a Level II fine. Article 05.12 says Level I for late filing of a status change; the two differ. Article 11.04: a member changing offices must pay outstanding fines before a transfer to a different office. Article 05.17: Stellar can remove a resigned participant's listings after written notice. The rules have no article on changing the listing agent, adding a co-listing agent, or transferring a listing.

### Media section and photos (files 79 to 83, Tara, December 18, 2026)

- Edit Listing tab, Media, Media details: Photos (required, "At least 1 required", Upload and Edit in Gallery buttons, "Drop files here or use Upload to add photos."), Virtually Staged Listing Photos (Yes / No), Floor Plans and Documents (each "Accepted media-service image types and PDF. Max 10 MB.", Upload and Edit in Gallery). The Photos field shows no size or count limit text. With no photo, Required fields reads 1; after one photo, "All required fields complete". (`79`, `80`)
- Each photo shows a Public label, an X button in the upper right, and a caption box reading "Add a caption here". (`80`)
- Edit in Gallery opens the Media Gallery: "2 files", Photos 2, Floor plans 0 ("No floor plans uploaded."), Documents 0 ("No documents uploaded."), Cancel and Save. (`81`)
- Hovering a photo shows a left arrow, six dots, and a right arrow below it; Tara: the photo can be dragged by the dots or any part of it, or moved with the arrows, in the gallery and in the Add/Edit form. (`82`, `83`)
- Tara: removing the first photo shifts the rest up, so there is never no first photo. The upload progress bar is too fast to capture. The photo limits are with the team (December 18).
- Stellar Rules & Regulations, read December 18, 2026: Article 04.05 (updated Oct 29, 2026) first photo, content, branding, people, compensation, ownership, and withheld-photo rules; Article 04.04 (updated Sep 27, 2026) virtual staging definition, disclosure (the words "Virtually staged" in the photo description, the virtually staged field, and "One or more photo(s) was virtually staged." as the first words of the public remarks), permitted and prohibited uses, no staging on pre-construction or under-construction properties, Level I fine. No rule found on AI-altered photos.
- Discovery Outcomes Document, Requirements Identified rows 45 to 47 (Matrix-era): no agent-set private media; documents can be Public, Conditional (public while on market), or Private; no document upload requirements today; OneHome supersedes media privacy rules, so all media records still pass to Matrix. See article 17.

### Virtual tour fields (file 84, Tara, December 22, 2026)

- Searching "virtual" on an Active listing's Edit Listing tab finds Media, Media details, Virtually Staged Listing Photos (Yes / No), and Realtor, Marketing links and information: Create Free Automatic Virtual Tour (required, Yes / No), Virtual Tour Link 1, and Virtual Tour Link 2 (text fields, not required). Neither link is labeled branded or unbranded. (`84`)

### Documents, disclosures, and the free tour (files 85-91, Tara, December 22, 2026)

- Media > Documents after an upload (file 85): a thumbnail with a "Public" label, an X to remove it, and an "Add a caption here" box. No control to change "Public" is visible in the screenshot.
- Realtor > Documents > Documents & disclosures entries (file 86): "Property disclosure" with an "Add Property disclosure" button. No upload control is visible.
- Each entry (files 87-90) is "Property disclosure 1" with a Remove link and two dropdowns. No field shows a required marker.
  - "Documents and Disclosures": Condo-Hotel Notice, Environmental Disclosure, Flood Disclosure, HOA/PUD/Condo Disclosure, Land Sales Disclosure, Lead Paint, Milestone Inspection, None, Other, PACE Loan Disclosure, Seller Property Disclosure, Sinkhole Disclosure, Structural Integrity Reserve Study, Superfund, Turnover Inspection, Association Addendum to Lease, Association Rules & Regulations Available, Condominium Disclosure Available.
  - "Status of Documents and Disclosures": Attached, Available, Not Available, Not Completed, Not Required, Scheduled but Not Completed.
- Tara said disclosures get uploaded in the Realtor section. The screenshots show only the two dropdowns, so whether a file upload appears there is unconfirmed.
- Selecting Yes on Create Free Automatic Virtual Tour (file 91) shows no new field or message in the screenshot. What it does is with the team.
- Searching "video" returns nothing (Tara). Video support is with the team.

### Media size limits (file 92, Tara, December 22, 2026)

- Photos: "Accepted media-service image types. Max 10 MB." No PDF.
- Floor Plans and Documents: "Accepted media-service image types and PDF. Max 10 MB."
- The screen does not name the image types or a maximum number of files. This settles the size part of the article 16 limits marker.

### Address, tax ID, and county lists: rules and Discovery doc (read December 22, 2026)

Stellar Rules & Regulations:

- 04.07 Duplicate Listings: one listing per Tax ID number per property type classification, except Commercial multiple units in one building. A property cannot be entered twice in different subdivisions, cities, counties, zip codes, or property styles.
- 04.08 Listing Multiple Properties: properties that may sell together or separately can be entered individually and as a package; public remarks say so, and Realtor Only Remarks note the other ML#s, addresses, and parcel IDs. Package-only properties cannot be listed individually; public remarks say package only with the addresses, and Realtor Only Remarks include all addresses and parcel IDs.
- 04.09 Tax ID: listings must have the correct Tax ID number and/or format.
- 04.10 Map: the property's location on the MLS map must be correct, and if missing it must be added.
- 19.07: a seller can direct their Participant to withhold the listing or the property address from public display on the Internet, including maps.
- No rule found on a property with no parcel ID yet, or on requesting a new subdivision or school.

Discovery Outcomes Document, Decision Log and Requirements Identified (Matrix-era, not confirmed in P2):

- County restricts the Development list, and Development restricts Subdivision/Condo Name. County also restricts the elementary, middle, and junior/high school lists. Charlotte and Southwest counties have a separate, required SW Subdivision field. Linkage mappings are still open.
- Picklists are managed by Stellar.
- Some counties (example: Charlotte) enforce a county-specific Tax ID format with a validation error. Open.
- County, city, and zip autofill from a City Dictionary in Matrix; an "Out of area" option accepts any city, county, or zip.
- A Geolocation input applies to some zip codes in Volusia County (New Smyrna). Open.
- No address validation exists in Matrix today.

### Address, map, tax ID, lists, and remarks (files 93-99, Tara, December 22, 2026)

Edit Listing tab of a Residential Lease listing.

- Address section (file 93): "Map Location" map with a pin, the line "Pin set from <address>" below it, a pin icon button at the upper left of the map, and layers and zoom buttons. Tara cannot move the pin. What the pin icon button does is not captured. A right panel offers Autofill, "From listing".
- Fields seen (files 93, 94): Street Number (required), Street Dir Pre, No Unit # (Yes/No), City (required), State (required), County (required, searchable dropdown of Florida counties), Zip (required), Zip + 4, Country (required), GeoLocation, No Drive Beach, Floors in Unit/Home (required), Total # of Floors.
- Land & Tax, under Pool/Exterior (file 95): Tax ID (Parcel Number) (required, text), Year Built, Legal Subdivision Name (text). Tara: the Tax ID field lets her add more; no add button is visible, so what "more" means is to be confirmed.
- Listing distribution, under Realtor (file 96): Show Prop Address on Internet (required, Yes/No).
- Developments & subdivisions (file 97): Development dropdown offered only "Not Assigned" and "Not in Development"; Subdivision/Condo Name sits below it. Tara: subdivision is a text input for now and does not change with the county.
- Schools (file 98): Elementary School, Middle Or Junior School, High School. Tara: the school lists change with the county. The choices in the screenshot (Stanley Switlik, Key Largo, Plantation Key) look like Monroe County schools, while file 94 shows Osceola selected; which county was selected for file 98 is to be confirmed.
- Remarks, under Realtor (file 99): Realtor Only Remarks ("Remarks intended only for Realtors."), Public Remarks (required, "Public-facing remarks for the listing."), and ShowingTime Secure Remarks. Each helper line shows twice.

### Map pin search and the schools check (file 100, Tara, December 22, 2026)

- Clicking the pin icon button at the upper left of the map opens an address search box on the map, filled with the listing's address, with an X to close it. Clicking into the box lists matching addresses, including some in other states (file 100). Whether selecting a result moves the pin or changes the address fields is not yet confirmed. The pin cannot be dragged.
- Schools: file 98 was taken with Monroe selected as the county, so the school choices matched the county. No bug.

### Team answers for article 18 (relayed by Tara, December 22, 2026)

- Tax ID: no parcel format validation today. Whether to add it is open; the team asked whether P1 has it.
- No parcel ID yet: the team does not know; the Stellar forms are built this way in Matrix. Possibly a question for Stellar.
- Map pin: click the pin icon in the upper left of the map and type a new address. There is no manual way to move the pin; the team will discuss building one.
- Development is tied to the selected county. Some counties have long lists, others only "Not Assigned" and "Not in Development". Stellar has not sent the subdivision and condo name information.
- The doubled remarks helper text will be fixed.

### Remarks, fees, and amenities: rules and Discovery doc (read December 22, 2026)

- 04.06 Listing Remarks (updated Dec 17, 2026): Public Remarks must be about the property or transaction. Short sales start Public Remarks with "short sale". Public Remarks cannot include: contact, personal, or professional information about the Participant, User, seller, owner, or builder; lock-box agreement references; websites or URLs; user or company information; vendor or third-party service information; owner of record names or contacts; showing instructions; open house information; inappropriate language; access, security, or gate codes. On new construction the builder's name is not allowed. All remarks must follow state and federal law.
- 04.11 and 04.25: lock-box, gate, and alarm codes go only in the secure showing service's instructions.
- 04.13 Driving Directions: required; narrative, from a major highway or intersection, full street names; no mapping services or GPS coordinates, URLs, or contact information.
- 04.31: no reference to offers of compensation in any field, including remarks, photos, and attachments.
- 09.02 Concessions: allowed at the owner's or lender's discretion; amounts in dollars only, never percentages, in any field; cannot be conditioned on a cooperating or buyer broker.
- No rule found on remarks character limits, HOA versus condo fees, community development districts, or amenities. The Discovery Outcomes Document (Decision Log, Requirements Identified, Add/Edit Field Rules, Visibility tabs) has nothing on these fields.

### Remarks, concessions, association, CDD, and amenities (files 101-109, Tara, December 29, 2026)

- Public Remarks and Realtor Only Remarks: Tara saw no character counter or cutoff.
- No field turns up for "concession". Status change details, Closing details, with status Sold (file 101): Sold or Leased Date (required), Gifted or Donated, Seller Paid Buyer Costs (required, number), Sold Price (required), Sold Terms (required). Whether Seller Paid Buyer Costs is where concessions go is not confirmed. The listing in this screenshot is a Residential Lease set to Sold.
- Community, Association information (file 102): HOA/Comm Assn (required, Yes/No). With Yes, HOA Fee Requirement (required): None, Optional, Required. Fields that follow a choice are not captured yet.
- Pool/Exterior, Parcel (file 103): CDD (required, Yes/No). With Yes, Annual CDD Fee (number, not required).
- Community, Community information (files 104-109): Association Amenities (multi-select): Airport/Runway, Basketball Court, BBQ Area, Cable, Clubhouse, Elevators, Fence Restrictions, Fitness Center, Gated, Golf Course, Handicap Modified, Horse Stables, Laundry, Lobby Key Required, Maintenance, Optional Additional Fees, Other, Park, Pickleball Court(s), Playground, Pool, Racquet Ball, Recreation Facilities, RV/Boat Storage, Sauna, Security, Shuffleboard Court, Spa/Hot Tub, Storage, Tennis Court(s), Trails, Vehicle Restrictions, Wheelchair Access. Pool/Exterior, Exterior information also has Horse Amenities.
- HOA and condo fees (files 110-112, Tara, December 29, 2026): setting HOA Fee Requirement to Optional or Required adds another field (Tara). With Required, the field is HOA Fee (required, number). Community, Association information also has Condo Fee (number) and Condo Fee Schedule (Annual, Monthly, Quarterly, Semi Annual), neither marked required. A "condo" search also finds Property Style (required), Subdivision/Condo Name, and Condo Land Included (Yes/No, Pool/Exterior, Lot information).
- https://www.stellarmls.com/listingcompensation (shared by Tara, read December 29, 2026): Stellar removed all concession fields from Matrix as of August 27, 2024. The monetary amount of a seller's concession is disclosed in Public and/or Realtor Remarks, with any specifics, in dollars only, never a percentage. Any mention of compensation is a violation with an automatic $500 fine.

### Stellar course notes, 103 MLS Adding and Editing Listings (shared by Tara, read December 29, 2026; Matrix-era, not P2 behavior)

- https://irp.cdn-website.com/3d0f9886/files/uploaded/MLS%20Adding%20and%20Editing%20Listings%20-%20COURSE%20NOTES%20July%202026.pdf (footer 09.2025 v1).
- p. 19: ShowingTime Secure Remarks is the only MLS location for confidential showing instructions such as gate or alarm codes; not public, restricted to licensed MLS subscribers, available in ShowingTime even without ShowingTime scheduling.
- p. 18: with HOA/Comm Assn Yes, fee, payment schedule (if applicable), and Association/Manager contact fields become conditionally required in Matrix.
- p. 20: Virtual Tour Link 1 and 2 take only unbranded tours; Web Link 1 and 2 may hold a branded tour or broker website (Broker's Full reports only). Public Remarks can be entered in English and Spanish; Matrix flags HUD restricted words.
- p. 22: Public Remarks limit 3,500 characters in Matrix; auto-inserted virtual staging text counts toward it, and overflow is cut off at activation. Matrix inserts the virtual staging phrase automatically.

- Web Link 1 and Web Link 2 (file 113, Tara, December 29, 2026): text fields under Realtor, Marketing links and information, not marked required.

### Copy a listing and public records: rules and Discovery doc (read December 29, 2026)

Discovery entries describe Matrix and planning, not confirmed Perchwell behavior.

- Decision Log, Listing duplication (Open Question): agents can copy any listing in the system, but not every field carries over. Photos carry over when copying your own listing, not someone else's. The list of fields that do not carry over is still to be identified.
- Realist (Open Question, API access pending): planned for go-live as optional tax data autofill in add/edit, same fields as Matrix. Systems & Integrations says it is confirmed for select customers.
- County, city, zip: a separate "Autofill from City Dictionary" action in Matrix fills all three; "Out of area" accepts anything.
- Popups (Open Question): re-entering a listing under the same office within 30 days triggers a hard block in Matrix.
- Centris deep links being evaluated include "Duplicate an existing listing".
- Rules: 04.07 allows one listing per Tax ID per property type classification; a property can be listed in more than one classification. 05.12: before relisting, review outstanding obligations with the previous listing office and seller. No rule found on copying listing data.

- Records window (file 114, Tara, December 29, 2026): title "We found 6 records for this address", text "Select a record to autofill the listing. You can review and edit the fields afterward." Each record shows address, property type (SingleFamilyResidence or RLSE), beds, baths, square feet, MLS number, "Listing" with a field count (154 to 198), and a status (Closed with date, Withdrawn). Sale and lease records show in the same list. Buttons: "Skip, fill in manually" and "Autofill with selected record". These labels differ from the earlier capture ("Skip, fill in myself", "Autofill with 1 record"), so articles 1 and 20 should use the new ones.
- From listing (file 115, Tara, December 29, 2026): Edit Listing tab, right panel, Autofill, From listing opens the same records window ("We found 3 records for this address"), listing records at the listing's own address, with only "Autofill with selected record" (dimmed until a record is selected) and an X; no Skip button. Seen on a Submitted, closed listing. No other way to pick a listing is shown.
- Autofill result on a new draft (files 116-120, Tara, December 29, 2026):
  - Filled: map pin and address (Street Number, Dir Pre, Name, Type, City, State, County, Zip, Zip + 4, Country), Special Sale Provision, ShowingTime Secure Remarks, Showing Instructions, Occupant Type, Public Remarks, Realtor Only Remarks, Driving Directions, and Listing distribution (Internet, Delayed Distribution, Third Party, Show Prop Address on Internet, IDX/VOW Display Comments).
  - Not filled: Photos, Floor Plans, Documents, although the source listing had media (Tara). Whether the source was the member's own listing is not confirmed. Three required fields remain; list price not captured.
  - Old remarks carry over as written (the sample says "Currently leased").
  - Remarks section (under Realtor) also holds Call Center Phone Number, Showing Considerations, and Public Remarks Agent Spanish.
  - Autofill also filled List Price, Listing Contract Date, and Expiration Date from the old record (Tara, December 29, 2026). She plans to ask the team whether that is intended.

- Copy option and public records (Tara, December 29, 2026): there is no Copy or Duplicate option today; an actions menu with duplicate is believed to be in development. A colleague confirms no public record or other non-MLS data source is supported yet; they are planned after Stellar resolves its public record provider relationship. Tara wants to confirm with Stellar which fields should not copy over.

## Article 21 research: validation errors and required fields (December 29, 2026)

None of the Discovery or rules items below is confirmed Perchwell behavior.

- Stellar rules: 04.26 (all listings must be complete and accurate; fine schedule in Article 11), 05.09 (use the current data entry form and complete all required fields), 05.01 (enter within five business days), 11.04 (violations are notified, fines; uncorrected for 30 days means suspension).
- Discovery, Matrix today: Coming Soon with Office Exclusive, Temporary Office Exclusive, or Delayed Distribution shows a validation error. Mismatched county, city, and zip is a validation error (Autofill from City Dictionary, or Out of area, avoids it). Some counties (example: Charlotte) validate the Tax ID format (open). A Volusia County Geolocation that does not match the address is a validation error (open). Re-entering a listing under the same office within 30 days is a hard block (open). There is no street address validation.
- Discovery, FHA words: Perchwell plans a submit check on listing descriptions; today's version is a warning the agent can override, and Stellar wants hard stops for some words (open).
- Matrix course notes (Matrix-era): a Validate button checks the whole form for missing required fields and warnings; Submit Listing leads to Input Succeeded or Input Warning; required fields are highlighted yellow and some become required from other answers. Perchwell P2 has no Validate button seen.
- Sandbox tests (file 121, Tara, December 29, 2026). No error appeared for: Coming Soon draft with Office Exclusive on; a city that does not match the county and zip (the listing submitted); random letters as Tax ID with Charlotte County; an Expiration Date in the past. Tara is raising these with the team.
- Coming Soon draft with Delayed Distribution set to Yes: Delayed Distribution Date filled itself (1/3/2027, five days after the test date) and was not editable. Progress read "All required fields complete" with no error count, and Submit was active.
- Retest (Tara, December 29, 2026): a new listing without autofill filled Delayed Distribution Date 5 days out again. Perchwell sets the date; it was not copied. Status used in the retest not stated.
- File 122 (December 29, 2026): with required fields empty the Progress panel reads "Required fields: 2" with a Jump to next link below it and the Show required fields only toggle. An empty required field (Floors in Unit/Home) shows "Please fill out this field." in red. Submit is dimmed and the header reads Changes not submitted.
- Tara confirmed (December 30, 2026): Jump to next takes you to the next empty field.

## Article 22 research: duplicate listings (December 30, 2026)

No Perchwell duplicate warning or removal option has been seen.

- Stellar rule 04.07: one listing per Tax ID number per property type classification, except multiple units in one building for Commercial. No second entry under a different bedroom count, subdivision, city, county, zip, or property style. A property can be listed in more than one property type classification where appropriate. Reporting: all duplicate listings are maintained concurrently; on sale, report the closing on only one MLS number and withdraw the others, or an automatic Level I fine applies.
- Stellar rule 04.15: a listing cannot be inactivated and reactivated to look new. A new listing number is valid only for a new listing agreement with a new office, or with the same brokerage dated at least 30 days after the prior agreement expired or was withdrawn. CDOM resets after 60 days off market.
- Discovery (Matrix today, open): re-entering a listing under the same office within 30 days is a hard block popup on submit.
- Discovery: nothing found on removing or deleting a duplicate listing.
- Sandbox duplicate test (Tara, December 30, 2026): nothing happened, no warning. Whether the second listing submitted, and whether a draft can be deleted, are not yet confirmed.

## Article 23 research: open houses (December 30, 2026)

No Perchwell open house form has been seen.

- Stellar rule 04.06 and Fine Matrix: no open house information in Public Remarks, and none in Driving Directions; warning with 3 business days, then fines from $50.
- Discovery Outcomes Document (Decision Log, Requirements Identified, Add/Edit Field Rules, Systems & Integrations): no open house entries.
- Matrix course notes (pp. 38-39, Matrix-era): open houses are added from Modify Listing through an Open House link. Types: Office Only, MLS Wide, Public, Virtual. Fields: date, start time, end time, remarks, and a Yes/No to make it active or save it for later. A More link adds several at once, then Submit Listing.
- Files 123, 124 (December 30, 2026): New open house on the Listings page opens a "Create Open House" window: Select listing (required), Date (required), Start time (required), End time (required), Type (required: Public, Broker, Appointment, Virtual), Showing Agent (required, defaults to the signed-in member, "(You)"), Open House Remarks. Note: "All open house times are local to the listing. Open house remarks may be visible to the public." Buttons: Create multiple, Create open house (dimmed until required fields are filled), and an X. No active or save-for-later option is shown.
- Files 125 to 127 (December 30, 2026): after Create open house a message reads "1 open house created for <address>". The calendar icon under Actions on a Listings row now opens a menu: Create new open house, View open houses. View open houses opens "Open houses for <address>" (URL ends /open-houses) with a New open house button, a Search box, filter and gear icons, and columns Date, Start, End, Type, Status (Active), Remarks, Created, Actions (pencil and trash icons). Tara does not see the open house on the listing details page.
- Files 128, 129 (December 30, 2026): the pencil opens "Edit Open House" (Date, Start time, End time, Type, Showing Agent, Open House Remarks, same note, Save changes; no listing field, no Create multiple). The trash icon opens "Cancel open house?" with "The open house on <date> will be marked as canceled." and buttons Cancel open house and Keep open house. After Cancel open house no message appears (Tara).

## Article 24 research: Stellar support paths (December 30, 2026)

Public organization contacts, from https://www.stellarmls.com/about/support. Stellar has not confirmed which paths it wants in the article.

- All teams: 800-686-7451 (toll-free), 407-960-5300 (local).
- MLS Support Center (all Stellar products and services): support@stellarmls.com, Live Chat and Remote Support on the page. Mon-Thu 8:00 a.m.-6:30 p.m., Fri 9:00 a.m.-6:30 p.m., Sat 8 a.m.-6 p.m.
- Administration & Membership (listing and account information, membership): admin@stellarmls.com. All listing corrections must be submitted in writing to that address and may need follow-up documents. Mon-Thu 8-5, Fri 9-5.
- Compliance & Data Integrity (compliance notices, rules): compliance@stellarmls.com. Mon-Thu 8-5, Fri 9-5. Fines FAQ: https://www.stellarmls.com/resources/rules-regulations/fines-and-violations-faqs
- Accounting (bills): accounting@stellarmls.com. Data Delivery (IDX, data licenses): datadelivery@stellarmls.com. No time zone is stated for any hours.
- Reciprocal listings (https://www.stellarmls.com/reciprocal-listings): for non-Stellar members of participating associations, for a fee. Submit the request with a letter of good standing, typed listing entry form, photos (at least one front exterior, .jpg or .zip), Public and Realtor Remarks and driving directions; up to 48 business hours, then payment, then the listing is activated. No compensation mentions.
- Discovery: only Stellar staff can edit or remove price and status history (Major Corrections). Reciprocal listings are keyed by Stellar staff today, and Stellar wants to change that.
- Nothing found on Citrus County transition questions or on third-party site display.

- Perchwell support for Stellar members (Tara, December 30, 2026): the chat box on the lower left of the screen, or support@perchwell.com.
- Skip, fill in manually (Tara, December 30, 2026): opens the Add/Edit form with the address filled out.
- Only one record can be selected for autofill (Tara, December 30, 2026).
- SqFt Heated and SqFt Total are in square feet (Tara, December 30, 2026).
- File 130 (December 30, 2026; Tara says Business Opportunity): searching "room" shows only a Space section (# of Restrooms, # of Hotel/Motel Rooms, # of Conference/Meeting Rooms), none required, and no Room Type field.
- Residential Lease has the Room Type field; it is not required (Tara, December 30, 2026).
- A discarded draft cannot be recovered; discard is the trash can icon (Tara, December 30, 2026).
- File 131 (December 30, 2026): typing "non-member" in the Selling Agent search box lists Non-Member Agent. Tara gave this as the answer for a buyer with no agent or a non-member agent. The listing header shows Submitted and MLS #, and the Autofill panel has a From listing button.
- A deleted photo cannot be recovered (Tara, December 30, 2026).
- The photo caption box is the photo description field (Tara, December 30, 2026).
- Perchwell does not add the virtual staging sentence to Public Remarks (Tara, December 30, 2026).
- Selecting a map search result changes only the pin, not the street, city, state, or zip fields (Tara, December 30, 2026).
- File 132 (December 30, 2026): searching a non-matching address from the map pin icon still lists unrelated or near results (for example a different street, a city, a place abroad). No option to place the pin by hand is visible.
- Dragging the pin moves the whole map, not the pin (Tara, December 30, 2026). No way found to place the pin by hand.
- Expected behavior (Tara, December 31, 2026): autofill fills List Price, Listing Contract Date, and Expiration Date, and does not copy photos, floor plans, or documents.
- File 133 (December 31, 2026 sandbox, Tara): Agent / office information holds List Agent (required), List Office, List Team, Co List Agent, Co List Office, Co List Team. Co list fields are not required.
- A status change takes effect on Submit, not on selecting the status (Tara, December 31, 2026).

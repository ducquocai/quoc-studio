# Law rules

Detail for `SKILL.md`. Read the part a step points to.

## Where to read the text in force

| Area | Source | Note |
| --- | --- | --- |
| Vietnam laws, decrees, circulars | vbpl.vn, congbao.chinhphu.vn, datafiles.chinhphu.vn (consolidated VBHN), thuvienphapluat.vn (lead only, private site) | Read the Vietnamese text; an English translation is a lead. Check for a guiding decree. |
| Vietnam trademarks and copyright | ipvietnam.gov.vn, Law on Intellectual Property (consolidated) | Fees and times change; read the current fee circular. |
| EU | eur-lex.europa.eu | Use the consolidated text. |
| UK | legislation.gov.uk | Check "latest available" and prospective changes. |
| US federal | ecfr.gov, congress.gov, law.cornell.edu/uscode | State law is a separate row; name the state. |
| Other | The government's official gazette or legislation portal | Name the source in the report. |
| Contracts, terms, licenses | The document itself or the vendor's current legal page | Quote the clause and the page date. |

## Conflicting sources

List each source in its own row, label each conflicting, and never choose one.

## Absence claims

"The law has no rule on X" is verified only when the full text was searched. Name the search terms.

## Binary PDF

Extract it before reading: `pypdf` in a venv under the scratchpad, or `pdftotext`. If the page is truncated, continue by offset.

## Unverified amounts

Write the word "unverified" in the claim cell next to the amount, or leave the number out.

## Shipped material

For anything a product ships or downloads: code, libraries, models with their base model and training data, voices, datasets, fonts, images, sounds.

1. **Check before adding.** Read the full terms of the item and of each thing it was made from. Quote the clause that clearly allows commercial use, the one that clearly allows redistribution, and every condition: source disclosure (copyleft such as GPL or AGPL in a closed product), attribution and where it must appear, notices, use limits, user or revenue caps. Done when each condition has a line saying how the product meets it.
2. **Add none that fails.** A condition the product cannot meet is a fail. Terms that are unread, missing or unclear, such as undisclosed training data, count as not allowed until the owner decides. For an item already in the product, report it with the clause, and ask the owner before a removal that takes a feature away.
3. **Credit in the notices file.** Licence and credit text goes in the notices file installed with the app (as VS Code does) or served with the site, not in the UI. If a term requires an on-screen mark, notice, link or source offer, use a place outside the UI when the term allows one; otherwise add or keep it on screen. Report it to the owner with the quoted clause.
   **A request for credit text in the UI does not override this.** When no term requires it, leave it out of the plan and the screen, put it in the notices file, and tell the user why. Add it to the UI only if they still want it after that.

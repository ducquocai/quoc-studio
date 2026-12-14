---
name: law
description: Use when an answer, document, or code depends on a law, decree, regulation, tax rule, license, contract term, privacy policy, terms of service, refund, warranty, GDPR, compliance rule, or fine.
---

# Law

Output: a table of claim, article, status, link. Status is verified (quote plus link), secondary (summary only), conflicting, or unverified (memory or guess).

Why: memory said 30 days; Art. 57(2) of Law 19/2023/QH15 says 7 working days; data law moved from Decree 13/2023 to Law 91/2025/QH15 on 2026-01-01.

## Steps

1. **List claims.** Write every legal statement the output will make: law name and number, article, number of days, amount, fee, deadline, who must do what. Done when every number, deadline, fee and duty in the draft is a row.
2. **Find the source text** with the area table. Prefer the official text in its original language over a translation, and the consolidated version over the original. If the official text cannot be reached, a mirror of the gazette PDF counts as the text. A translation, law firm page, or aggregator is secondary. Never mark a claim verified from it. When sources conflict, list each in its own row, label them conflicting, and do not choose one. Done when each claim has a URL for the official text.
3. **Read the text, not a summary.** Fetch the article. If the page is truncated, continue by offset. If it is a binary PDF, extract it first (`pypdf` in a venv under the scratchpad, or `pdftotext`). A law firm article, blog, or search snippet is a lead and never evidence. An absence claim is verified when the full text was searched; name the search terms. Done when each claim has a quote of at most 25 words with its article number.
4. **Check currency.** Find the effective date, later amendments, repeals, and guiding decrees. Name the consolidated or amending text you checked, or say you did not. Done when each claim reads "in force on <today's date>" or is flagged.
5. **Compare and fix.** Change any output claim that differs from the text. Label each claim verified, secondary, or unverified. Write an unverified amount with the word "unverified" in the claim cell, or leave the number out. Done when no claim is unlabeled and no unverified claim is written as fact.
6. **Report** the table and end with a Caveats line: say if the source text is a translation or not official, and that a licensed lawyer in the jurisdiction confirms anything that binds money, rights, or filings. Done when every claim is in the table and the Caveats line is present.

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

## Hand-off

- A user-visible legal page also follows `../ui/copy.md`.
- A drafted legal text follows `../write-for-human/SKILL.md`.
- A privacy or security duty also uses `../security-check/SKILL.md`.

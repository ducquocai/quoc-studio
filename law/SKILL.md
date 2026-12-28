---
name: law
description: Use when an answer, document, or code depends on a law, decree, regulation, tax rule, license, contract term, privacy policy, terms of service, refund, warranty, GDPR, compliance rule, or fine, when the legal rule itself is in question.
---

# Law

Output: a table of claim, article, status, link. Status is verified (quote plus link), secondary (summary only), conflicting (sources differ), or unverified (memory or guess).

Why: a rule stated from memory was contradicted by the official text, and a cited decree had already been replaced by a newer law.

## Steps

1. **List claims.** Write every legal statement the output will make: law and number, article, days, amount, fee, deadline, duty. Done when every number, deadline, fee and duty is a row, and every row of any fee table you sum is listed.
2. **Find the source text**: find the source in the area table in `rules.md`. Prefer the official text in its original language, consolidated version. A translation, law firm page, blog, search snippet, or aggregator is secondary and never verified. Done when each claim has a URL for the official text or a labeled secondary link, and sources that disagree are separate rows (see `rules.md`).
3. **Read the text, not a summary.** Fetch the article; extract a binary PDF first (see `rules.md`). Done when each claim has a quote of at most 25 words with its article number, and each absence claim names its search terms.
4. **Check currency.** Find the effective date, later amendments, repeals, and guiding decrees. Name the consolidated or amending text you checked, or say you did not. Done when each claim reads "in force on <today's date>" or is flagged.
5. **Compare and fix.** Change any claim that differs from the text. Label each claim verified, secondary, conflicting, or unverified. Done when every number in the output is quoted or computed from quoted rows, with each left-out row named and why, and any amount you could not verify says unverified.
6. **Report** the table and end with a Caveats line: say if the source is a translation or not official, and that a licensed lawyer in the jurisdiction confirms anything that binds money, rights, or filings. Done when every claim is in the table and the Caveats line is present.

## Shipped material

Before a product ships or downloads anything made by others (code, model, data, voice, font, media), follow Shipped material in `rules.md`.

## Hand-off

- A user-visible legal page also follows `../ui/copy.md`.
- A drafted legal text follows `../write-for-human/SKILL.md`.
- A privacy or security duty also uses `../security-check/SKILL.md`.

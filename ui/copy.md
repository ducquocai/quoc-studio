# Copy

Use for UI text or a report in any language; Vietnamese adds its own section. It builds on the global "plain technical language" rule in `AGENTS.md` and does not repeat it. It covers word choice and tone only; length and structure follow `AGENTS.md` and, when quoc-studio is active, `../quoc-studio/worker.md`.

## Every language

- Prefer simple, everyday words. Use a harder word only when it is really needed or it is the exact technical term. This is a preference, not a banned-word list.
- Write plain but not dumbed down. Keep the voice with concrete examples, varied sentence rhythm, and precision. Do not flatten the text into curt or robotic lines.
- Never replace a precise term with a long paraphrase.
- Name a feature or content with the word people already use for it in that language. Look it up, never translate it from another language or invent it. The evidence is two popular products first written in that language that use the word in the same sense. A foreign product's translated text does not count, however popular: "bản chép lời" for "transcript" is YouTube's translation, not proof people say it. With no such word, describe what the user gets in words that have this evidence. A foreign word people say passes on the same evidence.
- Use sentence case, no ALL CAPS words (acronyms such as API or VND stay as written), no exclamation marks, and a calm tone.
- Buttons are verbs, such as "Lưu thay đổi" or "Save changes".
- Errors say what happened in plain words, then the next step as an imperative: "Không lưu được. Kiểm tra kết nối mạng rồi thử lại."
- Use one term per concept across the whole product. Reuse the term the product already uses, unless it fails the term check below; a product-wide rename then follows the `ui` frozen-change rule. For a new concept, keep the English term only if users see it in English in their other tools, and record the choice in `CONTEXT.md` if one exists.
- Never mix English and Vietnamese in one label, except kept technical terms. Proper nouns, code, paths, and quoted UI text stay as written.

## Vietnamese

Goal: natural, premium Vietnamese, not machine translation.

- Write the way a native product writer would: short sentences, active voice.
- Do not copy English sentence structure word for word.
- Keep technical terms Vietnamese users already say in English (commit, deploy, token, cache). Do not translate them awkwardly.
- Use the word Vietnamese readers in that field say aloud (a dev, a finance team, a support team). Replace a word that is wrong for the context.
- When you address the user, say "bạn" every time. The product never calls itself "chúng tôi" or "tôi". In a report, the agent may use "tôi" for its own actions. Do not force "bạn" into strings that need no pronoun.
- Do not write "Vui lòng", "Quý khách", or "tiến hành".
- Use vi-VN formats: dd/mm/yyyy, 24-hour time (14:30), dots for thousands and a comma for decimals (1.234,56), and ₫ after the number. VND amounts have no decimals (1.234.000 ₫).
- Write correct diacritics everywhere. Use one accent-placement style per product (match existing strings, default hòa/thúy), and store text as Unicode NFC.

## Check

Before you commit UI text or send a report, reread every string against "Every language" and fix it. Check each Vietnamese string against the Vietnamese section too. Search all user-visible strings, not code, for "!". Search the Vietnamese ones for "Vui lòng", "Quý khách", "tiến hành", and any VND amount without ₫. The `real-test` grader, or the single verifier for a small change, checks 10 UI strings (or all if fewer), split about evenly across the languages the change uses. The author puts "sample 10 strings against ~/.agents/skills/ui/copy.md" in that agent's kickoff. For a report, the author rereads it against this Check before sending it; a PR reviewer checks report text only when the PR commits it.

**Term check.** The author writes one row per feature or content name in the new or changed text, such as recording, transcript, or summary: `term | what the user gets | source URL | source URL`. The rows go in the same kickoff. The checker takes every row, not a sample, and opens both sources. A term FAILS when its row is missing, a source does not show the word in that sense, or a source is translated text or a how-to that only explains a foreign word. Sounding fine to the author or the checker is not evidence.

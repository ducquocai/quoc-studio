# Copy

Use for UI text, a report, or a chat reply in any language; Vietnamese adds its own section. It builds on the global "plain technical language" rule in `AGENTS.md` and does not repeat it. It covers word choice and tone only; length and structure follow `AGENTS.md` and, when quoc-studio is active, `../quoc-studio/worker.md`.

## Every language

- Compose in the reader's language from the facts, as a native writer would say it to this reader. Before sending, reread each sentence as that native reader: rewrite any phrase nobody would say aloud, in verb choice, word order, or idiom. Rewriting changes no fact and adds none.
- Pick that language's natural form of address and politeness level, and keep it.
- Name a button, field, page, or document exactly as the reader's screen or paper shows it, even when it is in another language than the reply. A name in another language gets a short gloss in the reply's language the first time.
- Keep a term in English when people in that field say it that way (UI names follow the feature-name rule below); say the rest in their own everyday words. A law or process term uses the official name, with a short gloss the first time.
- Prefer simple, everyday words. Use a harder word only when it is really needed or it is the exact technical term. This is a preference, not a banned-word list.
- Write plain but not dumbed down. Keep the voice with concrete examples, varied sentence rhythm, and precision. Do not flatten the text into curt or robotic lines.
- Never replace a precise term with a long paraphrase.
- Name a feature or content with a word ordinary users of that language already say. Never translate the English name word by word. If no everyday word comes to mind, say what the user gets or does: "Xem nội dung dạng văn bản", not "Xem bản chép lời". A word the user says they do not know fails, whatever sources use it; add it to the list below.
- Rejected words: "bản chép lời" (transcript).
- Use sentence case, no ALL CAPS words (acronyms such as API or VND stay as written), no exclamation marks, and a calm tone.
- Buttons are verbs, such as "Lưu thay đổi" or "Save changes".
- Errors say what happened in plain words, then the next step as an imperative: "Không lưu được. Kiểm tra kết nối mạng rồi thử lại."
- Use one term per concept across the whole product. Reuse the term the product already uses, unless it is a rejected word; a product-wide rename then follows the `ui` frozen-change rule. For a new concept, keep the English term only if users see it in English in their other tools, and record the choice in `CONTEXT.md` if one exists.
- Never mix English and Vietnamese in one label, except kept technical terms. Proper nouns, code, paths, and quoted UI text stay as written.

## Vietnamese

Goal: natural, premium Vietnamese, not machine translation.

- Write the way a native product writer would: short sentences, active voice.
- Do not copy English sentence structure word for word.
- Keep technical terms Vietnamese users already say in English (commit, deploy, token, cache). Do not translate them awkwardly.
- Use the word Vietnamese readers in that field say aloud (a dev, a finance team, a support team). Replace a word that is wrong for the context.
- When you address the user, say "bạn" every time. The product never calls itself "chúng tôi" or "tôi". In a report or chat reply, the agent may call itself "tôi" or "mình". Do not force "bạn" into strings that need no pronoun.
- Do not write "Vui lòng", "Quý khách", or "tiến hành".
- Use vi-VN formats: dd/mm/yyyy, 24-hour time (14:30), dots for thousands and a comma for decimals (1.234,56), and ₫ after the number. VND amounts have no decimals (1.234.000 ₫).
- Write correct diacritics everywhere. Use one accent-placement style per product (match existing strings, default hòa/thúy), and store text as Unicode NFC.

## Check

Before you commit UI text or send a report, reread every string against "Every language" and fix it. Check each Vietnamese string against the Vietnamese section too. Search all user-visible strings, not code, for "!". Search the Vietnamese ones for "Vui lòng", "Quý khách", "tiến hành", and any VND amount without ₫. The `real-test` grader, or the single verifier for a small change, checks 10 UI strings (or all if fewer), split about evenly across the languages the change uses. The author puts "sample 10 strings against ~/.agents/skills/ui/copy.md" in that agent's kickoff. For a chat reply, the author rereads it silently. For a report, the author rereads it against this Check before sending it; a PR reviewer checks report text only when the PR commits it.

**Term check.** Applies only to a feature or content name that is new in this change and is not English. Skip names already in `CONTEXT.md`, unless the user rejected them. The checker fails a name on the rejected list. For any other name, the checker, not the author, searches it once: it passes when one news article or forum post written in that language for ordinary readers uses it in the same sense without explaining it. A translated page, or a vendor's own page, does not count. A page that does not open is not a failure; use another result. If none is found, use the descriptive wording instead, which needs no source.

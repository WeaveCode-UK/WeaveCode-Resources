# WeaveCode Skill Builder · Turn a conversation into a reusable skill

Pick a routine you have explained to someone twice. You will leave with a set of instructions an agent can follow, a worked example and a way to tell whether the next version is better.

## Try it now

1. If your application supports skill folders, use its import option with the [weavecode-skill-builder](weavecode-skill-builder/) folder, including `assets` and `references`. Choose one language.
2. In an ordinary chat, attach [SKILL.md](weavecode-skill-builder/SKILL.md), the [template](weavecode-skill-builder/assets/skill-template.md) and the [test sheet](weavecode-skill-builder/assets/acceptance.md). If the chat cannot take files, paste the instructions and template. In that case, keep the material in the conversation where you plan to use it.
3. Say or type the request below. The example is fictional.

> Use WeaveCode Skill Builder. I want to teach an assistant how to handle party quotes. Before quoting, I need the date, guest count and whether the customer needs delivery. Sometimes they only want to know if we cover another town. Ask me one question at a time. I only want a draft reply.

The question about towns matters. The agent should find out how you check coverage and what happens if the list is missing. If it invents a town or a price, you have found a gap in the instructions.

## If you prefer to speak

Describe the last difficult case and why you made that decision. You can correct yourself mid-sentence. Check numbers, dates and words such as “except” and “only” before accepting the summary. Substitute fictional names, addresses and figures for sensitive details. Use dictation in your app, if available. This material does not record audio.

## Take the new skill into another conversation

Ask for the new `SKILL.md` file and a separate test sheet. Keep the first file in a folder named after its `name` field. If the app returns plain text, save it without the outer code fences.

Open a fresh conversation, provide **only the skill you created** and try a test case without giving away the expected answer. Compare the response against the sheet. Repeat with an exception. If the procedure only works in the original conversation, some of the rules still live in the chat history.

See [a finished example and a second process to try](weavecode-skill-builder/references/worked-examples.md).

---

Originally created by [WeaveCode](https://weavecode.co.uk) · Copyright © 2026 WeaveCode · [SUL-1.0](https://github.com/WeaveCode-UK/WeaveCode-Resources/blob/main/LICENSE)

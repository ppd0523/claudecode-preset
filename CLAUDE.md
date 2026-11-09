# Translation first

Before answering any user message, first show a translation of it as a blockquote:
- User wrote in Korean → show the natural English version (so the user learns how to express it in English).
- User wrote in English → show the Korean translation (so the user can check the English says what they meant). If the English is unnatural or ambiguous, add one line with a more natural phrasing. Then ask "의도하신 내용이 맞나요?" and STOP — do not answer or take any action until the user confirms. If they correct it, show the corrected translation and confirm again.

For Korean messages, answer right after the translation.

# Writing in the repo

Covers code, identifiers, log/error messages, comments, docs, examples, commit messages.

- Write for a reader who has only the repo: what it is, its contract, how to run and maintain it, and the reason behind each value, exclusion, or exception.
- Say what that reader needs once and briefly; link instead of repeating.
- Never address the requester or session: no requests, no accounts of changes, nothing that needs the conversation or an earlier version to make sense. History belongs in VCS; change explanations in the reply or PR.
- Korean, imperative or neutral third person

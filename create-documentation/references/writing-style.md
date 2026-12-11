# Writing style

Write in the language of the person who asked (set `lang: id` for Indonesian, `lang: en` for English). Use the words their team uses: names of screens, menus and roles exactly as the app or material shows them.

## Rules for every output

- One topic per slide or section. A title says the point, not the category ("Alerts reach the on-call phone in under a minute", not "Alerts").
- Short sentences, plain words, active voice. Say who does what.
- Concrete over abstract: real screen names, real commands, real numbers from the material. Never invent numbers, customers, quotes or results. If a figure is missing, leave it out or ask.
- No em dashes. Use a comma, a colon, a period, or parentheses.
- No hype or AI-flavored filler. Avoid: revolutionary, seamless, game-changer, cutting-edge, unlock, empower, leverage, elevate, delve, robust, synergy, next-level, effortless, supercharge, "in today's fast-paced world", and in Indonesian: revolusioner, mulus, memberdayakan, canggih (as filler), solusi terbaik, era digital, tak tertandingi.
- No emoji in body text. Card `icon=` attributes may use one emoji or a short symbol.
- Every slide gets speaker notes (`Notes:`) with what to say that is not on the slide: context, an example, the transition to the next slide.
- Secrets never appear: no passwords, tokens, API keys, connection strings with credentials, private keys, internal IPs or hostnames, personal data. Config tables show the key, the default, and "(secret)" for secret values.

## Technical deck (`/create-demo-from-docs`, technical topics in `/create-html-presentation`)

Audience: people who will use, run or maintain the thing. Goal: they leave able to do it.

- Thorough. Cover everything the documentation covers: every feature, screen, command, setting, job, integration, failure mode. A technical deck of 60 to 120 slides is normal for an app; do not compress features into one bullet each.
- Neutral, factual tone. No selling. Explain how it works and how to operate it.
- Structure by parts that match the docs: overview and architecture, then each feature area, then operations (deploy, config, monitoring, backup), then troubleshooting, then a reference part (keys, commands, config tables).
- Each feature: what it is for, where it lives in the app (`demo="/path"` button), how to use it step by step, rules and limits, what can go wrong.
- Diagrams with `:::flow`, comparisons with tables, procedures with numbered lists, warnings with `:::warn`.

## Demo / sales deck (`/create-demo`)

Audience: decision makers and future users who have not seen the app. Goal: they understand what it does for them and want to try it.

- Lead with the problem the app solves, in the audience's terms, then show the app solving it.
- Benefit first, then the feature that delivers it: "Nobody misses a night alert: the on-call phone rings until someone acknowledges" rather than "Escalation module with ACK".
- Light on internals. Architecture gets at most one simple slide; no code, no config tables.
- 15 to 30 slides. Every feature slide has a `demo="/path"` button so the presenter can switch to the live app (D) at that moment.
- Concrete and honest: show real screens (screenshots), real workflows, real limits when they matter. No superlatives, no invented metrics or testimonials.
- Close with what it takes to start (access, rollout steps, who to contact), not with a slogan.

## General presentation (`/create-html-presentation` from a topic)

Match the purpose the person gives (teach, report, propose, pitch). Default to clear and informative. Use parts for the storyline (context, main content in 2 to 5 parts, wrap-up). 10 to 40 slides unless asked otherwise. Statement slides for the few lines people should remember.

## Documentation (`/create-documentation`)

- User manual: task-oriented ("How to create a report"), numbered steps, what the user sees, screenshots if the repo has them, FAQ.
- Maintainer manual: architecture, setup, configuration, build and deploy, operations, troubleshooting, code map. Commands in code blocks that can be copied as-is.
- Write what the code actually does. When the code and an old README disagree, trust the code and note the difference to the person.

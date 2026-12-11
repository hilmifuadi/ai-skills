<p align="center">
  <img src="./assets/banner-en.png" alt="Which one is actually worth it?" width="100%">
</p>

<p align="center">
  <b>English</b> · <a href="./README.id.md">Bahasa Indonesia</a>
</p>

Ever found a used PC or phone online that looks fine, and then spent the whole night wondering "is this actually worth it?"

With a custom PC it's worse, because every part has its own price. You open the marketplace, a few forums, YouTube benchmarks, and you end up more confused than when you started. Then there are the traps: the RTX 3060 that turns out to be the 8GB one, the gaming laptop with a low-watt GPU, the imported phone that won't work with your SIM, the "barely used" GPU that spent two years mining crypto.

So I made a skill for that. You send your AI the listings (screenshots or links), and it does the research for you: real local prices, benchmarks, the usual traps for your country, and a clear answer on which one to buy.

It works with any AI that supports skills or can read a link: Claude, ChatGPT, Gemini, and others.

## What you get

- **A 0–100 score per category** using the same rubric every time, with the benchmark numbers behind each score. No vibes.
- **Scoring based on what you need.** Gaming, local AI, video editing, camera, battery life. Say it in your prompt ("mostly for gaming") and the weights shift.
- **Value for money in your currency.** Points per local currency unit, the price of the parts vs the seller's bundle price, and how much to offer. Unless the seller says the price is fixed. Then don't be that person.
- **Monthly electricity cost** for PCs, based on your local tariff, plus how much room the build has for upgrades.
- **Phone registration checks.** Indonesia's IMEI registration, India's CEIR, Pakistan's PTA, Brazil's Anatel, Nigeria's NCC. An imported phone that loses signal after a month is not a deal.
- **A checklist for meeting the seller,** so you know what to test before you pay.

Two skills:

| Skill | For | What it scores |
|---|---|---|
| [`compare-pc`](./compare-pc/SKILL.md) | Custom PCs and laptops, new or used | Local LLM, AAA gaming, 4K rendering, multitasking, upgradability, electricity cost |
| [`compare-hp`](./compare-hp/SKILL.md) | Phones, new or used (a brand or series name is enough) | Performance, camera, display, battery, longevity, on-device AI, connectivity, registration status |

("HP" is what we call phones in Indonesia, where this started.)

## Six countries, six real tests

The skill was built for Indonesia, and it now knows the secondhand markets in India, Brazil, Pakistan, Nigeria and the Philippines too. It answers in your language and works out your market from the currency, marketplace or city in the listings.

To check it actually works, I ran one test per country with real listings found online in December 2026. Each run was a fresh AI session that only got the prompt below and the skill. Private sellers' usernames are replaced with `@seller_a`, `@seller_b`, and so on.

### Nigeria: three UK-used phones

> abeg help me compare these 3 UK-used phones, which one should I buy? I mainly use it for everyday stuff, pictures, social media and small gaming, and I want something that will last me 2-3 years.

The prompt never says "Nigeria". The skill picked it up from the ₦ prices, "UK-used" and Computer Village.

<p align="center"><img src="./assets/demo-intl/ng-result.png" alt="Nigeria result: Pixel 8 Pro is the most worth it" width="720"></p>

<details>
<summary>The listings it compared</summary>
<br>
<p align="center"><img src="./assets/demo-intl/ng-listing-1.png" alt="Galaxy S23 Ultra listing" width="560"></p>
<p align="center"><img src="./assets/demo-intl/ng-listing-2.png" alt="iPhone 14 Pro Max listing" width="560"></p>
<p align="center"><img src="./assets/demo-intl/ng-listing-3.png" alt="Pixel 8 Pro listing" width="560"></p>
</details>

### Pakistan: PTA approved or non-PTA?

> bhai budget around 1.1 lakh, I'm in Pindi. Shortlisted these 3 used iPhones, which one is the better value? PTA approved 13 or the non-PTA 15s? Will I have to pay PTA tax on the 15, and is the JV one safe?

The non-PTA iPhone 15s score higher on paper. Once you add the PTA tax, or find out the JV one will never take a Pakistani SIM, the boring PTA iPhone 13 wins.

<p align="center"><img src="./assets/demo-intl/pk-result.png" alt="Pakistan result: PTA iPhone 13 recommended" width="720"></p>

<details>
<summary>The listings it compared</summary>
<br>
<p align="center"><img src="./assets/demo-intl/pk-listing-1.png" alt="iPhone 13 PTA listing" width="560"></p>
<p align="center"><img src="./assets/demo-intl/pk-listing-2.png" alt="iPhone 15 non-PTA JV listing" width="560"></p>
<p align="center"><img src="./assets/demo-intl/pk-listing-3.png" alt="iPhone 15 non-PTA factory unlocked listing" width="560"></p>
</details>

### India: gaming plus a local LLM on ₹45k

> bhai help me decide. Budget is around 45k, I'm in Pune. I want something for gaming and also to run local LLMs for coding (I have a Claude subscription, want a local model as a helper). Which of these is actually worth it?

Two refurbished laptops from Cashify vs a used desktop on OLX. The desktop wins by a mile, but the skill also noticed the ad contradicts itself and is priced 35% below its parts, so it's a "buy only after you test it in person" kind of win.

<p align="center"><img src="./assets/demo-intl/in-result.png" alt="India result: OLX desktop is a conditional buy" width="720"></p>

<details>
<summary>The listings it compared</summary>
<br>
<p align="center"><img src="./assets/demo-intl/in-listing-1.png" alt="Asus TUF F15 refurbished listing" width="560"></p>
<p align="center"><img src="./assets/demo-intl/in-listing-2.png" alt="HP Pavilion Gaming refurbished listing" width="560"></p>
<sub>The OLX listing blocks automated screenshots, so it's not shown here.</sub>
</details>

### Brazil: three OLX gaming PCs (answered in Portuguese)

> usa a skill compare-pc: moro em São Paulo (capital) e tô entre esses 3 anúncios da OLX, orçamento uns 5 a 6 mil. qual desses vale mais a pena pra jogar?

Written in Portuguese, answered in Portuguese. Electricity is priced with the São Paulo tariff, and it reminds you to check the PSU voltage (127 V or 220 V depends on the city).

<p align="center"><img src="./assets/demo-intl/br-result.png" alt="Brazil result in Portuguese" width="720"></p>

<sub>OLX and Mercado Livre block automated screenshots, so only the result is shown.</sub>

### Philippines: TipidPC builds for gaming and editing

> sulit ba alin dito for gaming and some video editing (Premiere/DaVinci, mostly 1080p-4K vlogs)? taga-QC ako, budget ko mga 55-65k. medyo interested din ako mag try ng local AI pang coding pero secondary lang.

The best build had a seller with a negative rating and a listing marked "New" for a 2024 build. The skill still picked it, but only for a face-to-face deal after testing, with a plan B ready.

<p align="center"><img src="./assets/demo-intl/ph-result.png" alt="Philippines result" width="720"></p>

### Indonesia: used phones for daily use and photos

> bandingin 3 HP bekas ini dong, buat harian + sering foto2 (anak, makanan, jalan2). budget max 10,5jt. mana yg paling worth it & aman?

<p align="center"><img src="./assets/demo-intl/id-result.png" alt="Indonesia result in Indonesian" width="720"></p>

<details>
<summary>The listings it compared</summary>
<br>
<p align="center"><img src="./assets/demo-intl/id-listing-1.png" alt="Refurbished iPhone 15 listing" width="560"></p>
<p align="center"><img src="./assets/demo-intl/id-listing-2.png" alt="Used Galaxy S24+ listing" width="560"></p>
</details>

The full answers are much longer: spec tables, the evidence behind every score, a local LLM table per PC, parts vs bundle prices, electricity cost, the meetup checklist and sources. These are the summaries.

## How to use it

The easy way, paste this into your AI:

```text
Use the compare-pc skill from https://github.com/hilmifuadi/ai-skills to compare [screenshots / listing links]. I need it for ...
```

For phones, use `compare-hp` instead. You can also just name models, like "used iPhone 15 Pro vs Galaxy S24".

Screenshots work better than links. A lot of marketplaces (OLX, Facebook, Jiji) block AI tools from opening the page.

**Claude Code.** Install once, use it everywhere:

```bash
git clone https://github.com/hilmifuadi/ai-skills.git
cp -r ai-skills/compare-pc ai-skills/compare-hp ~/.claude/skills/
```

Then type `/compare-pc` or `/compare-hp`.

**Claude.ai.** Download the ready-made zip from [`dist/`](./dist/) (`compare-pc.zip` or `compare-hp.zip`) and upload it in **Settings → Skills**.

### Tips

- Use a good model and set the effort to high. It does a lot of research. One of my runs went through more than 175 sources, which I would never do by hand.
- Say what you need it for. "Gaming", "local AI", "camera", "needs to last 3 years" all change the weights.
- Only have one listing? Ask "is this worth it?" and it will find a comparison at the same price.
- No price in the listing ("make an offer")? It estimates the market price and tells you where to start.
- If your agent can't open marketplace pages, [Agent Reach](https://github.com/Panniantong/agent-reach) helps. The six tests above used it to read listings that block normal fetches.
- Sellers can use it too, to check if their price makes sense before posting.

## Your country isn't on the list?

It still works. It falls back to a generic profile and figures out your local marketplaces and tariffs by itself. If you know your market well, a profile is one markdown file in [`compare-hp/markets/`](./compare-hp/markets/) and [`compare-pc/markets/`](./compare-pc/markets/). PRs are very welcome.

## Also here: presentations and docs as one HTML file

Four more skills, for a different kind of "worth it": slides and manuals you can send as a single file. Fonts, images and scripts are inside, so it opens offline in any browser.

| Skill | For |
|---|---|
| [`create-html-presentation`](./create-html-presentation/SKILL.md) | Slides about any topic, from your notes or files |
| [`create-documentation`](./create-documentation/SKILL.md) | A user manual and a maintainer manual for the app or script in the current folder, built from the code |
| [`create-demo`](./create-demo/SKILL.md) | A short demo of your app that sells what the features do, with live demo mode |
| [`create-demo-from-docs`](./create-demo-from-docs/SKILL.md) | A complete technical deck from the docs (writes the docs first if there are none) |

Every presentation comes with a round camera frame (C), a pen with undo (P), speaker notes and a timer (N), a slide overview (O), and demo mode (D) that shows your running app inside the slides while the camera and pen keep working. Long slides scroll. The docs get a sidebar, search (Ctrl K), a dark theme and print. After building, the project skills offer to add the file to your app: a page and menu item for web apps, a `docs` command or menu entry for CLIs and scripts, a Help menu item for desktop apps. That change goes on a branch with a pull request.

See them in action: the [documentation](./docs/html/documentation.html) and the [presentation](./docs/html/presentation.html) of these skills were made by the skills themselves (download the file and open it in your browser).

**Claude Code:**

```bash
git clone https://github.com/hilmifuadi/ai-skills.git
cp -r ai-skills/create-html-presentation ai-skills/create-documentation ai-skills/create-demo ai-skills/create-demo-from-docs ~/.claude/skills/
```

Then type `/create-documentation` inside a project, or `/create-html-presentation` anywhere. Needs Python 3.8+, nothing else.

**Claude.ai:** turn on code execution in **Settings → Capabilities**, then upload the zips from [`dist/`](./dist/) in **Settings → Skills**. Each zip carries its own copy of the engine, so you can upload just the ones you want. In chat there is no repository, so you upload your material (README, notes, screenshots) and download the HTML.

## One last thing

If this saved you from a bad buy (or just from 20 open tabs), leave a star. If something looks off or you want to show me your results, [open an issue](https://github.com/hilmifuadi/ai-skills/issues). I read them.

Honest sellers, honest buyers, happy deals.

<sub>Scores come from a rubric and public data, not lab tests. Always check the item in person before you pay. · [MIT License](./LICENSE)</sub>

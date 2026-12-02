---
name: compare-hp
description: Compare or evaluate phones/smartphones (used or new, one unit or several, including input that only names a brand/series) on performance & gaming, camera, display, battery, longevity, on-device AI, connectivity, value for money, network/IMEI registration status and used-phone checks, with local secondhand-market pricing (Indonesia by default; also India, Brazil, Pakistan, Nigeria, Philippines). Use when /compare-hp or @compare-hp is invoked, or when asked to compare/evaluate phones in any language (e.g. "bandingkan HP", "HP bekas worth it gak", "compare these phones", "PTA approved or not", "comparar celular seminovo").
---

# Compare Phones

Evaluate one or compare several phones/smartphones (new or used) for the user's local market, with rubric-based scores across 7 categories, closing with **Value for Money** in local currency and **purchase safety** (network registration/IMEI, warranty, used condition).

## Language & Market (MANDATORY, decide first)

* **Answer language:** always reply in the user's language (the language of their message). Translate section titles, table headers and analysis. Keep option labels, model names and the bar-chart blocks exactly as specified.
* **Market detection** (first match wins):
  1. Market/country named by the user.
  2. Currency, marketplace, city or seller details in the listings (e.g. `Rp`/`Jt`/Tokopedia → ID, `₹`/Cashify → IN, `R$`/Mercado Livre → BR, `Rs`/PKR/"PTA approved" → PK, `₦`/Jiji/"London-used" → NG, `₱`/Carousell PH → PH).
  3. The user's language (Indonesian → ID, Portuguese → BR, Urdu → PK, Tagalog/Filipino → PH).
  4. Still unclear → ask one short question. If the user does not answer, use ID.
* **Load the market profile** `markets/<code>.md` from this skill's folder (`id`, `in`, `br`, `pk`, `ng`, `ph`). If you cannot read local files, fetch `https://raw.githubusercontent.com/hilmifuadi/ai-skills/main/compare-hp/markets/<code>.md`. Markets without a profile use `markets/_generic.md`.
* If the profile cannot be loaded, use the **Indonesia Essentials** below for ID. For other markets, apply the generic rules: local currency, local marketplaces found via research, prices marked `[Estimate]`, and blacklist + account-lock checks for registration status.
* The profile defines: **price format**, **value unit** (points per X), **price sources**, **operators to check bands against**, **network registration statuses**, and **local used-market risks**. Every rule below that mentions price, value, sources, operators or registration uses the active profile.
* Write `Market: <country> · Language: <language>` in the output legend.

### Indonesia Essentials (default market, always available)

* **Price format:** `8,5 Jt` (millions of Rupiah, max 1 decimal).
* **Value unit:** points per 1 million Rupiah (`Skor ÷ Harga Jt`).
* **Price sources:** Shopee, Tokopedia/TikTok Shop, Lazada, Blibli (prefer Official Store/Mall listings), brand stores; used: Tokopedia/Shopee used listings, OLX, Facebook Marketplace (highest scam risk). Bukalapak no longer sells physical goods. Distinguish **resmi**, **inter**, **BM** (unregistered IMEI) and **bekas** prices.
* **Operators:** Telkomsel, Indosat Ooredoo Hutchison, XLSmart (XL + Smartfren merger, 2025); all run commercial 5G. Check n40 and n3 first, then 2,6 GHz and 700 MHz (verify current bands via research).
* **Registration statuses:** **Resmi ID** / **Inter – IMEI Terdaftar** / **Inter – IMEI Tidak Jelas/Tidak Terdaftar** (⚠️ for the last). Unregistered IMEIs get no local signal. Check via Bea Cukai's IMEI page (beacukai.go.id/imei); Kemenperin's public checker closed in Sep 2025. Bea Cukai registration is free, so paid "unlock IMEI" services are a scam.

## Deep Research & Current Data (MANDATORY)

* **Open, real-time research:** Variant specs, benchmarks, camera/battery/display reviews, OS update policies, market prices and official availability in the active market **must be researched via web search / real-time deep research**.
* **No hardcoded product examples:** Do not rely on specific product/chipset/AI-model names fixed in these instructions. "Best on the market" benchmarks are always researched again at analysis time.
* **Local market prices:** Use the active profile's price sources. Distinguish **official**, **grey/imported** and **used** prices. List sources and price ranges in local currency.
* **Independent reviews > brand claims:** For camera, battery, display and throttling, prefer independent review test results over marketing numbers.

---

## Variant Resolution (Input Is Only a Brand/Series)

Users often only name a series ("A vs B") or even just a brand. Do not stop to ask. Resolve with these rules and write the assumptions in the output:

1. **Map all variants** of the series: RAM/storage, chipset differences per region, official local version vs international, 4G/5G variants.
2. **Default = the most commonly sold official variant in the active market.** Write it as `Assumed Variant: 8/256 · Official <market>` in the legend (ID: `Varian Asumsi: 8/256 · Resmi ID`).
3. **If variants differ significantly in chipset/camera** (not just storage): score the variant sold in the active market, and add a short note on how it differs from the others.
4. **If the series is not officially sold in the active market:** use the most common international variant, and it MUST go through the Network Registration Status rules.
5. **If only a brand without series** ("a good Xiaomi phone"): use the comparison phone's price range (or the user's stated budget) ±10%, pick the brand's best series in that range via real-time research, and explain the pick in 1 sentence.
6. **If year/generation is not stated:** assume the latest generation still on sale; for used, the generation most widely available at the stated price.
7. **If the input is at ecosystem/class level** ("Android flagship", "best gaming phone"): pick the **officially sold** phone (in the active market) with the highest overall performance in that class based on real-time research, not the most popular one. If two candidates are close (e.g. different strengths: camera vs performance), show both (max 3 options total) and explain the selection in 1 sentence.
8. **Score only the assumed variant.** Advantages of other variants (more RAM, storage, different chipset) may be mentioned in notes but **must not raise the score** of the variant being evaluated.

Ask the user only if an assumption would drastically change the final recommendation AND cannot be covered by showing two variants.

---

## Standard Benchmark Scoring System (Scale 0 - 100)

### Reference Benchmarks (Gold Standard = Score 100)

Determine via real-time research and write in the output:
* **Reference Phone:** the strongest flagship available at analysis time (may differ per category, e.g. camera king ≠ battery king).
* **Reference Game:** the heaviest mobile game currently used as a benchmark.
* **Reference On-device AI Model:** the **largest/best** open-weights model that **fits in the RAM of the phone with the most RAM on the market** at Q4 quantization, with 4K-token context and ≥4GB RAM left for the system. Do not pick a small model just because its data is available.

All references **must be written with concrete names** (phone name per category, game title, model name + size + quantization), not descriptions like "the best camera flagship".

### Scoring Rubric per Category (mandatory, for consistent scores)

Interpolate linearly between anchors. Any score outside the anchors must be justified.

**Score Evidence (MANDATORY, per category per option):** Every score needs one evidence line in the analysis, formatted as
`Metric → Value (source) → Nearest anchor → Score`, e.g. `Stress test stability → 72% (source) → anchor 75 → 76`.
* Use the metric **named in the anchor** (FPS & stability, PWM Hz, battery test duration, charging minutes, remaining update years, tok/s, 5G bands, etc.).
* For one category, use the **same test source** for all options so it is fair.
* If data is not found, write `not found`/`estimate` and choose the **more conservative** score.
* Features outside the rubric criteria (S Pen, DeX, ecosystem, etc.) are discussed in the analysis/conclusion but **do not add to the category score**.

**1. Performance & Gaming**
| Score | Criteria |
|---|---|
| 100 | Reference Game at highest settings ≥60 FPS stable for 30 minutes; stress test stability ≥80%; body temperature stays comfortable |
| 75 | High settings ≥60 FPS with small drops, OR stress test stability 65–79% |
| 50 | Medium settings ≥60 FPS, or high ~30–45 FPS; noticeable throttling |
| 25 | Only low settings playable (30–60 FPS) |
| 0 | Reference Game not playable |
Factors: chipset, sustained performance, cooling system, RAM, storage speed (UFS generation), heavy daily apps.

**2. Camera**
| Score | Criteria |
|---|---|
| 100 | On par with the current top camera class: large main sensor, quality optical (periscope) telephoto, excellent low light & HDR, consistent 4K60 video on all lenses with top stabilization |
| 75 | Very good main camera + decent ultrawide/optical tele; good low light; 4K60 video on the main camera |
| 50 | Good main camera in daylight, average low light, no optical tele, 4K30 video |
| 25 | Basic camera: high noise in low light, 1080p video, weak stabilization |
| 0 | Poor photo/video quality in all conditions |

**3. Display**
| Score | Criteria |
|---|---|
| 100 | LTPO OLED (adaptive refresh up to ≥120Hz), top-class peak brightness, high-frequency PWM/DC dimming, sharp resolution, latest-gen cover glass |
| 75 | 120Hz OLED, bright outdoors, reasonable PWM |
| 50 | 60–90Hz OLED, or a quality 120Hz LCD |
| 25 | 60–90Hz HD+ LCD, dim outdoors |
| 0 | Poor display (dim, washed-out colors, low resolution) |
Must report measured peak brightness (nits) and PWM frequency/dimming method (Hz) per option; if PWM is not found, write `not found`.

**4. Battery & Charging**
`Score = 75% × Endurance Score + 25% × Charging Score`

*Endurance*: use **one and the same independent battery test** for all options and the battery Reference Phone (name the test and source, e.g. one reviewer's web-browsing or active-use test):
`Endurance Score = min(100, Option Result ÷ Reference Phone Result × 100)`

*Charging* (with a supported official charger):
| Score | Criteria |
|---|---|
| 100 | 0–100% ≤30 minutes + wireless charging |
| 75 | 0–100% ≤45 minutes (wireless present) |
| 50 | 0–100% ≤70 minutes |
| 25 | 0–100% >70 minutes |
| 0 | >120 minutes |
No wireless charging: subtract 10 points from the Charging Score.

For used phones: multiply the Endurance Score by the actual battery health (e.g. 85% → ×0.85; see Checklist).

**5. Longevity & Build**
| Score | Criteria |
|---|---|
| 100 | **Remaining** OS & security update support ≥6 years from today, IP68, metal frame + latest cover glass, official service centers & spare parts easy to get in the active market |
| 75 | 4–5 years remaining support, IP67/68, solid build |
| 50 | 2–3 years remaining support, IP54+ |
| 25 | ≤1–2 years remaining support, no IP rating, plastic build |
| 0 | No longer receives any updates |
Count the **remaining** support from today's date (important for used phones), not the total promise at launch.
If the vendor has **no specific official update promise**: use the documented official minimum (product sheet/regulation); the vendor's historical track record may add **at most +5 points** with evidence from previous generations. State the basis used.

**6. On-device AI**
`Score = 70% × Local LLM Score + 30% × Vendor AI Features Score`

*Local LLM* (generate/decode speed, 4K context; phone speed is limited by memory bandwidth, so these anchors are deliberately realistic):
| Score | Criteria |
|---|---|
| 100 | Reference Model fits in RAM & runs ≥8 tok/s |
| 75 | Reference Model 4–7 tok/s, OR a model ±half the Reference size ≥15 tok/s |
| 50 | Only 3–4B-class models run smoothly (≥15 tok/s) |
| 25 | Only ≤2B models run smoothly, or 3–4B models <8 tok/s |
| 0 | Cannot run local models |

*Vendor AI Features:*
| Score | Criteria |
|---|---|
| 100 | Complete built-in AI features, mostly on-device (offline), support the user's language, available in the active market's region |
| 75 | Complete but mostly cloud-based, the user's language supported |
| 50 | Limited, or mostly not supporting the user's language / not available in the active market |
| 25 | Minimal |
| 0 | None |

Factors: total RAM & free RAM of **the evaluated variant**, memory bandwidth, NPU, local LLM runtime/app support. Report the recommended local model for the phone (name, size, quantization) + estimated tok/s; if the tok/s number comes from another phone, name that phone.

**7. Connectivity**
| Score | Criteria |
|---|---|
| 100 | 5G with full coverage of the bands used by the active market's operators, latest Wi-Fi generation, NFC, eSIM + dual SIM, fast USB generation + video out |
| 75 | One of the above missing |
| 50 | Limited 5G bands or several features missing (e.g. no NFC/eSIM) |
| 25 | 4G only, old Wi-Fi, no NFC |
| 0 | Connectivity problems on the active market's networks |
Must check the evaluated variant's 5G/4G bands against the active market's operator bands, and the SIM configuration (physical/eSIM) of the official local variant.

### Overall Score Formula (must be calculated, not guessed)

`Overall = Σ (Category Score × Weight)` → rounded to the nearest integer. Show the calculation briefly in the analysis.

### Weight Modes

Default is **Balanced Mode**. If the user names a need ("for gaming", "for content", "long-lasting"), use the matching mode or the user's custom weights (must total 100%). State the mode used in the output.

| Category | Balanced (default) | Gaming Focus | Camera/Content Focus | Durable Daily Driver | AI Focus |
|---|---|---|---|---|---|
| Performance & Gaming | 20% | 35% | 15% | 10% | 15% |
| Camera | 20% | 10% | 40% | 15% | 10% |
| Display | 15% | 20% | 15% | 15% | 10% |
| Battery & Charging | 15% | 15% | 10% | 25% | 15% |
| Longevity & Build | 15% | 10% | 10% | 25% | 10% |
| On-device AI | 10% | 5% | 5% | 5% | 35% |
| Connectivity | 5% | 5% | 5% | 5% | 5% |

---

## Network Registration Status & Purchase Safety (MANDATORY)

* Every option must get the **registration status defined by the active market profile** (ID: **Resmi ID** / **Inter – IMEI Terdaftar** / **Inter – IMEI Tidak Jelas/Tidak Terdaftar**).
* Options with an **unclear/unregistered/blocked status** must get a ⚠️ red warning (risk of no signal on local operators, or blocked/stolen device) and **must not be recommended as the primary pick** unless the user states they accept the risk.
* Advise checking the IMEI through the official channel the profile names (find its current URL via real-time research) before transferring money. Markets without a registration whitelist still check the stolen/blacklist database and account locks (iCloud/Google FRP).
* Distinguish warranty: **official brand** vs **distributor/store** vs **no warranty**, and state remaining warranty for used phones.

---

## Special Input Cases

### Only 1 Phone ("is this phone worth it?")
* Research in real time the **best-value phone in the same price range (±10%)** (new official and/or used), and use it as a shadow comparison labeled `New Market Benchmark (Price)` and/or `Used Market Benchmark (Price)`. Translate these labels to the answer language.
* Run the full output format. No empty charts.
* The conclusion must give a firm verdict: **Above Market / At Market / Below Market**, with the Overall score gap and value-points gap.

### Listing Without Price ("make an offer", "PM", "tawar aja", etc.)
* Use a **real-time market price estimate** for that variant & condition as a provisional price, marked e.g. `(~6 Jt [Estimasi])`.
* The value ranking is marked **(provisional)**; the negotiation strategy becomes an **opening offer** and **maximum price**.

---

## Option Labels — Never Use "Phone A/B/C"

**Label source priority:**
1. **Seller username / account name / store name** (use `@` for usernames).
2. **Distinctive feature:** condition (mint used, sealed), status (official/grey import), bonus items, meetup location, color, seller name.
3. **Fallback:** short series name, only if 1 and 2 are unavailable (e.g. the user compares two new series without listings).

**Label rules:**
* Format: `Label · Variant (Price)` using the market's price format, e.g. `@gadget_bdg · 12/256 (8,5 Jt)`. Max ±38 characters. Prices rounded to max 1 decimal (`29,5 Jt`, not `29,499 Jt`).
* Unique across options; consistent and identical in ALL output sections.
* Show a **legend** at the start: Label → full series, variant (assumed or confirmed), registration status, listing link.

---

## Visual Chart Format Rules

The **Text-Bar Progress Chart** MUST be shown for the **Overall Score AND ALL 7 CATEGORIES** without exception.

Bar precision rules:
1. **All charts MUST be wrapped in a code block** (```text ... ```) so they are monospace and aligned on phone and desktop.
2. **Label on its own line** directly above the bar.
3. **Characters inside `[...]` MUST total exactly 40** (a combination of `█` and `░`).
   * `█` = `Math.round((Score / 100) * 40)`, `░` = `40 - █`
   * If possible, generate the bars with code so the block count is exact.
4. Mark the Overall winner with `(Winner)`; options with a registration problem get `⚠️ IMEI` after their Overall score.

### Mandatory Standard Chart Format

(The example uses Balanced Mode and the Indonesian market; the Overall scores follow the weight formula.)

```text
==================================================
[OVERALL BENCHMARK SCORE SUMMARY]
==================================================
@gadget_bdg · 12/256 (8,5 Jt)
[██████████████████████████████░░░░░░░░░░] 75/100

Flagship Inter COD Bekasi (9 Jt)
[███████████████████████████████░░░░░░░░░] 77/100 (Winner) ⚠️ IMEI

Pak Budi · 8/256 Resmi (6 Jt)
[██████████████████████████░░░░░░░░░░░░░░] 65/100

==================================================
[BREAKDOWN PER CATEGORY VISUAL SUMMARY]
==================================================
1. Performance & Gaming (20%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [███████████████████████████████░░░░░░░░░] 78/100
   Flagship Inter COD Bekasi (9 Jt)
   [██████████████████████████████████░░░░░░] 85/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [████████████████████████░░░░░░░░░░░░░░░░] 60/100

2. Camera (20%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [████████████████████████████░░░░░░░░░░░░] 70/100
   Flagship Inter COD Bekasi (9 Jt)
   [███████████████████████████████████░░░░░] 88/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [██████████████████████░░░░░░░░░░░░░░░░░░] 55/100

3. Display (15%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [████████████████████████████████░░░░░░░░] 80/100
   Flagship Inter COD Bekasi (9 Jt)
   [██████████████████████████████████░░░░░░] 85/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [████████████████████████████░░░░░░░░░░░░] 70/100

4. Battery & Charging (15%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [█████████████████████████████████░░░░░░░] 82/100
   Flagship Inter COD Bekasi (9 Jt)
   [██████████████████████████░░░░░░░░░░░░░░] 65/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [██████████████████████████████████░░░░░░] 85/100

5. Longevity & Build (15%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [██████████████████████████████░░░░░░░░░░] 75/100
   Flagship Inter COD Bekasi (9 Jt)
   [████████████████████████░░░░░░░░░░░░░░░░] 60/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [████████████████████████████░░░░░░░░░░░░] 70/100

6. On-device AI (10%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [████████████████████████░░░░░░░░░░░░░░░░] 60/100
   Flagship Inter COD Bekasi (9 Jt)
   [█████████████████████████████░░░░░░░░░░░] 72/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [████████████████░░░░░░░░░░░░░░░░░░░░░░░░] 40/100

7. Connectivity (5%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [██████████████████████████████████░░░░░░] 85/100
   Flagship Inter COD Bekasi (9 Jt)
   [████████████████████████████████░░░░░░░░] 80/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [██████████████████████████████░░░░░░░░░░] 75/100
```

Example calculation for @gadget_bdg · 12/256: 78×0.20 + 70×0.20 + 80×0.15 + 82×0.15 + 75×0.15 + 60×0.10 + 85×0.05 = 75.4 → **75**.

Example note: `Flagship Inter COD Bekasi` has the highest score but carries ⚠️ IMEI, so **the primary recommendation goes to the safe option with the next-highest score** (`@gadget_bdg · 12/256`), unless the user states they accept the risk.

---

## Value for Money Module

* **Value points:** `Value = Overall Score ÷ Price in the market's value unit` (ID: per 1 million Rupiah), 2 decimals, ranked.
* **Official vs Grey Import vs Used:** Show the price gap between the three for the same series where available, so it is clear whether the gap is worth the warranty and registration safety.
* **Estimated resale value:** expected resale price 1–2 years out, based on used-price trends for that series/brand in the active market (real-time research).
* **Negotiation strategy:** Opening offer & target price for used listings, unless the seller states a firm/NETT price.

Example (ID): Pak Budi · 8/256 Resmi 65 ÷ 6 = **10.83** · @gadget_bdg · 12/256 75 ÷ 8.5 = **8.82** · Flagship Inter COD Bekasi 77 ÷ 9 = **8.56**

## Used Phone Physical Check Module

Mandatory when any option is used. Add the profile's local risks:
* **Accounts & Security:** make sure the iCloud/Google (FRP) account is signed out, the phone can be factory-reset in front of the buyer, check registration/blacklist status before paying, IMEI on the phone = IMEI on the box.
* **Battery:** battery health (% in settings or a diagnostic app), charge cycles, no swollen body.
* **Display:** OLED burn-in/ghosting (full grey/white screen test), dead pixels, even touch response, signs of a replaced screen (non-genuine part notice, different color/brightness).
* **Camera:** all lenses work, OIS does not shake/rattle, autofocus, no dust/fungus in lenses.
* **Biometrics & Sensors:** Face ID/fingerprint, proximity, speaker/mic, vibration, NFC.
* **Repair history:** check the parts-history menu (if any), screws/body adhesive; water resistance may no longer be guaranteed once opened.
* **Network:** test the user's own operator SIM (signal, 4G/5G, calls).
* **Accessories:** box, receipt, remaining warranty, charger (if promised).

---

## Comparison Output Format

1. **Label Legend, References & Mode:** `Market · Language` line, legend per option (series, assumed/confirmed variant, registration status, link), then Reference Phone/Game/Model and Weight Mode.
2. **Complete Visual Summary:** text-bar charts in a code block for Overall AND all 7 categories.
3. **Main Spec Comparison Table:** side by side with column headers using the labels (chipset, RAM/storage, display, camera, battery/charging, remaining OS updates, IP rating, connectivity, registration status, warranty).
4. **Detailed Analysis per Category:** rubric-based with real-time review data, including the local AI model recommendation per phone and the Overall calculation.
5. **Value for Money & Negotiation:** value-points table, official vs grey vs used, estimated resale value, offer recommendations.
6. **Registration Status & Warranty:** risk summary per option.
7. **Used Phone Physical Checklist:** if any option is used.
8. **Conclusion & Final Recommendation:** a firm decision on which option is the most *worth it* (and for which user type, if it differs per mode).
9. **Sources:** review, benchmark and price-listing links used, collected at the end (inline citations may be added but do not replace this list).

## Self-Check Before Sending (MANDATORY)

Re-check and fix before answering:
- [ ] Answer is in the user's language; `Market · Language` line is present and the active market profile (or Indonesia Essentials) was applied.
- [ ] All references (phone per category, game, AI model) are written with concrete names.
- [ ] All 9 Output Format sections are present and in order (the used checklist may be skipped if there are no used options).
- [ ] Every category score has a Score Evidence line using the anchor metric; no points from features outside the rubric or from other variants.
- [ ] Every bar has exactly 40 characters and `█` count = `round(Score × 0.4)` (recount each bar; if a code tool is available, generate bars with code).
- [ ] Labels are identical in every section, **including price in the category breakdowns**, with prices in the market format and max 1 decimal.
- [ ] Overall, Battery (75/25) and On-device AI (70/30) calculations match their formulas.
- [ ] Every option has a registration status & warranty type.

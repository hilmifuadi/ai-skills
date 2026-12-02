<p align="center">
  <img src="./assets/banner.svg" alt="ai-skills — mana yang paling worth it?" width="100%">
</p>

<p align="center">
  <b>Berhenti buka 20 tab cuma buat milih PC atau HP bekas.</b><br>
  Lempar screenshot listing ke AI, biar dia yang riset, ngitung, dan kasih vonis.
</p>

<p align="center">
  <sub><b>Built for Indonesia 🇮🇩, secondhand-market-aware for India 🇮🇳, Brazil 🇧🇷, Pakistan 🇵🇰, Nigeria 🇳🇬 &amp; the Philippines 🇵🇭. Answers in your language.</b></sub>
</p>

<p align="center">
  <a href="#-cara-pakai"><img alt="Claude" src="https://img.shields.io/badge/Claude-✓-D97757?style=for-the-badge"></a>
  <a href="#-cara-pakai"><img alt="ChatGPT" src="https://img.shields.io/badge/ChatGPT-✓-10A37F?style=for-the-badge"></a>
  <a href="#-cara-pakai"><img alt="Gemini" src="https://img.shields.io/badge/Gemini-✓-4285F4?style=for-the-badge"></a>
  <a href="./LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-FFB547?style=for-the-badge"></a>
</p>

---

## 😵 Kenal nggak sama situasi ini?

Nemu PC/HP bekas yang kelihatannya oke, terus mulai deh:

- **Tab di mana-mana.** Tokopedia, Shopee, FB Marketplace, grup jual-beli, YouTube benchmark, forum… semua dibuka cuma buat satu listing.
- **Harga pasaran nggak jelas.** Satu seller pasang 5,5 Jt, yang lain 8,5 Jt, barangnya sama. Ini murah atau kemahalan?
- **Spek beda-beda, susah dibandingin.** RTX 3080 + RAM 32GB vs RTX 4060 Ti + monitor 240Hz. Mana yang menang? Monitornya dihitung berapa?
- **Jebakan yang baru ketahuan belakangan.** RTX 3060 *8GB* (bukan 12GB), laptop dengan TGP rendah, HP inter yang IMEI-nya nggak terdaftar, GPU bekas mining.
- **Takut salah waktu COD.** Harus cek apa aja? Nawar berapa?

Ujung-ujungnya cuma satu pertanyaan:

> ## **"Jadi… yang mana yang paling worth it?"**

## ✨ Solusinya: kasih ke AI, terima beres

Skill di repo ini ngajarin AI cara menilai kayak **teman yang ngerti hardware dan paham pasar Indonesia**. Konsisten, ada angkanya, dan nggak asal tebak.

| Yang biasanya kamu kerjain manual | Yang dikerjain skill ini |
|---|---|
| Buka puluhan situs buat cek harga | Riset harga pasaran Indonesia real-time (baru, bekas, resmi, inter) |
| Nebak-nebak mana yang lebih kencang | **Skor 0–100** per kategori pakai rubrik tetap + bukti benchmark |
| Bingung paket plus monitor itu worth it atau nggak | **Harga ketengan vs paket** dan **poin per juta rupiah** |
| Nggak tahu harus nawar berapa | **Harga buka, target deal, batas atas** |
| Lupa ngecek ini-itu waktu COD | **Checklist cek fisik** barang bekas (GPU, baterai, IMEI, dll.) |
| Ragu sama keputusan sendiri | **Vonis tegas**: pilih yang mana, dan buat tipe pengguna seperti apa |

### Skill yang tersedia

| Skill | Buat apa | Kategori yang dinilai |
|---|---|---|
| 🖥️ [`compare-pc`](./compare-pc/SKILL.md) | PC rakitan & laptop, baru/bekas | Local LLM, AAA Gaming, Render 4K, Multitasking, Upgradability + biaya listrik |
| 📱 [`compare-hp`](./compare-hp/SKILL.md) | HP baru/bekas, bisa cuma sebut merk/seri | Performa, Kamera, Layar, Baterai, Longevity, On-device AI, Konektivitas + status IMEI |

### 🌍 Paham pasar bekas di 6 negara

Jawaban selalu ngikut bahasamu, dan pasarnya dideteksi otomatis dari mata uang, marketplace, atau bahasa yang kamu pakai. Tiap negara punya profil sendiri (format harga, sumber harga, tarif listrik, operator, dan cek registrasi HP):

| Pasar | Cek khas yang dijalankan |
|---|---|
| 🇮🇩 Indonesia | Cek IMEI Bea Cukai (CEIR), resmi vs inter vs BM, tarif PLN per golongan |
| 🇮🇳 India | Cek KYM/CEIR Sanchar Saathi, IMEI hasil tamper, tarif listrik per negara bagian |
| 🇧🇷 Brazil | Homologasi Anatel, cek HP curian Celular Seguro, bandeira tarifária, voltase 127/220 V |
| 🇵🇰 Pakistan | PTA/DIRBS (8484), pajak PTA paspor vs CNIC, HP patched/JV, load-shedding |
| 🇳🇬 Nigeria | Cek IMEI NCC (*315#), "London-used" vs "Naija-used", tarif Band A–E NERC |
| 🇵🇭 Filipina | Openline vs locked (GPP), blokir IMEI curian NTC, tarif Meralco |

Negara lain tetap jalan pakai profil generik. Mau negaramu punya profil sendiri? [Buka issue atau PR](https://github.com/hilmifuadi/ai-skills/issues).

<details>
<summary><b>🇬🇧 In English</b></summary>
<br>

Agent skills that turn your AI into a friend who knows hardware **and** your local secondhand market. Send screenshots or links of used PC or phone listings and get 0–100 rubric scores, local market prices, value per local currency, an offer price, and a used-hardware checklist, in your own language.

Built for Indonesia, with secondhand-market profiles for India, Brazil, Pakistan, Nigeria and the Philippines (IMEI/PTA/Anatel registration checks, local marketplaces, electricity tariffs). Other countries use a generic profile. Usage is the same as below: `/compare-pc`, `/compare-hp`, or *"Use the compare-pc skill from https://github.com/hilmifuadi/ai-skills to compare [listings]"*.
</details>

## 🎬 Contoh nyata: 4 listing PC bekas, 1 prompt

**1. Kirim screenshot listing dan satu kalimat.** Udah, itu aja.

<p align="center"><img src="./assets/demo/1.png" alt="Prompt: screenshot 4 listing + 'pakai skill compare-pc, bandingkan'" width="600"></p>

**2. Langsung dapet skor yang gampang dibaca.**

<p align="center"><img src="./assets/demo/2.png" alt="Overall benchmark score summary" width="640"></p>

**3. Spek berdampingan, jebakan langsung kelihatan** (misal RTX 3060 *8GB* yang bus-nya cuma 128-bit).

<p align="center"><img src="./assets/demo/4.png" alt="Tabel perbandingan spesifikasi" width="720"></p>

**4. Value per rupiah, harga ketengan, dan strategi nawar.**

<p align="center"><img src="./assets/demo/6.png" alt="Tabel value for money" width="720"></p>
<p align="center"><img src="./assets/demo/8.png" alt="Harga ketengan vs paket & strategi tawar" width="640"></p>

**5. Vonis akhir yang jelas.**

<p align="center"><img src="./assets/demo/10.png" alt="Kesimpulan & rekomendasi akhir" width="720"></p>

<details>
<summary><b>Lihat hasil lengkapnya</b> (breakdown kategori, upgradability, analisis Local LLM, biaya listrik, checklist COD)</summary>
<br>
<p align="center"><img src="./assets/demo/3.png" alt="Breakdown per kategori" width="640"></p>
<p align="center"><img src="./assets/demo/11.png" alt="Breakdown Upgradability &amp; Longevity" width="640"></p>
<p align="center"><img src="./assets/demo/5.png" alt="Analisis detail & rekomendasi Local LLM" width="640"></p>
<p align="center"><img src="./assets/demo/7.png" alt="Estimasi biaya listrik bulanan" width="720"></p>
<p align="center"><img src="./assets/demo/9.png" alt="Checklist cek fisik barang bekas" width="640"></p>
</details>

<sub>Nama akun penjual di screenshot sudah disamarkan. Contoh di atas dijalankan di Gemini; skill yang sama juga jalan di Claude dan ChatGPT.</sub>

## 🚀 Cara Pakai

**Paling gampang (agent mana aja yang bisa baca web):** tinggal bilang

```text
Pakai skill compare-pc dari https://github.com/hilmifuadi/ai-skills, bandingkan [screenshot / link listing]
```

Ganti `compare-pc` jadi `compare-hp` buat HP. Contoh: *"bandingin iPhone flagship terbaru vs Android flagship terbaru"*.

**Claude Code.** Pasang global sekali, langsung kepakai terus:

```bash
git clone https://github.com/hilmifuadi/ai-skills.git
cp -r ai-skills/compare-pc ai-skills/compare-hp ~/.claude/skills/
```

Abis itu panggil `/compare-pc` / `/compare-hp`, atau langsung minta bandingin spesifikasi.

**Claude.ai.** Download folder skill, zip, terus upload lewat menu **Settings → Skills**.

### Tips biar hasilnya makin tajam

- Sebut kebutuhanmu, misal *"buat main game"*, *"buat local LLM"*, atau *"yang awet"*. Bobot penilaian bakal disesuaikan.
- Sertakan harga dan nama seller kalau ada. Kalau listing-nya "tawar aja", harga pasar bakal diestimasi otomatis.
- Cuma punya 1 listing? Tanya *"worth it gak?"*. Skill bakal nyari patokan pasar di harga yang sama.

## ⭐ Suka? Bantu kasih star!

Kalau skill ini nyelametin kamu dari salah beli (atau sekadar dari 20 tab browser), **kasih ⭐ ke repo ini**. Star bikin skill ini lebih gampang ditemuin orang lain yang lagi galau milih PC/HP.

Punya ide kategori baru, nemu skor yang aneh, atau mau skill buat barang lain (monitor? kamera? motor?)
👉 [Buka issue](https://github.com/hilmifuadi/ai-skills/issues). Masukan dari hasil tes nyata paling berharga.

---

<sub>Skor adalah penilaian berbasis rubrik + data publik, bukan uji lab. Tetap cek barangnya langsung sebelum bayar ya. · Lisensi [MIT](./LICENSE)</sub>

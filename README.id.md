<p align="center">
  <img src="./assets/banner-id.png" alt="Mana yang beneran worth it?" width="100%">
</p>

<p align="center">
  <a href="./README.md">English</a> · <b>Bahasa Indonesia</b>
</p>

Pernah nggak kebetulan nemu PC atau HP second yang kelihatannya oke, terus kepikiran "ini worth to buy nggak ya?"

Apalagi PC rakitan, tiap komponen punya harga sendiri. Nyarinya satu-satu itu capek banget. Buka Tokopedia, Shopee, FB Marketplace, FJB, YouTube, ujung-ujungnya malah tambah bingung.

Belum lagi kalau tipenya sama tapi speknya beda. RTX 3080 + RAM 32GB atau RTX 4060 Ti + monitor 240Hz? Menang mana? Bonus monitornya itu dihitung berapa?

Terus ada juga jebakan spek: RTX 3060 8GB (bukan yang 12GB), laptop keren tapi TGP-nya rendah, HP inter yang IMEI-nya nggak terdaftar, GPU cakep tapi ternyata bekas mining. Pas COD juga bingung harus cek apa aja, nawarnya berapa.

Jadi gw bikin skill AI buat ngerjain semua itu. Skill ini bisa dipakai di AI mana aja (Gemini, Claude, ChatGPT, dan lain-lain). Kalian tinggal kirim screenshot listing-nya, nanti AI yang riset pakai data asli dari marketplace, forum, dan situs review.

## Dapetnya apa aja

- **Skor 0–100 per kategori**, pakai rubrik yang sama setiap kali, jadi nggak asal tebak. Ada bukti angka benchmark-nya juga.
- **Analisa kebutuhan.** Butuh buat apa? Local AI, game AAA kayak GTA VI, kamera buat konten, video editing, kerja dengan data gede? Tulis aja di prompt, misal "fokus di game", nanti bobot skornya ikut berat ke situ.
- **Value for money.** Harga ketengan komponen inti vs harga paketan seller, poin per juta rupiah, sampai strategi nawar di harga berapa. Kecuali seller udah tulis harga nett ya, jangan malah nawar.
- **Estimasi biaya listrik per bulan** buat PC, plus longevity: masih bisa di-upgrade atau udah mentok (misal power supply-nya kurang kuat).
- **Rekomendasi final** yang tegas. Biasanya walaupun udah tahu faktanya, kita masih bingung milih. Langsung lihat aja bagian ini.
- **Checklist COD.** Takut GPU-nya udah lelah bekas mining? Simpan checklist-nya, bawa tools-nya, biar pas ketemu seller udah siap.

Ada dua skill:

| Skill | Buat apa | Yang dinilai |
|---|---|---|
| [`compare-pc`](./compare-pc/SKILL.md) | PC rakitan dan laptop, baru atau bekas | Local LLM, game AAA, render 4K, multitasking, upgradability, biaya listrik |
| [`compare-hp`](./compare-hp/SKILL.md) | HP baru atau bekas, bisa cuma sebut merk/seri | Performa, kamera, layar, baterai, longevity, on-device AI, konektivitas, status IMEI |

## Contohnya kayak gini

Ini 4 listing PC bekas dari Threads, dibandingin pakai satu prompt.

**Kirim screenshot sama satu kalimat.** Udah, itu aja.

<p align="center"><img src="./assets/demo/1.png" alt="Prompt: screenshot 4 listing + 'pakai skill compare-pc, bandingkan'" width="600"></p>

**Skornya langsung kelihatan.**

<p align="center"><img src="./assets/demo/2.png" alt="Ringkasan skor overall" width="640"></p>

**Spek dijejerin, jebakannya ketahuan** (misalnya RTX 3060 8GB yang bus-nya cuma 128-bit).

<p align="center"><img src="./assets/demo/4.png" alt="Tabel perbandingan spesifikasi" width="720"></p>

**Value per rupiah, harga ketengan, sama strategi nawar.**

<p align="center"><img src="./assets/demo/6.png" alt="Tabel value for money" width="720"></p>
<p align="center"><img src="./assets/demo/8.png" alt="Harga ketengan vs paket dan strategi tawar" width="640"></p>

**Terus rekomendasi akhirnya.**

<p align="center"><img src="./assets/demo/10.png" alt="Kesimpulan dan rekomendasi akhir" width="720"></p>

<details>
<summary><b>Lihat hasil lengkapnya</b> (breakdown kategori, upgradability, analisa local LLM, biaya listrik, checklist COD)</summary>
<br>
<p align="center"><img src="./assets/demo/3.png" alt="Breakdown per kategori" width="640"></p>
<p align="center"><img src="./assets/demo/11.png" alt="Breakdown upgradability dan longevity" width="640"></p>
<p align="center"><img src="./assets/demo/5.png" alt="Analisa detail dan rekomendasi local LLM" width="640"></p>
<p align="center"><img src="./assets/demo/7.png" alt="Estimasi biaya listrik bulanan" width="720"></p>
<p align="center"><img src="./assets/demo/9.png" alt="Checklist cek fisik barang bekas" width="640"></p>
</details>

<sub>Nama akun penjual di screenshot udah disamarkan. Contoh ini pakai Gemini dengan effort high, AI gratisan yang semua orang punya. Gw tes juga di Claude, analisanya lebih dalam dan nemu beberapa hal yang kelewat sama Gemini, tapi rasio skor dan hasil akhirnya sama.</sub>

## Cara pakai

Paling gampang, paste ini ke AI kalian:

```text
Pakai skill compare-pc dari https://github.com/hilmifuadi/ai-skills, bandingkan [screenshot / link listing]. Kebutuhanku buat ...
```

Buat HP, ganti `compare-pc` jadi `compare-hp`. Bisa juga cuma sebut serinya, misal "bandingin iPhone 15 Pro sama Galaxy S24 bekas".

Lebih aman kirim screenshot daripada link, soalnya kadang AI nggak dibolehin buka sosmed kayak Threads atau Facebook.

**Claude Code.** Pasang sekali, kepakai terus:

```bash
git clone https://github.com/hilmifuadi/ai-skills.git
cp -r ai-skills/compare-pc ai-skills/compare-hp ~/.claude/skills/
```

Habis itu tinggal panggil `/compare-pc` atau `/compare-hp`.

**Claude.ai.** Download zip yang udah jadi di [`dist/`](./dist/) (`compare-pc.zip` atau `compare-hp.zip`), terus upload di **Settings → Skills**.

### Tips

- Pakai model AI yang bagus dan setting effort-nya high, biar risetnya dalam. Gw pernah sekali pakai, AI-nya riset sampai 175+ sumber. Untung yang riset AI, kalau gw sendiri sih ogah.
- Setelah enter, tinggal duduk manis. Nanti AI-nya yang kirim hasil riset.
- Cuma punya satu listing? Tanya aja "worth it nggak?". Skill-nya bakal nyari pembanding di harga yang sama.
- Listing-nya "tawar aja" tanpa harga? Nggak apa-apa, harga pasarnya bakal diestimasi.
- Buat seller juga berguna, biar tahu harga jualnya udah pas atau belum, sama apa kelebihan dan kekurangan barangnya.

## Bukan cuma Indonesia

Skill ini dibikin buat pasar Indonesia, tapi sekarang juga paham pasar bekas di India, Brazil, Pakistan, Nigeria, dan Filipina. Jawabannya ngikut bahasa kalian, dan pasarnya ketebak sendiri dari mata uang atau marketplace di listing.

| Pasar | Yang dicek |
|---|---|
| Indonesia | Cek IMEI Bea Cukai, resmi vs inter vs BM, tarif PLN per golongan |
| India | Cek IMEI CEIR / Sanchar Saathi, IMEI hasil oprekan, tarif listrik per negara bagian |
| Brazil | Homologasi Anatel, cek HP curian lewat Celular Seguro, voltase 127/220 V |
| Pakistan | Status PTA (cek lewat 8484), pajak PTA, HP patched, pemadaman bergilir |
| Nigeria | Cek IMEI NCC (*315#), "London-used" vs "Naija-used", tarif listrik Band A–E |
| Filipina | Openline vs locked, blokir IMEI HP curian dari NTC, tarif Meralco |

Contoh hasil di negara-negara itu ada di [README versi English](./README.md). Negara lain tetap bisa, pakai profil generik.

## Ada juga: presentasi dan dokumentasi satu file HTML

Empat skill tambahan, buat "worth it" versi lain: slide dan manual yang bisa dikirim sebagai satu file. Font, gambar, dan skripnya ada di dalam, jadi bisa dibuka offline di browser apa aja.

| Skill | Buat apa |
|---|---|
| [`create-html-presentation`](./create-html-presentation/SKILL.md) | Presentasi topik apa aja, dari catatan atau file kalian |
| [`create-documentation`](./create-documentation/SKILL.md) | Manual user dan manual maintainer buat app atau script di folder itu, ditulis dari kodenya |
| [`create-demo`](./create-demo/SKILL.md) | Presentasi demo singkat yang "menjual" fungsi fiturnya, plus mode demo live |
| [`create-demo-from-docs`](./create-demo-from-docs/SKILL.md) | Presentasi teknis lengkap dari dokumentasi (kalau belum ada dokumentasinya, dibikinin dulu) |

Tiap presentasi udah ada kamera bulat (C), pena plus undo (P), catatan pembicara dan timer (N), ikhtisar slide (O), dan mode demo (D) yang nampilin app kalian di dalam slide, kamera dan pena tetap jalan. Slide panjang tinggal di-scroll. Dokumentasinya punya sidebar, pencarian (Ctrl K), tema gelap, dan cetak. Habis jadi, skill yang buat proyek bakal nanya mau dipasang ke app-nya atau nggak: halaman plus menu buat web app, perintah `docs` atau pilihan menu buat CLI dan script, menu Help buat app desktop. Perubahannya dibikin di branch baru plus pull request.

Contoh hasilnya: [dokumentasi](./docs/html/documentation.html) dan [presentasi](./docs/html/presentation.html) skill ini dibikin pakai skill ini sendiri (download filenya, buka di browser).

**Claude Code:**

```bash
git clone https://github.com/hilmifuadi/ai-skills.git
cp -r ai-skills/create-html-presentation ai-skills/create-documentation ai-skills/create-demo ai-skills/create-demo-from-docs ~/.claude/skills/
```

Habis itu panggil `/create-documentation` di dalam proyek, atau `/create-html-presentation` di mana aja. Cuma butuh Python 3.8+.

**Claude.ai:** nyalain code execution di **Settings → Capabilities**, terus upload zip dari [`dist/`](./dist/) di **Settings → Skills**. Tiap zip udah bawa mesinnya sendiri, jadi boleh upload yang dibutuhin aja. Di chat nggak ada repo, jadi kirim bahannya (README, catatan, screenshot), nanti HTML-nya bisa didownload.

## Terakhir

Kalau udah pakai, tinggalin jejak ya. Kasih bintang di repo ini, atau [buka issue](https://github.com/hilmifuadi/ai-skills/issues) kalau ada kendala, saran, atau mau pamer hasil kalian pakai skill ini. Gw juga pengen lihat.

Penjual jujur, pembeli jujur, jual beli berkah.

<sub>Skor ini penilaian pakai rubrik dan data publik, bukan uji lab. Tetap cek barangnya langsung sebelum bayar. · Lisensi [MIT](./LICENSE)</sub>

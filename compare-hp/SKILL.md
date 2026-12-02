---
name: compare-hp
description: Membandingkan atau menilai HP/smartphone (bekas/baru, 1 unit atau lebih, termasuk input yang cuma menyebut merk/seri): performa & gaming, kamera, layar, baterai, longevity, on-device AI, konektivitas, value per rupiah, status IMEI & cek HP bekas. Pakai saat /compare-hp atau @compare-hp dipanggil atau saat diminta membandingkan/menilai HP.
---

# Compare HP

Skill untuk menilai satu atau membandingkan beberapa HP/smartphone (baru maupun bekas) untuk pasar Indonesia, dengan skor berbasis rubrik di 7 kategori, lalu ditutup dengan **Value for Money** dalam Rupiah dan **keamanan pembelian** (IMEI, garansi, kondisi bekas).

## Prinsip Deep Research & Data Terkini (MANDATORY)

* **Riset Terbuka & Real-time:** Spesifikasi varian, benchmark, review kamera/baterai/layar, kebijakan update OS, harga pasar, dan status ketersediaan resmi di Indonesia **wajib dicari via web search / deep research real-time**.
* **Tanpa Hardcoded Product Examples:** Dilarang mengandalkan nama produk/chipset/model AI spesifik secara statis. Patokan "terbaik di pasar" selalu dicari ulang saat analisa dijalankan.
* **Sumber Harga Pasar Indonesia:** Toko resmi brand, e-commerce (Tokopedia, Shopee, toko resmi/official store), Facebook Marketplace, grup/forum jual-beli HP. Bedakan harga **resmi**, **internasional (inter)**, dan **bekas**. Cantumkan sumber & rentang harga dalam Rupiah.
* **Review Independen > Klaim Brand:** Untuk kamera, baterai, layar, dan throttling, utamakan hasil uji review independen, bukan angka marketing.

---

## Resolusi Varian (Input Hanya Merk/Seri)

Pengguna sering hanya menyebut nama seri ("A vs B") atau bahkan hanya merk. Jangan berhenti untuk bertanya — selesaikan dengan aturan berikut dan tulis asumsinya di output:

1. **Petakan semua varian** seri tersebut: RAM/storage, perbedaan chipset per region, versi resmi Indonesia vs internasional, varian 4G/5G.
2. **Default = varian resmi Indonesia yang paling umum dijual.** Tulis sebagai `Varian Asumsi: 8/256 · Resmi ID` di legenda.
3. **Jika varian berbeda chipset/kamera secara signifikan** (bukan cuma beda storage): nilai varian yang beredar di Indonesia, dan beri catatan singkat perbedaannya dengan varian lain.
4. **Jika seri tidak dijual resmi di Indonesia:** pakai varian internasional yang paling umum, dan WAJIB masuk aturan Status IMEI.
5. **Jika hanya merk tanpa seri** ("HP Xiaomi yang bagus"): pakai rentang harga HP pembanding (atau budget yang disebut pengguna) ±10%, lalu pilih seri terbaik merk itu di rentang tersebut via riset real-time; jelaskan pilihannya dalam 1 kalimat.
6. **Jika tahun/generasi tidak disebut:** asumsikan generasi terbaru yang masih dijual; untuk bekas, generasi yang paling banyak beredar di harga yang disebut.
7. **Jika input level ekosistem/kelas** ("flagship Android", "HP gaming terbaik"): pilih HP **resmi Indonesia** dengan performa keseluruhan tertinggi di kelas itu berdasarkan riset real-time, bukan yang paling populer. Jika dua kandidat bersaing ketat (misal beda kekuatan: kamera vs performa), tampilkan keduanya (maksimal 3 opsi total) dan jelaskan alasan pemilihan dalam 1 kalimat.
8. **Skor hanya untuk varian yang diasumsikan.** Keunggulan varian lain (RAM lebih besar, storage, chipset beda) boleh disebut di catatan, tetapi **tidak boleh menaikkan skor** varian yang dinilai.

Bertanya ke pengguna hanya jika asumsi akan mengubah rekomendasi akhir secara drastis DAN tidak bisa dicakup dengan menampilkan dua varian.

---

## Standard Benchmark Scoring System (Skala 0 - 100)

### Referensi Patokan (Gold Standard = Skor 100)

Tentukan via riset real-time dan tulis di output:
* **HP Referensi:** flagship terkuat yang tersedia di pasar saat analisa dijalankan (per kategori boleh beda HP — misal raja kamera ≠ raja baterai).
* **Game Referensi:** game mobile terberat yang aktif dipakai sebagai benchmark saat ini.
* **Model Referensi On-device AI:** model open-weights **terbesar/terbaik** yang **muat di RAM HP dengan RAM terbesar di pasar** pada kuantisasi Q4, dengan konteks 4K token dan sisa RAM ≥4GB untuk sistem. Jangan memilih model kecil hanya karena datanya tersedia.

Semua patokan **wajib ditulis dengan nama konkret** (nama HP per kategori, judul game, nama + ukuran model + kuantisasi), bukan deskripsi seperti "flagship kamera terbaik".

### Rubrik Skor per Kategori (Wajib dipakai agar skor konsisten)

Interpolasi linear di antara anchor. Skor di luar anchor wajib dijelaskan alasannya.

**Bukti Skor (WAJIB, per kategori per opsi):** Setiap skor harus punya satu baris bukti di bagian analisis dengan format
`Metrik → Angka (sumber) → Anchor terdekat → Skor`, contoh: `Stabilitas stress test → 72% (sumber) → anchor 75 → 76`.
* Pakai metrik yang **disebut di anchor** (FPS & stabilitas, PWM Hz, durasi uji baterai, menit charging, sisa tahun update, tok/s, band 5G, dll.).
* Untuk satu kategori, pakai **sumber uji yang sama** untuk semua opsi agar adil.
* Jika data tidak ditemukan, tulis `tidak ditemukan`/`estimasi` dan pilih skor yang **lebih konservatif**.
* Fitur di luar kriteria rubrik (S Pen, DeX, ekosistem, dll.) dibahas di analisis/kesimpulan, tetapi **tidak menambah skor** kategori.

**1. Performa & Gaming**
| Skor | Kriteria |
|---|---|
| 100 | Game Referensi setting tertinggi ≥60 FPS stabil selama 30 menit; stabilitas stress test ≥80%; suhu bodi tetap nyaman |
| 75 | Setting tinggi ≥60 FPS dengan sedikit drop, ATAU stabilitas stress test 65–79% |
| 50 | Setting medium ≥60 FPS, atau tinggi ~30–45 FPS; throttling terasa |
| 25 | Hanya setting rendah yang playable (30–60 FPS) |
| 0 | Game Referensi tidak playable |
Faktor: chipset, sustained performance, sistem pendingin, RAM, kecepatan storage (UFS generasi), aplikasi berat harian.

**2. Kamera**
| Skor | Kriteria |
|---|---|
| 100 | Setara kelas kamera teratas saat ini: sensor utama besar, tele optik (periskop) berkualitas, low light & HDR sangat baik, video 4K60 konsisten di semua lensa dengan stabilisasi top |
| 75 | Kamera utama sangat bagus + ultrawide/tele optik layak; low light baik; video 4K60 di kamera utama |
| 50 | Kamera utama bagus di siang hari, low light rata-rata, tanpa tele optik, video 4K30 |
| 25 | Kamera dasar: noise tinggi di low light, video 1080p, stabilisasi lemah |
| 0 | Kualitas foto/video buruk di semua kondisi |

**3. Layar**
| Skor | Kriteria |
|---|---|
| 100 | OLED LTPO (refresh adaptif hingga ≥120Hz), kecerahan puncak kelas teratas, PWM frekuensi tinggi/DC dimming, resolusi tajam, kaca pelindung generasi terbaru |
| 75 | OLED 120Hz, terang di luar ruangan, PWM wajar |
| 50 | OLED 60–90Hz, atau LCD 120Hz berkualitas |
| 25 | LCD 60–90Hz resolusi HD+, redup di luar ruangan |
| 0 | Layar buruk (redup, warna pudar, resolusi rendah) |
Wajib melaporkan kecerahan puncak terukur (nits) dan frekuensi PWM/metode dimming (Hz) per opsi; jika PWM tidak ditemukan, tulis `tidak ditemukan`.

**4. Baterai & Charging**
`Skor = 75% × Skor Daya Tahan + 25% × Skor Charging`

*Daya Tahan* — pakai **satu uji baterai independen yang sama** untuk semua opsi dan HP Referensi baterai (sebutkan nama uji & sumbernya, misal uji web browsing atau active use dari satu reviewer):
`Skor Daya Tahan = min(100, Hasil Opsi ÷ Hasil HP Referensi × 100)`

*Charging* (pakai charger resmi yang didukung):
| Skor | Kriteria |
|---|---|
| 100 | 0–100% ≤30 menit + ada wireless charging |
| 75 | 0–100% ≤45 menit (wireless ada) |
| 50 | 0–100% ≤70 menit |
| 25 | 0–100% >70 menit |
| 0 | >120 menit |
Tanpa wireless charging: kurangi 10 poin dari Skor Charging.

Untuk HP bekas: kalikan Skor Daya Tahan dengan kesehatan baterai aktual (misal 85% → ×0,85; lihat Checklist).

**5. Longevity & Build**
| Skor | Kriteria |
|---|---|
| 100 | **Sisa** dukungan update OS & keamanan ≥6 tahun dari hari ini, IP68, frame logam + kaca pelindung terbaru, service center resmi & suku cadang mudah didapat di Indonesia |
| 75 | Sisa dukungan 4–5 tahun, IP67/68, build kokoh |
| 50 | Sisa dukungan 2–3 tahun, IP54+ |
| 25 | Sisa dukungan ≤1–2 tahun, tanpa IP rating, build plastik |
| 0 | Sudah tidak mendapat update sama sekali |
Hitung **sisa** dukungan dari tanggal hari ini (penting untuk HP bekas), bukan total janji saat rilis.
Jika vendor **tidak punya janji update resmi** yang spesifik: pakai minimum resmi yang terdokumentasi (lembar produk/regulasi); rekam jejak historis vendor boleh menambah **maksimal +5 poin** dengan bukti generasi-generasi sebelumnya. Tulis dasar yang dipakai.

**6. On-device AI**
`Skor = 70% × Skor LLM Lokal + 30% × Skor Fitur AI Vendor`

*LLM Lokal* (kecepatan generate/decode, konteks 4K; kecepatan HP dibatasi bandwidth memori, jadi anchor ini sengaja realistis):
| Skor | Kriteria |
|---|---|
| 100 | Model Referensi muat di RAM & berjalan ≥8 tok/s |
| 75 | Model Referensi 4–7 tok/s, ATAU model ±separuh ukuran Referensi ≥15 tok/s |
| 50 | Hanya model kelas 3–4B yang lancar (≥15 tok/s) |
| 25 | Hanya model ≤2B yang lancar, atau model 3–4B <8 tok/s |
| 0 | Tidak mampu menjalankan model lokal |

*Fitur AI Vendor:*
| Skor | Kriteria |
|---|---|
| 100 | Fitur AI bawaan lengkap, sebagian besar berjalan on-device (offline), mendukung Bahasa Indonesia, tersedia di region Indonesia |
| 75 | Lengkap tetapi banyak via cloud, Bahasa Indonesia didukung |
| 50 | Terbatas, atau sebagian besar tidak mendukung Bahasa Indonesia / tidak tersedia di Indonesia |
| 25 | Minim |
| 0 | Tidak ada |

Faktor: RAM total & sisa RAM **varian yang dinilai**, bandwidth memori, NPU, dukungan runtime/aplikasi LLM lokal. Laporkan model lokal yang direkomendasikan untuk HP tersebut (nama, ukuran, kuantisasi) + estimasi tok/s; jika angka tok/s berasal dari HP lain, sebutkan HP-nya.

**7. Konektivitas**
| Skor | Kriteria |
|---|---|
| 100 | 5G dengan band yang dipakai operator Indonesia lengkap, Wi-Fi generasi terbaru, NFC, eSIM + dual SIM, USB generasi cepat + video out |
| 75 | Satu fitur di atas tidak ada |
| 50 | 5G band terbatas atau beberapa fitur tidak ada (misal tanpa NFC/eSIM) |
| 25 | Hanya 4G, Wi-Fi lama, tanpa NFC |
| 0 | Konektivitas bermasalah di jaringan Indonesia |
Wajib cek band 5G/4G varian yang dinilai terhadap band operator Indonesia, dan konfigurasi SIM (fisik/eSIM) varian resmi Indonesia.

### Rumus Skor Overall (Wajib dihitung, bukan ditebak)

`Overall = Σ (Skor Kategori × Bobot)` → dibulatkan ke bilangan bulat terdekat. Tampilkan perhitungannya singkat di bagian analisis.

### Mode Bobot

Default memakai **Mode Seimbang**. Jika pengguna menyebut kebutuhan tertentu ("buat main game", "buat konten", "yang awet"), pakai mode yang sesuai atau bobot kustom dari pengguna (total wajib 100%). Sebutkan mode yang dipakai di output.

| Kategori | Seimbang (default) | Fokus Gaming | Fokus Kamera/Konten | Daily Driver Awet | Fokus AI |
|---|---|---|---|---|---|
| Performa & Gaming | 20% | 35% | 15% | 10% | 15% |
| Kamera | 20% | 10% | 40% | 15% | 10% |
| Layar | 15% | 20% | 15% | 15% | 10% |
| Baterai & Charging | 15% | 15% | 10% | 25% | 15% |
| Longevity & Build | 15% | 10% | 10% | 25% | 10% |
| On-device AI | 10% | 5% | 5% | 5% | 35% |
| Konektivitas | 5% | 5% | 5% | 5% | 5% |

---

## Status IMEI & Keamanan Pembelian (Khas Indonesia, WAJIB)

* Setiap opsi wajib diberi status: **Resmi ID** / **Inter – IMEI Terdaftar** / **Inter – IMEI Tidak Jelas/Tidak Terdaftar**.
* Opsi **IMEI tidak jelas/tidak terdaftar** wajib diberi ⚠️ peringatan merah (risiko tidak dapat sinyal operator Indonesia) dan **tidak boleh direkomendasikan sebagai pilihan utama** kecuali pengguna menyatakan menerima risikonya.
* Sarankan cara cek IMEI lewat situs resmi pemerintah yang berlaku saat ini (cari via riset real-time) sebelum transfer uang.
* Bedakan garansi: **resmi brand** vs **distributor/toko** vs **tanpa garansi**, dan sebutkan sisa garansi untuk bekas.

---

## Kasus Khusus Input

### Hanya 1 HP ("worth it gak HP ini?")
* Riset real-time **HP paling value di rentang harga yang sama (±10%)** (baru resmi dan/atau bekas), jadikan pembanding bayangan dengan penanda `Patokan Pasar Baru (Harga Jt)` dan/atau `Patokan Pasar Bekas (Harga Jt)`.
* Seluruh format output tetap dijalankan — tidak ada diagram kosong.
* Kesimpulan wajib memberi vonis tegas: **Di Atas Pasar / Setara Pasar / Di Bawah Pasar**, dengan selisih skor Overall dan poin per juta.

### Listing Tanpa Harga ("tawar aja", "PM", dll.)
* Pakai **estimasi harga pasar real-time** untuk varian & kondisi tersebut sebagai harga sementara, dengan penanda `(~6 Jt [Estimasi])`.
* Peringkat value ditandai **(sementara)**; strategi tawar berubah menjadi **harga buka** dan **batas atas maksimal**.

---

## Penanda Opsi (Label) — Dilarang Pakai "HP A/B/C"

**Prioritas sumber penanda:**
1. **Username / nama akun / nama toko penjual** (pakai `@` jika username).
2. **Ciri mencolok yang membedakan:** kondisi (bekas mulus, segel), status (resmi/inter), bonus, lokasi COD, warna, nama penjual.
3. **Fallback:** nama seri singkat — hanya jika poin 1 & 2 tidak ada (misal pengguna membandingkan dua seri baru tanpa listing).

**Aturan penanda:**
* Format: `Penanda · Varian (Harga Jt)`, contoh `@gadget_bdg · 12/256 (8,5 Jt)`. Maksimal ±38 karakter. Harga dibulatkan maksimal 1 desimal (`29,5 Jt`, bukan `29,499 Jt`).
* Unik antar opsi; konsisten & identik di SEMUA bagian output.
* Tampilkan **legenda** di awal output: Penanda → seri lengkap, varian (asumsi atau pasti), status IMEI, link listing.

---

## Aturan Format Diagram Visual Lengkap

Diagram **Text-Bar Progress Chart** WAJIB ditampilkan untuk **Overall Score DAN SELURUH 7 KATEGORI** tanpa terkecuali.

Aturan Presisi Bar:
1. **Seluruh diagram WAJIB dibungkus code block** (```text ... ```) agar monospace dan rata di HP maupun desktop.
2. **Penanda di baris terpisah** tepat di atas bar.
3. **Total karakter di dalam `[...]` WAJIB tepat 40** (kombinasi `█` dan `░`).
   * `█` = `Math.round((Skor / 100) * 40)`, `░` = `40 - █`
   * Jika memungkinkan, generate bar dengan kode agar jumlah blok pasti benar.
4. Tandai pemenang Overall dengan `(Winner)`; opsi dengan IMEI bermasalah diberi `⚠️ IMEI` di belakang skor Overall-nya.

### Format Standar Wajib Diagram Visual Lengkap

(Contoh memakai Mode Seimbang; skor Overall sudah sesuai rumus bobot.)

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
[BREAKDOWN PER KATEGORI VISUAL SUMMARY]
==================================================
1. Performa & Gaming (20%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [███████████████████████████████░░░░░░░░░] 78/100
   Flagship Inter COD Bekasi (9 Jt)
   [██████████████████████████████████░░░░░░] 85/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [████████████████████████░░░░░░░░░░░░░░░░] 60/100

2. Kamera (20%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [████████████████████████████░░░░░░░░░░░░] 70/100
   Flagship Inter COD Bekasi (9 Jt)
   [███████████████████████████████████░░░░░] 88/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [██████████████████████░░░░░░░░░░░░░░░░░░] 55/100

3. Layar (15%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [████████████████████████████████░░░░░░░░] 80/100
   Flagship Inter COD Bekasi (9 Jt)
   [██████████████████████████████████░░░░░░] 85/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [████████████████████████████░░░░░░░░░░░░] 70/100

4. Baterai & Charging (15%)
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

7. Konektivitas (5%)
   @gadget_bdg · 12/256 (8,5 Jt)
   [██████████████████████████████████░░░░░░] 85/100
   Flagship Inter COD Bekasi (9 Jt)
   [████████████████████████████████░░░░░░░░] 80/100
   Pak Budi · 8/256 Resmi (6 Jt)
   [██████████████████████████████░░░░░░░░░░] 75/100
```

Contoh perhitungan @gadget_bdg · 12/256: 78×0,20 + 70×0,20 + 80×0,15 + 82×0,15 + 75×0,15 + 60×0,10 + 85×0,05 = 75,4 → **75**.

Catatan contoh: `Flagship Inter COD Bekasi` punya skor tertinggi tetapi berstatus ⚠️ IMEI, sehingga **rekomendasi utama jatuh ke opsi aman dengan skor tertinggi berikutnya** (`@gadget_bdg · 12/256`), kecuali pengguna menyatakan menerima risikonya.

---

## Modul Value for Money

* **Poin per Juta:** `Value = Skor Overall ÷ Harga (juta Rupiah)`, 2 desimal, diberi peringkat.
* **Resmi vs Inter vs Bekas:** Tampilkan selisih harga ketiganya untuk seri yang sama jika tersedia, agar terlihat apakah selisihnya sepadan dengan garansi & keamanan IMEI.
* **Estimasi Nilai Jual Kembali:** Perkiraan harga jual kembali 1–2 tahun lagi berdasarkan tren harga bekas seri/merk tersebut (riset real-time).
* **Strategi Harga Tawar:** Harga buka & harga target untuk listing bekas, kecuali penjual mencantumkan HARGA NETT/NET.

Contoh: Pak Budi · 8/256 Resmi 65 ÷ 6 = **10,83** · @gadget_bdg · 12/256 75 ÷ 8,5 = **8,82** · Flagship Inter COD Bekasi 77 ÷ 9 = **8,56**

## Modul Checklist Cek Fisik HP Bekas

Wajib disertakan jika ada opsi bekas:
* **Akun & Keamanan:** pastikan akun iCloud/Google (FRP) sudah logout, HP bisa di-reset pabrik di depan pembeli, cek status IMEI sebelum bayar, IMEI di HP = IMEI di dus.
* **Baterai:** kesehatan baterai (% di pengaturan atau aplikasi diagnostik), siklus pengisian, bodi tidak menggembung.
* **Layar:** burn-in/ghosting OLED (tes layar abu-abu/putih penuh), dead pixel, touch merata, tanda layar pernah diganti (notifikasi part tidak asli, warna/kecerahan beda).
* **Kamera:** semua lensa berfungsi, OIS tidak bergetar/berbunyi, autofokus, tidak ada debu/jamur di lensa.
* **Biometrik & Sensor:** Face ID/fingerprint, proximity, speaker/mic, getar, NFC.
* **Riwayat Servis:** cek menu riwayat part (jika ada), sekrup/lem bodi, segel water resistance mungkin sudah tidak dijamin setelah dibuka.
* **Jaringan:** tes kartu SIM operator yang dipakai pengguna (sinyal, 4G/5G, telepon).
* **Kelengkapan:** dus, nota, sisa garansi, charger (jika dijanjikan).

---

## Format Output Perbandingan

1. **Legenda Penanda, Patokan & Mode:** Legenda tiap opsi (seri, varian asumsi/pasti, status IMEI, link), lalu HP/Game/Model Referensi dan Mode Bobot.
2. **Ringkasan Visual Summary Lengkap:** Diagram text-bar dalam code block untuk Overall DAN seluruh 7 kategori.
3. **Tabel Perbandingan Spesifikasi Utama:** Side-by-side dengan header kolom memakai Penanda (chipset, RAM/storage, layar, kamera, baterai/charging, sisa update OS, IP rating, konektivitas, status IMEI, garansi).
4. **Analisis Detail Per Kategori:** Berbasis rubrik & data review real-time, termasuk rekomendasi model AI lokal per HP dan perhitungan Overall.
5. **Value for Money & Strategi Harga Tawar:** Tabel poin per juta, resmi vs inter vs bekas, estimasi nilai jual kembali, rekomendasi harga tawar.
6. **Status IMEI & Garansi:** Ringkasan risiko per opsi.
7. **Checklist Cek Fisik HP Bekas:** Jika ada opsi bekas.
8. **Kesimpulan & Rekomendasi Akhir:** Keputusan tegas opsi mana yang paling *worth it* (dan untuk tipe pengguna seperti apa jika berbeda per mode).
9. **Sumber:** Link review, benchmark, dan listing harga yang dipakai, dikumpulkan di akhir (sitasi inline boleh ditambahkan, tetapi tidak menggantikan daftar ini).

## Self-Check Sebelum Mengirim Jawaban (WAJIB)

Periksa ulang dan perbaiki sebelum menjawab:
- [ ] Semua patokan (HP per kategori, Game, Model AI) ditulis dengan nama konkret.
- [ ] Ke-9 bagian Format Output ada dan berurutan (Checklist bekas boleh dilewati jika tidak ada opsi bekas).
- [ ] Setiap skor kategori punya baris Bukti Skor yang memakai metrik anchor; tidak ada poin dari fitur di luar rubrik atau dari varian lain.
- [ ] Setiap bar berisi tepat 40 karakter dan jumlah `█` = `round(Skor × 0,4)` (hitung ulang tiap bar; jika ada tool kode, generate bar dengan kode).
- [ ] Penanda identik di semua bagian, **termasuk harga di breakdown kategori**, dengan harga maksimal 1 desimal.
- [ ] Perhitungan Overall, Baterai (75/25), dan On-device AI (70/30) cocok dengan rumusnya.
- [ ] Setiap opsi punya status IMEI & jenis garansi.

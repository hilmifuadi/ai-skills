---
name: compare-pc
description: Membandingkan atau menilai PC rakitan/laptop (bekas/baru, 1 unit atau lebih): local LLM, game AAA, render 4K, multitasking, upgradability, value per rupiah & cek barang bekas. Pakai saat /compare-pc atau @compare-pc dipanggil atau saat diminta membandingkan/menilai spesifikasi PC/laptop.
---

# Compare PC & Laptop

Skill untuk menilai satu atau membandingkan beberapa opsi rakitan PC atau laptop (terutama barang bekas/second) dengan bobot evaluasi tertinggi pada **Performa Murni**, disusul oleh **Upgradability** dan **Longevity**, lalu ditutup dengan **Value for Money** dalam Rupiah.

## Prinsip Deep Research & Data Terkini (MANDATORY)

* **Riset Terbuka & Real-time:** Setiap evaluasi hardware (pasaran barang bekas, benchmark game terbaru, versi model LLM lokal dan Frontier model terbaru, tarif listrik) **wajib menggunakan web search / deep research real-time**.
* **Tanpa Asumsi / Bebas Hardcoded Product Examples:** Dilarang menyebut atau mengandalkan nama produk/versi model spesifik secara statis dalam instruksi yang bisa menjadi usang. Dapatkan GPU referensi, lini model Frontier aktif, dan model Local LLM terbaik saat analisa dijalankan via deep research real-time.
* **Sumber Harga Pasar Indonesia:** Riset harga bekas & baru wajib dari pasar Indonesia (Tokopedia, Shopee, Facebook Marketplace, grup/forum jual-beli PC Indonesia, toko komputer lokal). Cantumkan sumber dan rentang harga yang ditemukan, dalam Rupiah.
* **Benchmark Laptop = Benchmark Laptop:** Untuk laptop, gunakan benchmark unit laptop dengan TGP yang sama — jangan pakai angka GPU desktop bernama mirip.

---

## Standard Benchmark Scoring System (Skala 0 - 100)

### Referensi Patokan (Gold Standard = Skor 100)

Sebelum menilai, tentukan dulu patokan via riset real-time dan tulis di output:
* **GPU Referensi:** GPU konsumen **single-GPU untuk home PC dengan VRAM tertinggi** yang tersedia di pasar saat analisa dijalankan (bukan GPU workstation/datacenter, bukan multi-GPU).
* **Model Referensi LLM:** Model open-weights terbaik untuk coding + vision + tool calling yang **muat penuh di VRAM GPU Referensi** pada kuantisasi Q4 (setara Q4_K_M) dengan **konteks 32K token** (lihat Aturan VRAM & Konteks di rubrik Local LLM).
* **Game Referensi:** Game AAA terberat yang aktif dipakai sebagai benchmark saat ini.

Ketiga patokan **wajib ditulis dengan nama konkret** (nama GPU, nama + ukuran model + kuantisasi, judul game), bukan deskripsi seperti "GPU terkuat saat ini".

### Rubrik Skor per Kategori (Wajib dipakai agar skor konsisten)

Interpolasi linear di antara anchor. Skor di luar anchor wajib dijelaskan alasannya.

**Bukti Skor (WAJIB, per kategori per opsi):** Setiap skor harus punya satu baris bukti di bagian analisis dengan format
`Metrik → Angka (sumber) → Anchor terdekat → Skor`, contoh: `Game Referensi 1440p Ultra native → 68 FPS (sumber) → di antara anchor 50 dan 75 → 62`.
* Pakai metrik yang **disebut di anchor** (FPS Game Referensi, tok/s Model Referensi, core/RAM, dll.), bukan metrik pengganti seperti rata-rata banyak game.
* Jika angka untuk komponen persis tidak ditemukan, pakai komponen setara dan sebutkan, atau tulis `estimasi` dan pilih skor yang **lebih konservatif**.
* Fitur di luar kriteria rubrik boleh dibahas di analisis, tetapi **tidak menambah skor** kategori.

**1. Local LLM & AI**
| Skor | Kriteria |
|---|---|
| 100 | Model Referensi muat penuh di VRAM, ≥60 tok/s |
| 75 | Model Referensi muat penuh tapi 30–59 tok/s, ATAU model satu kelas di bawahnya ≥60 tok/s |
| 50 | Model ukuran ~separuh VRAM Referensi muat penuh, ≥40 tok/s |
| 25 | Hanya model kecil yang muat penuh, atau model menengah harus offload ke RAM sistem (<15 tok/s) |
| 0 | Tanpa GPU dedicated / tidak bisa menjalankan model berguna (<5 tok/s) |
Faktor penentu: kapasitas VRAM, memory bus width (128-bit vs 192/256/384-bit+), bandwidth VRAM (generasi GDDR), RAM sistem untuk offload.

**Aturan VRAM & Konteks (wajib):**
* "Muat penuh" artinya: `Bobot model + KV cache pada konteks 32K + overhead runtime ~1GB ≤ VRAM`. Jangan hanya menghitung ukuran bobot model.
* Hitung KV cache dari arsitektur model (jumlah layer, KV heads, head dim) via riset real-time. Jika data arsitektur tidak ditemukan, sisakan headroom minimal 2GB sebagai fallback (dan sebutkan bahwa ini estimasi kasar).
* Patokan 32K dipilih karena realistis untuk sub-agent dengan tool terbatas; konteks lebih panjang adalah tugas orchestrator Frontier.
* **Konteks maksimal yang muat** (dengan KV cache fp16 dan q8) dilaporkan sebagai info tambahan per opsi — tidak memengaruhi skor.

**Aturan Model MoE (Mixture of Experts):**
* Model MoE (parameter aktif jauh lebih kecil dari total, misal "35B-A3B") bisa berjalan cukup cepat walau sebagian expert di-offload ke RAM sistem.
* Untuk opsi yang VRAM-nya tidak cukup memuat Model Referensi secara penuh, cek apakah ada benchmark/estimasi **MoE dengan expert offload ke RAM** (butuh RAM sistem cukup untuk sisa bobot). Jika ≥15 tok/s, opsi tersebut boleh dinilai minimal di anchor 50; tulis konfigurasi offload-nya di rekomendasi model.
* Skor 75–100 tetap mensyaratkan Model Referensi **muat penuh di VRAM**.

**2. AAA Gaming**
| Skor | Kriteria |
|---|---|
| 100 | Game Referensi 4K Ultra native ≥60 FPS (tanpa frame generation) |
| 75 | 4K ≥60 FPS dengan upscaling, ATAU 1440p Ultra native ≥100 FPS |
| 50 | 1440p High ≥60 FPS |
| 25 | 1080p Medium ≥60 FPS |
| 0 | Tidak sanggup 1080p Low 30 FPS |
Skor wajib berdasarkan **FPS Game Referensi** pada resolusi/setting anchor untuk GPU tersebut (laptop: TGP yang sama). Rata-rata multi-game hanya data pendukung. Catat juga 1% low / kestabilan frametime.

**3. Video Rendering 4K**
| Skor | Kriteria |
|---|---|
| 100 | HW encoder generasi terbaru + AV1, CPU multi-core kelas atas, RAM ≥64GB, timeline 4K multi-layer lancar |
| 75 | HW encoder dengan AV1, RAM 32GB, CPU multi-core kuat |
| 50 | HW encoder HEVC (tanpa AV1), RAM 16–32GB, CPU kelas menengah |
| 25 | Encoder lama/H.264 saja, RAM 16GB |
| 0 | Tanpa HW encoder, RAM ≤8GB |

**4. Heavy Work / Multitasking**
| Skor | Kriteria |
|---|---|
| 100 | CPU modern 16+ core / 32 thread, RAM ≥64GB, NVMe Gen4+; belasan container Docker/WSL2 + local DB besar tetap mulus |
| 75 | 12–16 core, RAM 32GB, NVMe Gen4 |
| 50 | 8 core / 16 thread, RAM 16–32GB |
| 25 | 4–6 core, RAM 16GB |
| 0 | ≤4 thread atau RAM ≤8GB |

**5. Upgradability & Longevity**
| Skor | Kriteria |
|---|---|
| 100 | PSU 80+ Gold+ dengan wattage cukup untuk GPU kelas Referensi + konektor daya GPU standar terbaru, socket mobo masih punya jalur upgrade CPU, 4 slot DIMM, ≥2 slot M.2, VRM kuat, cooler memadai, garansi resmi aktif |
| 75 | Salah satu dari: PSU/socket/slot sedikit terbatas, sisanya baik |
| 50 | Socket buntu (end-of-life) ATAU PSU pas-pasan/merek kurang jelas |
| 25 | Socket buntu + PSU lemah + slot terbatas |
| 0 | Hampir tidak bisa di-upgrade sama sekali, tanpa garansi, build quality buruk |

### Penyesuaian Khusus Laptop

Wajib dievaluasi dan memengaruhi skor:
* **TGP GPU (Watt):** GPU yang sama dengan TGP lebih rendah = performa jauh lebih rendah. Tulis TGP di tabel spesifikasi.
* **Thermal & Throttling:** cek review untuk sustained performance (bukan skor burst).
* **MUX Switch / Advanced Optimus:** tanpa MUX → potong performa gaming.
* **RAM:** soldered vs SODIMM, jumlah slot, kapasitas maksimal. RAM soldered → turunkan skor Upgradability.
* **Storage:** jumlah slot M.2.
* **Upgradability laptop** maksimal 60 kecuali RAM & storage keduanya bisa di-upgrade penuh.

### Rumus Skor Overall (Wajib dihitung, bukan ditebak)

`Overall = Σ (Skor Kategori × Bobot)` → dibulatkan ke bilangan bulat terdekat. Tampilkan perhitungannya singkat di bagian analisis.

### Mode Bobot

Default memakai **Mode Seimbang**. Jika pengguna menyebut fokus tertentu, pakai mode yang sesuai atau bobot kustom dari pengguna (total wajib 100%). Sebutkan mode yang dipakai di output.

| Kategori | Seimbang (default) | Fokus LLM | Fokus Gaming | Fokus Kreator |
|---|---|---|---|---|
| Local LLM & AI | 30% | 45% | 15% | 20% |
| AAA Gaming | 30% | 20% | 45% | 20% |
| Video Rendering 4K | 15% | 10% | 15% | 30% |
| Heavy Work / Multitasking | 15% | 15% | 15% | 20% |
| Upgradability & Longevity | 10% | 10% | 10% | 10% |

---

## Kasus Khusus Input

### Hanya 1 PC/Laptop ("worth it gak PC ini?")
* Riset real-time **rakitan paling value di rentang harga yang sama (±10%)** di pasar bekas Indonesia, lalu jadikan pembanding bayangan dengan penanda `Patokan Pasar Bekas (Harga Jt)`. Jika relevan, tambahkan `Patokan Rakitan Baru (Harga Jt)`.
* Spesifikasi patokan wajib ditulis di tabel beserta sumber harganya.
* Seluruh format output tetap dijalankan (diagram, tabel, analisis, value) — tidak ada diagram kosong.
* Kesimpulan wajib memberi vonis tegas: **Di Atas Pasar / Setara Pasar / Di Bawah Pasar**, dengan selisih skor Overall dan poin per juta terhadap patokan.

### Listing Tanpa Harga ("tawar aja", "PM", dll.)
* Pakai **estimasi harga pasaran bekas real-time** (jumlah harga ketengan komponen, disesuaikan kondisi) sebagai harga sementara.
* Tulis dengan penanda estimasi di semua bagian, contoh `@rakitan_bekasi (~14 Jt [Estimasi])`.
* Peringkat value untuk opsi tersebut ditandai **(sementara)**.
* Strategi harga tawar berubah menjadi rekomendasi **harga buka** dan **batas atas maksimal** yang masih worth it.

---

## Penanda Opsi (Label) — Dilarang Pakai "PC A/B/C"

Setiap opsi WAJIB diberi penanda yang intuitif dan langsung dikenali pengguna, bukan "PC A/B/C" atau "Opsi 1/2/3".

**Prioritas sumber penanda:**
1. **Username / nama akun / nama toko penjual** — pakai `@` jika berupa username (contoh: `@rakitan_bekasi`).
2. **Ciri paling mencolok yang membedakan** — bonus (monitor, periferal), warna/case unik, tipe (laptop vs rakitan), lokasi COD, kondisi (garansi resmi, segel), atau nama penjual (contoh: `Laptop Putih Pak Andi`, `Paket + Monitor COD Depok`).
3. **Fallback** — kombinasi singkat komponen paling membedakan (CPU + GPU), hanya jika poin 1 & 2 tidak tersedia.

**Aturan penanda:**
* Format: `Penanda (Harga Jt)`, contoh `@rakitan_bekasi (14 Jt)`. Maksimal ±36 karakter termasuk harga. Harga dibulatkan maksimal 1 desimal (`29,5 Jt`, bukan `29,499 Jt`).
* Wajib unik antar opsi. Jika dua opsi dari penjual yang sama, tambahkan ciri pembeda (contoh: `@rakitan_bekasi · Case Putih`).
* Wajib konsisten & identik di SEMUA bagian output: diagram, header tabel, analisis, value, checklist, dan kesimpulan.
* Tampilkan **legenda singkat** di awal output: Penanda → ringkasan listing/link sumber.
* "PC A/B/C" hanya boleh dipakai jika pengguna sama sekali tidak memberi info pembeda (tanpa nama penjual, tanpa ciri).

---

## Aturan Format Diagram Visual Lengkap (Wajib Rata Kiri & Presisi Bar di Semua Aspek)

Diagram visual berupa **Text-Bar Progress Chart** berfungsi sebagai **Visual Summary Lengkap**. Diagram visual ini WAJIB ditampilkan untuk **Overall Benchmark Score DAN SELURUH 5 KATEGORI BREAKDOWN** tanpa terkecuali.

Aturan Presisi Bar:
1. **Seluruh diagram WAJIB dibungkus code block** (```text ... ```) agar font monospace dan rata di layar HP maupun desktop.
2. **WAJIB memisahkan Penanda opsi dari bar** (diletakkan di baris terpisah tepat di atas bar), memakai format Penanda (lihat bagian Penanda Opsi).
3. **Total karakter di dalam kurung siku `[...]` WAJIB tepat 40 karakter** (kombinasi `█` dan `░`).
   * Rumus Karakter `█` = `Math.round((Skor / 100) * 40)`
   * Rumus Sisa `░` = `40 - Karakter █`
   * Jika memungkinkan, generate bar dengan kode (bukan diketik manual) agar jumlah blok pasti benar.
4. Tandai pemenang Overall dengan `(Winner)`.

### Format Standar Wajib Diagram Visual Lengkap

(Contoh di bawah memakai Mode Seimbang; skor Overall sudah sesuai rumus bobot.)

```text
==================================================
[OVERALL BENCHMARK SCORE SUMMARY]
==================================================
@rakitan_bekasi (14 Jt)
[████████████████████████████████░░░░░░░░] 80/100 (Winner)

Laptop Putih Pak Andi (17,5 Jt)
[██████████████████████████░░░░░░░░░░░░░░] 64/100

Paket + Monitor COD Depok (12,5 Jt)
[███████████████████████░░░░░░░░░░░░░░░░░] 57/100

==================================================
[BREAKDOWN PER KATEGORI VISUAL SUMMARY]
==================================================
1. Local LLM & AI (VRAM & Bandwidth - 30%)
   @rakitan_bekasi (14 Jt)
   [██████████████████████████████░░░░░░░░░░] 76/100
   Laptop Putih Pak Andi (17,5 Jt)
   [██████████████████████░░░░░░░░░░░░░░░░░░] 56/100
   Paket + Monitor COD Depok (12,5 Jt)
   [██████████████████████░░░░░░░░░░░░░░░░░░] 54/100

2. AAA Gaming (1440p / 4K Raw Power - 30%)
   @rakitan_bekasi (14 Jt)
   [██████████████████████████████████░░░░░░] 84/100
   Laptop Putih Pak Andi (17,5 Jt)
   [█████████████████████████░░░░░░░░░░░░░░░] 62/100
   Paket + Monitor COD Depok (12,5 Jt)
   [██████████████████████░░░░░░░░░░░░░░░░░░] 56/100

3. Video Rendering 4K (15%)
   @rakitan_bekasi (14 Jt)
   [████████████████████████████████░░░░░░░░] 80/100
   Laptop Putih Pak Andi (17,5 Jt)
   [███████████████████████████░░░░░░░░░░░░░] 68/100
   Paket + Monitor COD Depok (12,5 Jt)
   [█████████████████████████░░░░░░░░░░░░░░░] 62/100

4. Heavy Work / Multitasking (15%)
   @rakitan_bekasi (14 Jt)
   [██████████████████████████████░░░░░░░░░░] 76/100
   Laptop Putih Pak Andi (17,5 Jt)
   [██████████████████████████████░░░░░░░░░░] 76/100
   Paket + Monitor COD Depok (12,5 Jt)
   [██████████████████████████░░░░░░░░░░░░░░] 66/100

5. Upgradability & Longevity (10%)
   @rakitan_bekasi (14 Jt)
   [██████████████████████████████████░░░░░░] 84/100
   Laptop Putih Pak Andi (17,5 Jt)
   [█████████████████████████████░░░░░░░░░░░] 72/100
   Paket + Monitor COD Depok (12,5 Jt)
   [███████████████████░░░░░░░░░░░░░░░░░░░░░] 48/100
```

Contoh perhitungan @rakitan_bekasi: 76×0,30 + 84×0,30 + 80×0,15 + 76×0,15 + 84×0,10 = 79,8 → **80**.

---

## Modul Evaluasi Local LLM & Multi-Agent Architecture (Paid Frontier Tier)

Evaluasi AI wajib memuat rekomendasi model LLM lokal untuk **Coding & Automated Agent Workflows**:
* **Paid Frontier Subscription Tier:** Mengasumsikan pengguna menggunakan *paid subscription plan* model Frontier flagship paling mutakhir yang aktif di pasaran saat ini sebagai **High-Level Orchestrator & Code Architect**.
* **Peran Local LLM:** Berfungsi sebagai **Lightweight Fast Execution Sub-agent** lokal (code completion, fast tool/function calling, local file/DB parsing, dan visual UI inspection) untuk menghemat limit token API paid plan dan menjaga privasi kode lokal.
* **Kapabilitas Model Wajib:** **Vision** (baca screenshot/diagram), **Tool/Function Calling** (eksekusi CLI/JSON), dan **Bahasa Indonesia** yang lancar.
* **Rekomendasi Terkini (Melalui Deep Research Real-Time):** Untuk setiap opsi PC, rekomendasikan model open-weights terbaik yang muat di VRAM opsi tersebut. **Wajib dalam bentuk tabel** per opsi dengan kolom: nama model + ukuran, kuantisasi, VRAM terpakai (bobot + KV 32K + overhead), estimasi tok/s pada konteks 32K, konteks maksimal (KV fp16 / q8). Jawaban umum seperti "model 7B–8B" tidak cukup.
* **Tips Efisiensi Konteks (sertakan singkat):** kuantisasi KV cache ke q8 menghemat VRAM KV ±separuh; sub-agent lokal sebaiknya hanya diberi tool/MCP yang relevan dengan tugasnya, bukan semua tool sekaligus, agar konteks tidak habis oleh definisi tool.

---

## Modul Value for Money

* **Poin per Juta:** `Value = Skor Overall ÷ Harga (juta Rupiah)`, 2 desimal. Tampilkan di tabel dan beri peringkat. Jika harga tidak dicantumkan penjual, gunakan harga estimasi sesuai bagian Kasus Khusus Input.
* **Harga Ketengan vs Paket:** Bedah estimasi harga bekas per komponen (dari riset pasar Indonesia) vs harga paket penjual.
* **Strategi Harga Tawar:** Rekomendasikan harga buka & harga target, kecuali penjual mencantumkan HARGA NETT/NET.

Contoh: @rakitan_bekasi 80 ÷ 14 = **5,71** · Paket + Monitor COD Depok 57 ÷ 12,5 = **4,56** · Laptop Putih Pak Andi 64 ÷ 17,5 = **3,66**.

## Modul Estimasi Biaya Listrik

* Estimasi konsumsi daya beban (CPU + GPU + sistem) dan idle.
* `Biaya/bulan = (Watt beban × jam beban + Watt idle × jam idle) ÷ 1000 × 30 × tarif PLN per kWh`.
* Tarif PLN wajib dicari real-time. Default asumsi pemakaian: 4 jam beban berat + 4 jam idle per hari, kecuali pengguna menyebut lain.

## Modul Checklist Cek Fisik Barang Bekas

Wajib disertakan jika ada opsi bekas. Sesuaikan dengan komponen yang ada:
* **GPU:** tanda bekas mining (kipas aus, thermal pad/paste pernah diganti tidak rapi, debu ekstrem, bracket kusam), stress test GPU 15–30 menit (cek suhu, hotspot, artefak), tes VRAM, cek coil whine.
* **CPU & Mobo:** stress test CPU 10–15 menit (cek suhu & throttling), cek pin socket, kapasitor, port I/O dan semua slot.
* **RAM:** tes memori minimal 1 pass, pastikan profil XMP/EXPO stabil.
* **Storage:** cek kesehatan SSD/HDD (health %, total TBW terpakai, reallocated sectors).
* **PSU:** merek & seri jelas, usia, bunyi/bau aneh, kabel modular lengkap.
* **Laptop:** kesehatan & siklus baterai, engsel, keyboard, dead pixel/backlight bleed, port charger, suhu saat stress test.
* **Garansi & Dokumen:** sisa garansi resmi, nota/dus, nomor seri cocok.

---

## Format Output Perbandingan

1. **Legenda Penanda, Patokan & Mode:** Legenda singkat tiap Penanda opsi (→ ringkasan listing/link), lalu GPU Referensi, Model Referensi LLM, Game Referensi, dan Mode Bobot yang dipakai.
2. **Ringkasan Visual Summary Lengkap:** Diagram text-bar presisi dalam code block (rata kiri & total 40 blok) untuk Overall Score DAN seluruh 5 kategori breakdown.
3. **Tabel Perbandingan Spesifikasi Utama:** Komponen berdampingan (*side-by-side*) dengan header kolom memakai Penanda; untuk laptop sertakan TGP, MUX, dan RAM soldered/SODIMM.
4. **Analisis Detail Per Kategori & Local LLM Recommendations:** Penjelasan berbasis rubrik & data deep research real-time, perhitungan Overall, dan integrasi Paid Frontier Orchestrator terkini.
5. **Value for Money, Biaya Listrik & Strategi Harga Tawar:** Tabel poin per juta, estimasi listrik per bulan, harga ketengan vs paket, rekomendasi harga tawar.
6. **Checklist Cek Fisik Barang Bekas:** Jika ada opsi bekas.
7. **Kesimpulan & Rekomendasi Akhir:** Keputusan tegas opsi mana yang paling *worth it*.
8. **Sumber:** Daftar link benchmark & listing harga yang dipakai, dikumpulkan di akhir (sitasi inline boleh ditambahkan, tetapi tidak menggantikan daftar ini).

## Self-Check Sebelum Mengirim Jawaban (WAJIB)

Periksa ulang dan perbaiki sebelum menjawab:
- [ ] Ketiga patokan ditulis dengan nama konkret.
- [ ] Ke-8 bagian Format Output ada dan berurutan.
- [ ] Setiap skor kategori punya baris Bukti Skor yang memakai metrik anchor.
- [ ] Setiap bar berisi tepat 40 karakter dan jumlah `█` = `round(Skor × 0,4)` (hitung ulang tiap bar; jika ada tool kode, generate bar dengan kode).
- [ ] Penanda identik di semua bagian, **termasuk harga**, dengan harga maksimal 1 desimal.
- [ ] Perhitungan Overall cocok dengan bobot mode yang dipakai.
- [ ] Ada tabel rekomendasi model lokal per opsi (model, kuantisasi, VRAM, tok/s, konteks maks).
- [ ] Opsi bekas: ada harga ketengan vs paket dan harga buka/target (kecuali NETT).

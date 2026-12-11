---
title: Presentasi dan dokumentasi, *satu file HTML*
subtitle: Empat skill untuk Claude yang mengubah topik, catatan, atau repo jadi slide dan manual yang bisa dibagikan sebagai satu file.
kicker: ai-skills · html-kit
author: hilmifuadi
date: Desember 2026
lang: id
accent: "#0E9C88"
theme: paper
demo: false
---

# Kenapa dibuat {color=#0E9C88}

Presentasi dan dokumentasi biasanya tercecer di banyak tempat. Skill ini menyatukannya jadi satu file yang bisa dibuka di mana saja.

## Masalahnya: file presentasi yang ribet dibagikan

> Slide di satu aplikasi, demo di aplikasi lain, kamera di aplikasi ketiga, dan dokumentasi entah di mana.

- Berbagi slide berarti berbagi akun atau ekspor PDF yang kehilangan animasi dan tautan.
- Demo aplikasi saat presentasi berarti pindah jendela, dan penonton kehilangan konteks.
- Dokumentasi app sering hanya README panjang yang tidak dibaca user.
- Waktu serah terima proyek, semuanya harus disusun ulang dari nol.

Notes: Buka dengan pengalaman yang semua orang pernah alami: membagikan slide lewat email lalu ditanya "kok fontnya beda?". Lalu sambungkan ke serah terima proyek.

## Jawabannya: satu file HTML

> Font, gambar, gaya, dan skrip ada di dalam file. Kirim lewat chat, buka di browser, selesai.

:::kpis
1 | file untuk dibagikan
0 | instalasi di sisi penonton
4 | skill, satu mesin
:::

Bisa dibuka tanpa internet, bisa dicetak jadi PDF, dan sumbernya Markdown yang gampang diedit.

Notes: Tekankan bahwa yang menerima file tidak perlu memasang apa pun. Cukup browser.

# Empat skill {color=#3B6FE0}

Masing-masing punya kegunaan yang berbeda, tapi semuanya memakai mesin yang sama.

## Empat skill, empat kebutuhan

:::cards 2
#### /create-html-presentation {icon=🎤 color=#0E9C88}
Presentasi umum dari topik, catatan, atau dokumen. Tidak perlu ada proyek.
#### /create-documentation {icon=📘 color=#3B6FE0}
Membaca repo, lalu menulis manual user dan manual maintainer dalam satu HTML.
#### /create-demo {icon=▶️ color=#E0663B}
Presentasi singkat tentang app di folder itu, fokus ke manfaat fitur, dengan mode demo (D).
#### /create-demo-from-docs {icon=🧭 color=#8B5CF6}
Presentasi teknis lengkap dari dokumentasi. Kalau dokumentasinya belum ada, dibuat dulu.
:::

Notes: Satu kalimat per skill. Detailnya ada di slide berikutnya.

@section Presentasi umum #0E9C88

## /create-html-presentation

> Untuk materi apa saja: pelatihan, laporan, usulan, atau kelas.

1. Sebutkan topik, tujuan, dan penonton. Lampirkan bahan kalau ada.
2. Claude menyusun alur cerita per bagian, satu poin per slide, lengkap dengan catatan pembicara.
3. Hasilnya `<judul>.html` dan sumber `<judul>.md` di folder yang sama.

:::tip Contoh perintah
"Buatkan presentasi 20 slide tentang dasar keamanan password untuk staf non-IT, bahasa Indonesia."
:::

Notes: Sebut bahwa angka dan kutipan tidak boleh dikarang. Kalau butuh data terkini, Claude mencari dulu dan mencantumkan sumbernya di slide.

@section Dokumentasi #3B6FE0

## /create-documentation

> Dipanggil di dalam repo. Claude membaca kodenya, bukan menebak.

:::cols 1fr 1fr
### Manual user
- Mulai pakai
- Satu halaman per tugas atau layar
- FAQ
+++
### Manual maintainer
- Arsitektur dan alur data
- Konfigurasi (rahasia disamarkan)
- Build, deploy, operasional
- Troubleshooting dan peta kode
:::

Notes: Hasilnya satu HTML di docs/html, dengan sidebar, pencarian Ctrl K, tema gelap, dan cetak semua halaman.

## Setelah selesai, ditawari integrasi

> Pertanyaan lanjutan: mau dipasang di aplikasinya?

| Jenis proyek | Yang ditambahkan |
|---|---|
| Web app | Halaman `/docs` dan item menu |
| CLI atau script | Perintah `docs` atau flag `--docs`, atau pilihan di menu, yang membuka HTML di browser |
| Aplikasi desktop | Menu Help, Documentation |

Semua perubahan dibuat di branch baru dengan pull request. Tidak ada yang di-merge tanpa persetujuan.

Notes: Ini ide dari diskusi awal: script atau CLI bisa punya pilihan yang langsung membuka dokumentasi di browser.

@section Demo #E0663B

## /create-demo

> Untuk memperkenalkan app ke atasan, user, atau klien. Tidak terlalu teknis.

- Dibuka dengan masalah yang diselesaikan app, dengan bahasa penonton.
- Setiap fitur ditampilkan lewat manfaatnya, lalu tombol **Lihat langsung** membuka layar yang sedang dibahas.
- 15 sampai 30 slide, ditutup dengan langkah untuk mulai memakai.

Notes: Bedakan dengan create-demo-from-docs: yang ini menjual fungsi, yang satunya mengajarkan semuanya.

## Mode demo: tekan D

> App yang sedang berjalan tampil di dalam slide. Kamera dan pena tetap bisa dipakai di atasnya.

:::flow
Slide: tekan D -> App tampil di dalam presentasi -> Coret dengan pena: P -> Kembali: D
:::

Kalau presentasi dibuka sebagai file atau dari alamat lain, tersedia tiga pilihan: kamera melayang di atas app, buka app di tab baru, atau coba tampilkan di dalam slide.

Notes: Paling praktis kalau presentasinya dipasang di app itu sendiri, karena alamatnya sama.

@section Teknis lengkap #8B5CF6

## /create-demo-from-docs

> Untuk pelatihan, onboarding, atau serah terima. Semua fitur dibahas.

1. Cek apakah dokumentasi sudah ada. Kalau belum, dibuat dulu dengan alur create-documentation.
2. Struktur dokumentasi jadi kerangka presentasi: grup jadi bagian, halaman jadi seksi.
3. Claude mencentang setiap halaman dan seksi dokumentasi supaya tidak ada fitur yang terlewat.
4. Presentasi dan dokumentasi saling menautkan.

Notes: Deck seperti ini wajar sampai 60 hingga 120 slide. Slide yang panjang boleh di-scroll.

# Fitur presentasi {color=#E0663B}

Semua presentasi yang dibuat keempat skill punya alat yang sama.

## Alat presenter

:::cards 3
#### Kamera bulat {icon=◉}
Tekan C. Geser, scroll untuk ubah ukuran, klik dua kali untuk pindah sisi.
#### Pena {icon=✎}
Tekan P. Empat warna, stabilo, undo dan hapus. Coretan tersimpan per slide.
#### Catatan dan timer {icon=⏱}
Tekan N. Catatan pembicara, slide berikutnya, dan stopwatch.
#### Ikhtisar {icon=▦}
Tekan O. Semua slide dikelompokkan per bagian.
#### Laser {icon=●}
Tekan L. Titik merah yang mengikuti mouse.
#### Cetak {icon=⎙}
Ctrl P. Semua slide jadi PDF, slide panjang ikut memanjang.
:::

Notes: Tekan tombol tanda tanya kapan saja untuk melihat semua shortcut.

## Slide panjang boleh di-scroll

> Konten yang tidak muat diperkecil sedikit. Kalau masih tidak muat, slide bisa di-scroll.

- Scroll dengan mouse, panah atas dan bawah, atau Spasi.
- Coretan pena di slide yang di-scroll ikut bergeser bersama kontennya.
- Builder memberi peringatan kalau sebuah slide terlalu padat, supaya bisa dipecah.

Notes: Ini permintaan dari awal: tidak apa-apa scroll, karena HTML memang bisa di-scroll.

## Kamera di alamat http

> Browser hanya mengizinkan kamera di HTTPS, localhost, atau file yang dibuka langsung.

Kalau presentasi dibuka dari alamat http biasa, tombol kamera menampilkan langkah mengaktifkannya di Chrome atau Edge, lengkap dengan tombol salin.

```bash
python3 htmlkit.py serve presentasi.html
```

Perintah di atas menyajikan file di `127.0.0.1`, jadi kamera langsung jalan.

Notes: Kalau ditanya kenapa kamera tidak muncul, ini jawabannya.

# Memakai skill {color=#8B5CF6}

## Claude Code dan claude.ai

:::cols 1fr 1fr
### Claude Code
1. Salin folder skill ke `~/.claude/skills/`.
2. Panggil `/create-documentation` di dalam repo.
3. Skill membaca kode dan menawarkan integrasi.
+++
### claude.ai
1. Unggah zip dari folder `dist/` di Settings, Skills.
2. Aktifkan code execution.
3. Kirim bahan (README, catatan, screenshot). Hasil HTML bisa diunduh.
:::

Notes: Mesinnya dibundel di setiap skill, jadi tiap zip bisa diunggah sendiri-sendiri.

## Aman untuk dibagikan

> Builder memeriksa sumber Markdown sebelum file jadi.

- Password, token, kunci API, dan URL berisi password memunculkan peringatan.
- Alamat IP internal juga diperingatkan, supaya tidak ikut tersebar.
- Kata-kata promosi kosong dan tanda pisah panjang ditandai, supaya tulisan tetap lugas.

Notes: Ini pelajaran dari proyek sebelumnya: dokumen serah terima tidak boleh membawa rahasia.

## Coba sekarang {kind=end kicker="Terima kasih"}

Panggil salah satu skill, lalu kirim hasilnya sebagai satu file.

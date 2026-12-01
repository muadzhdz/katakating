# HASIL DAN PEMBAHASAN

## Implementasi Antarmuka Pengguna Monokromatik

Antarmuka pengguna KataKating direalisasikan menggunakan sistem desain *Design System v2* yang mengedepankan keterbacaan tipografi (*readability*), kontras visual monokromatik, dan kebebasan dari ornamen visual yang tidak fungsional (*bloat-free interface*).

![Tampilan Halaman Utama Repositori Pengetahuan Terbuka KataKating](gambar/beranda-katakating.png)

Seperti tampak pada Gambar 4.1, halaman utama mengadopsi palet warna berbasis hitam, putih, dan abu-abu netral (`#fafafa` pada mode terang dan `#090a0d` pada mode gelap). Komponen kartu naskah menyajikan informasi esensial secara padat: inisial kategori, judul naskah praktikum, ringkasan materi dua baris, durasi estimasi bacaan, serta tag program studi.

Pada halaman pembacaan naskah (`/note/[id]`), naskah disajikan dalam tipografi sans-serif dengan spasi baris 1,65 yang nyaman bagi mata. Komponen blok kode (*code blocks*) dilengkapi tombol salin instan (*one-click copy*) dan penyorotan sintaks (*syntax highlighting*) yang diproses secara statis pada saat kompilasi (*build-time*), sehingga tidak membebani peramban mahasiswa dengan skrip JavaScript eksternal yang lambat.

## Analisis dan Realisasi Migrasi Infrastruktur

Salah satu tahapan paling esensial dalam pengembangan proyek KataKating adalah keputusan strategis untuk melakukan perombakan total arsitektur (*architectural pivot*) pada Sprint 2.

### Evaluasi Masalah pada Arsitektur Awal (Vercel dan Supabase)
Pada purwarupa awal, sistem memanfaatkan kombinasi hosting Vercel untuk antarmuka frontend dan Supabase (PostgreSQL yang di-hosting di Region AWS Singapura `ap-southeast-1`) untuk basis data serta otentikasi. Dalam uji coba operasional selama dua minggu, tim pengembang mengidentifikasi sejumlah kelemahan mendasar:

1. **Masalah Hibernasi Basis Data (*Database Sleeping*):**  
   Pada tier gratis Supabase, proyek basis data secara otomatis dialihkan ke status hibernasi (*paused*) apabila tidak menerima kueri aktif dalam rentang waktu beberapa hari. Ketika mahasiswa kembali mengakses situs setelah akhir pekan, peramban mengalami masa tunggu beku (*freezing latency*) selama 5 hingga 8 detik hanya untuk membangunkan instans basis data PostgreSQL.
2. **Latensi Perjalanan Jaringan (*Network Round-Trip Overhead*):**  
   Permintaan pengguna di Indonesia harus melompat dari peramban ke server fungsi Vercel di Amerika/Eropa, lalu melompat lagi ke basis data Supabase di Singapura, sebelum akhirnya mengembalikan respons ke Indonesia. Rantai panggilan jaringan ini menambah beban latensi sebesar 200–350 milidetik per interaksi.
3. **Fragmentasi Manajemen dan Kredensial:**  
   Pengembang harus mengelola dua dasbor vendor yang berbeda, mengonfigurasi dua set kunci rahasia (*API keys & secrets*), serta mengelola aturan Row-Level Security (RLS) PostgreSQL yang kompleks.

### Keberhasilan Migrasi ke Unified Cloudflare Edge
Guna meniadakan kelemahan-kelemahan tersebut, seluruh infrastruktur dipindahkan ke ekosistem terpadu Cloudflare Pages dan Cloudflare D1.

*Tabel 4.1. Perbandingan Karakteristik Arsitektur Legacy vs Arsitektur Modern KataKating.*

| Parameter Teknis | Arsitektur Lama (*Vercel + Supabase*) | Arsitektur Baru (*Cloudflare Pages + D1*) |
| :--- | :--- | :--- |
| **Model Hosting** | Serverless Node.js (Regional) | Static Site Generation di Global Edge CDN |
| **Runtime Komputasi** | Kontainer Serverless (Cold Start 500ms) | V8 Isolates (Cold Start < 5ms) |
| **Mesin Basis Data** | PostgreSQL Terpusat (Singapura) | Serverless SQLite Terdistribusi (Region APAC) |
| **Status Basis Data** | Otomatis hibernasi/tidur bila idle | **Selalu aktif (Zero Sleep / 24/7 Availability)** |
| **Latensi Kueri Rata-rata** | 180 – 320 milidetik | **8 – 15 milidetik (Eksekusi simpul Jakarta)** |
| **Batas Kuota Bandwidth** | 100 GB/bulan (Dikenakan penalti) | **Unlimited (Bebas batas transfer data)** |
| **Alat Deploy & Manajemen** | Dua dasbor terpisah (Vercel & Supabase CLI) | **Satu alat terpadu (`npx wrangler pages deploy`)** |

Hasil migrasi pada Tabel 4.1 membuktikan bahwa pemindahan basis data ke Cloudflare D1 sepenuhnya melenyapkan isu *cold-sleep*. Seluruh data naskah selalu dalam keadaan aktif melayani kueri tanpa jeda, dengan konsistensi latensi di bawah 15 milidetik di seluruh Indonesia.

## Implementasi Modul Universal Dropzone dan Parser Sisi Klien

Modul pengajuan naskah (`/upload`) dirancang untuk memberikan kemudahan maksimal bagi mahasiswa dalam berbagi catatan praktikum mereka.

![Antarmuka Formulir Pengajuan Dokumen Mahasiswa dan Pratinjau Naskah](gambar/upload-dokumen.png)

Sebagaimana diperlihatkan pada Gambar 4.2, sistem menyediakan area penyeretan berkas yang secara otomatis mendeteksi tipe berkas:

1. **Penguraian Berkas Microsoft Word (.docx):**  
   Saat mahasiswa menyeret dokumen laporan praktikum berformat `.docx`, pustaka `Mammoth.js` membaca representasi biner berkas secara asinkronus menggunakan `ArrayBuffer`. Teks judul otomatis diekstrak menjadi elemen `# Judul`, tabel Word dikonversi menjadi sintaks Markdown bersel pipa (`| Kolom |`), dan format cetak tebal maupun miring dipertahankan secara utuh.
2. **Penguraian Berkas Markdown (.md) Terstruktur:**  
   Jika berkas yang diunggah berupa Markdown yang memuat frontmatter YAML, algoritma *regex-parser* internal KataKating membaca atribut `title`, `author`, `nim`, `category`, dan `summary` untuk kemudian secara otomatis mengisi (*auto-fill*) kotak input formulir terkait. Mahasiswa tidak perlu menyalin metadata secara berulang.
3. **Penerbitan Tiket dan Penyimpanan Staged:**  
   Ketika tombol formulir diklik, data diposkan ke endpoint `/api/submissions` pada Cloudflare Pages Functions. Sistem mengembalikan nomor tiket unik, misalnya `KTK-M0X9ZP`, yang dapat disimpan oleh mahasiswa untuk melacak status peninjauan naskah mereka oleh asisten laboratorium.

## Implementasi Fitur Aksesibilitas: Neural Audio dan Knowledge Graph

Untuk memfasilitasi keragaman gaya belajar mahasiswa di lingkungan Program Studi Teknologi Rekayasa Multimedia, KataKating mengintegrasikan dua fitur multimedia interaktif:

### Pemutar Suara Neural Text-to-Speech (TTS)
Setiap naskah panduan utama disintesis menjadi berkas audio MP3 berdefinisi tinggi menggunakan model *Neural TTS* Bahasa Indonesia (`id-ID-ArdiNeural` dan `id-ID-GadisNeural`). Berkas audio dikompresi dengan bit rate optimal (48 kbps) sehingga ukuran berkas rata-rata hanya berkisar 1,2 MB untuk panduan berdurasi 5 menit. Antarmuka pemutar suara dirancang mengambang (*floating widget*) dengan bilah penelusuran waktu (*custom seekable scrubber*) dan tombol percepatan pemutaran (1.0x, 1.25x, 1.5x) yang memudahkan mahasiswa meninjau ulang materi saat berada di perjalanan.

![Antarmuka Naskah Panduan Praktikum dan Pemutar Audio Mengambang](gambar/baca-naskah.png)

### Visualisasi Peta Materi (Knowledge Graph)
Halaman `/graph` menyajikan visualisasi simpul (*graph network*) interaktif yang memetakan keterkaitan konsep antar-mata kuliah.

![Visualisasi Graf Interaktif Keterkaitan Materi Perkuliahan dan Prasyarat Praktikum](gambar/knowledge-graph.png)

Seperti ditunjukkan pada Gambar 4.4, setiap mata kuliah dan naskah praktikum direpresentasikan sebagai simpul (*node*) yang saling terhubung dengan garis relasi (*edges*). Mahasiswa semester awal dapat melihat secara visual materi fondasi apa saja yang wajib dikuasai sebelum mengambil modul tingkat lanjut (misalnya: pemahaman *Normalisasi Basis Data 1NF-3NF* sebagai prasyarat implementasi *REST API Backend*).

## Pengujian Sistem dan Evaluasi Kinerja

Pengujian kinerja dilakukan menggunakan alat audit terstandarisasi industri Google Lighthouse pada lingkungan jaringan simulasi perangkat bergerak (emulasi CPU *4x slowdown* dan jaringan *Fast 4G*).

*Tabel 4.2. Hasil Evaluasi Kinerja Google Lighthouse pada Halaman KataKating.*

| Kategori Audit | Skor yang Dicapai | Target Standar Industri | Status Evaluasi |
| :--- | :--- | :--- | :--- |
| **Performance** | **100 / 100** | $\ge 90$ | Sangat Memuaskan (*Optimal*) |
| **Accessibility** | **100 / 100** | $\ge 90$ | Sangat Memuaskan (*Optimal*) |
| **Best Practices** | **100 / 100** | $\ge 90$ | Sangat Memuaskan (*Optimal*) |
| **SEO** | **100 / 100** | $\ge 90$ | Sangat Memuaskan (*Optimal*) |
| **First Contentful Paint (FCP)** | **0,4 detik** | $< 1,8$ detik | Ekstrem Cepat |
| **Largest Contentful Paint (LCP)** | **0,7 detik** | $< 2,5$ detik | Ekstrem Cepat |
| **Cumulative Layout Shift (CLS)** | **0,000** | $< 0,1$ | Stabilitas Tata Letak Sempurna |

Data pengujian empiris pada Tabel 4.2 mengonfirmasi bahwa perpaduan Astro Static Site Generation dan jaringan global edge Cloudflare Pages berhasil menghadirkan waktu render konten pertama (*First Contentful Paint*) hanya dalam 0,4 detik dengan stabilitas tata letak sempurna tanpa pergeseran elemen (*CLS 0,000*). Hal ini membuktikan bahwa platform sangat tangguh dan hemat kuota saat diakses melalui ponsel pintar mahasiswa di area kampus.

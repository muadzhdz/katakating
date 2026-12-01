# METODOLOGI DAN PERANCANGAN SISTEM

## Model Pengembangan Agile Iterative dan Incremental

Pengembangan platform KataKating mengadopsi model proses perangkat lunak *Agile Iterative and Incremental* [@sommerville2016software; @pressman2019software]. Metodologi ini dipilih karena karakteristik proyek yang menuntut adaptasi berkelanjutan terhadap kebutuhan nyata mahasiswa di lingkungan kampus, serta fleksibilitas dalam melakukan migrasi arsitektur infrastruktur secara aman tanpa mengganggu modul yang telah beroperasi stabil.

Pendekatan Agile pada proyek KataKating diawali dengan pengumpulan data kualitatif melalui wawancara personal dan observasi partisipatif secara langsung terhadap mahasiswa Universitas Boash. Masukan mengenai kesulitan menemukan contoh laporan praktikum yang terstandar, fragmentasi materi kuliah di berbagai grup percakapan, dan minimnya panduan mandiri dihimpun sebagai bahan penyusunan *User Stories* di dalam *Product Backlog*.

![Siklus Pengembangan Sistem Berbasis Agile Scrum Iterative KataKating](gambar/diagram-agile.png)

Sebagaimana diilustrasikan pada Gambar 3.1, siklus pengembangan perangkat lunak dijalankan dalam perputaran iteratif berdurasi dua minggu per *Sprint*:

1. **Riset & Masukan Kualitatif:** Pengumpulan kebutuhan nyata pengguna secara langsung di lingkungan kampus guna memetakan kendala format laporan dan fragmentasi sumber belajar mahasiswa.
2. **Product Backlog & Sprint Planning:** Penyusunan prioritas kebutuhan ke dalam tiket pekerjaan teknis (*backlog slicing*) dan pembagian peran anggota tim pengembang.
3. **Sprint 1 — Fondasi Antarmuka dan Mesin Statis (Minggu 1–2):**  
   Fokus pada perancangan sistem desain monokromatik (*Design System v2*), penyiapan struktur direktori Astro SSG, perancangan mesin rendering naskah Markdown, serta penyusunan katalog statis naskah praktikum awal.
4. **Sprint 2 — Migrasi Arsitektur Edge dan Ingesti Dokumen (Minggu 3–4):**  
   Fokus pada pembongkaran ketergantungan arsitektur awal (Vercel dan Supabase), pengalihan ke Cloudflare Pages Functions dan basis data Cloudflare D1, pembuatan skema SQL basis data relasional, serta perancangan komponen *Universal Dropzone* dengan parser sisi klien Mammoth.js untuk ekstraksi berkas `.docx`, `.pdf`, `.txt`, dan `.md`.
5. **Sprint 3 — Fitur Multimedia Interaktif dan Aksesibilitas (Minggu 5–6):**  
   Fokus pada implementasi pemutar suara *Neural Audio (TTS)*, visualisasi interaktif keterkaitan topik (*Knowledge Graph*), generator metadata Open Graph otomatis, dan optimalisasi performa Google Lighthouse hingga mencapai skor sempurna 100/100.
6. **Sprint Review, Retrospective, & Shippable Increment:** Setiap akhir iterasi menghasilkan peningkatan produk yang langsung dideploy ke jaringan produksi Cloudflare Pages (`katakating.pages.dev`). Umpan balik dari uji coba langsung oleh mahasiswa dijadikan masukan untuk perbaikan pada iterasi berikutnya (*continuous feedback loop*).

## Analisis Kebutuhan Sistem

Analisis kebutuhan dilakukan untuk memetakan batasan operasional dan kapabilitas perangkat lunak yang harus dipenuhi oleh sistem KataKating.

### Kebutuhan Fungsional
1. **F-01 (Katalogisasi dan Pencarian):** Sistem harus mampu menyajikan daftar panduan praktikum yang terklasifikasi berdasarkan program studi, kategori keilmuan, dan semester perkuliahan, dilengkapi kolom pencarian teks instan.
2. **F-02 (Ekstraksi Dokumen Sisi Klien):** Sistem harus mampu menerima berkas masukan berformat Word (.docx), PDF digital, TXT, dan Markdown, lalu mengonversinya secara otomatis menjadi naskah berformat Markdown di dalam editor.
3. **F-03 (Penerbitan Tiket Pengajuan):** Sistem harus menerbitkan nomor tiket pengajuan unik berawalan `KTK-` ketika mahasiswa mengirimkan naskah baru, serta menyimpan data tersebut ke dalam antrean kurasi.
4. **F-04 (Panel Moderasi Kurasi):** Sistem harus menyediakan antarmuka bagi admin atau asisten lab untuk meninjau, menyetujui, menyunting, atau menolak naskah yang diajukan sebelum diterbitkan ke katalog publik.
5. **F-05 (Pemutar Audio Neural TTS):** Sistem harus menyediakan antarmuka pemutar suara mengambang (*floating audio player*) yang menyinkronkan pembacaan rangkuman audio dengan naskah terkait.
6. **F-06 (Visualisasi Knowledge Graph):** Sistem harus mampu memvisualisasikan peta relasi keterhubungan antara satu materi praktikum dengan mata kuliah prasyaratnya secara interaktif.

### Kebutuhan Non-Fungsional
1. **NF-01 (Performa dan Kecepatan):** Waktu muat halaman pertama (*First Contentful Paint*) harus berada di bawah 0,8 detik pada jaringan seluler 4G standar kampus.
2. **NF-02 (Ketersediaan Layanan Tanpa Hibernasi):** Basis data dan API publik harus beroperasi 24 jam sehari tanpa jeda waktu bangun (*zero cold-sleep latency*).
3. **NF-03 (Desain Bebas Bloatware):** Antarmuka pengguna mengadopsi palet monokromatik kontras tinggi yang ramah pembacaan di tempat terang maupun temaram (*dark mode / light mode*).
4. **NF-04 (Efisiensi Biaya Operasional):** Keseluruhan arsitektur sistem harus dapat berjalan di atas tier gratis Cloudflare tanpa melanggar kuota batasan layanan.

## Pemodelan Sistem Berorientasi Objek (Unified Modeling Language)

Untuk memodelkan rancangan arsitektur perangkat lunak yang memiliki kompleksitas tinggi pada sisi klien dan infrastruktur komputasi edge, digunakan notasi standar *Unified Modeling Language* (UML) yang mencakup aspek fungsional, perilaku dinamis, struktur data, dan konfigurasi penerapan fisik [@fowler2004uml; @pressman2019software].

### Use Case Diagram

Diagram *Use Case* mendefinisikan batas sistem serta interaksi fungsional antara pengguna dengan sistem repositori KataKating.

![UML Use Case Diagram Sistem Repositori KataKating](gambar/uml-usecase.png)

Berdasarkan Gambar 3.2, terdapat tiga aktor utama yang berinteraksi dengan sistem:

1. **Mahasiswa (Pengguna / Pembaca Umum):** Memiliki hak akses publik untuk menjelajah katalog catatan praktikum (UC-01), membaca naskah dan menyalin sintaks program (UC-02), mendengarkan rangkuman berbasis suara *Neural Audio TTS* melalui relasi `<<extend>>` (UC-03), mengeksplorasi keterkaitan kurikulum pada *Knowledge Graph* (UC-04), serta mengunduh format berkas template standar (UC-05).
2. **Mahasiswa Kontributor (Penulis Naskah):** Merupakan spesialisasi dari aktor Mahasiswa yang memiliki kapabilitas untuk mengajukan berkas catatan praktikum baru (UC-06). Fungsionalitas pengajuan naskah mewajibkan pemanggilan modul ekstraksi dokumen Mammoth.js (UC-07) dan penerbitan tiket pelacak unik berformat `KTK-XXXX` (UC-08) melalui relasi `<<include>>`.
3. **Kurator Laboratorium (Admin / Asisten Lab):** Bertanggung jawab memantau antrean naskah yang masuk pada status `pending_review` (UC-09), melakukan telaah mutu dan menyetujui atau menolak naskah (UC-10), yang secara otomatis memicu sinkronisasi data ke basis data relasional Cloudflare D1 (UC-11) melalui relasi `<<include>>`.

### Activity Diagram Alur Pengajuan dan Kurasi Naskah

Diagram Aktivitas (*Activity Diagram*) memodelkan aliran kerja kronologis pemrosesan berkas dari sisi klien hingga naskah terbit secara permanen di simpul edge.

![UML Activity Diagram Alur Ekstraksi, Pengajuan, dan Kurasi Naskah](gambar/uml-activity.png)

Alur kerja pada Gambar 3.3 dipartisi ke dalam empat jalur tanggung jawab (*swimlanes*):

1. **Partisi Mahasiswa Kontributor:** Memulai alur dengan menyeret berkas (.docx, .pdf, atau .md) ke komponen *Universal Dropzone*. Mahasiswa kemudian meninjau pratinjau naskah, melengkapi identitas NIM dan program studi, serta menekan tombol pengajuan.
2. **Partisi Frontend Engine (Klien):** Membaca *header* berkas secara biner menggunakan `FileReader.readAsArrayBuffer()`. Jika berkas berformat Word (.docx), pustaka `Mammoth.js` mengekstrak struktur tag paragraf dan tabel menjadi sintaks Markdown murni. Jika berkas berformat Markdown asli, parser frontmatter mengekstrak metadata secara otomatis. Hasil ekstraksi dirender secara instan pada tab *Live Preview*.
3. **Partisi Cloudflare Edge & D1:** Menerima permintaan `POST /api/submissions` melalui Pages Functions, memvalidasi skema data, menerbitkan kode tiket unik `KTK-[TIMESTAMP_BASE36]`, dan menyimpan naskah ke tabel `submissions` dengan status `pending_review`.
4. **Partisi Kurator Laboratorium:** Meninjau antrean naskah masuk. Apabila naskah dinilai tidak memenuhi kaidah penulisan, kurator memberikan catatan penolakan. Apabila naskah disetujui, status naskah diperbarui menjadi `published` di tabel `guides` basis data Cloudflare D1 sehingga langsung tersaji di katalog publik dan *Knowledge Graph*.

### Class Diagram

Diagram Kelas (*Class Diagram*) menggambarkan struktur logika sistem perangkat lunak, enkapsulasi atribut, operasi/metode, serta relasi asosiasi dan pewarisan antar-entitas data.

![UML Class Diagram Struktur Entitas dan Komponen Sistem](gambar/uml-class.png)

Sebagaimana ditunjukkan pada Gambar 3.4, struktur kelas sistem terbagi menjadi beberapa komponen utama:

1. **Entitas Pengguna (`UserAccount`, `StudentContributor`, `LabCurator`):** Menerapkan konsep pewarisan (*inheritance*). Kelas abstrak `UserAccount` mendefinisikan identitas dasar mahasiswa (NIM, nama lengkap, program studi). Kelas turunan `StudentContributor` memiliki metode pengajuan naskah (`submitDocument()`), sedangkan `LabCurator` mengontrol antrean verifikasi (`approve()` dan `reject()`).
2. **Entitas Alur Ingesti (`SubmissionTicket` dan `ClientDocumentParser`):** Kelas `SubmissionTicket` mencatat atribut kode tiket, berkas biner mentah, teks Markdown hasil parsing, serta riwayat stempel waktu. Kelas ini memiliki ketergantungan (*dependency*) terhadap `ClientDocumentParser` yang menangani ekstraksi biner Mammoth.js di sisi peramban.
3. **Entitas Katalog Publik (`GuideDocument`):** Merupakan representasi naskah yang telah lolos kurasi. Memiliki relasi asosiasi 1-ke-1 dengan tiket pengajuan yang telah disetujui, serta menyediakan metode perenderan antarmuka statis `renderHtmlAstro()`.
4. **Layanan Pendukung Aksesibilitas (`NeuralAudioEngine` dan `KnowledgeGraphCluster`):** `NeuralAudioEngine` bertanggung jawab mengendalikan sintesis suara narasi naskah, sementara `KnowledgeGraphCluster` menghitung gaya fisika pegas (*force-directed physics*) untuk menyusun kluster hubungan prasyarat antar-materi praktikum.
5. **Lapisan Akses Data Edge (`CloudflareD1DatabaseDriver`):** Menyediakan antarmuka kueri relasional berlatensi rendah menuju binding basis data serverless `env.DB`.

### Deployment dan Configuration Diagram

Diagram Penerapan (*Deployment Diagram*) memetakan topologi fisik, simpul komputasi cloud, dan konfigurasi lingkungan eksekusi perangkat lunak KataKating.

![UML Deployment dan Configuration Diagram Arsitektur Cloudflare Edge](gambar/uml-deployment.png)

Konfigurasi penerapan sistem pada Gambar 3.5 mencakup tiga simpul perangkat (*nodes*):

1. **Simpul Klien Mahasiswa (`<<device>> Client Workstation / Smartphone`):** Berjalan di atas peramban web modern (*Execution Environment*). Berisi artefak runtime hidrasi parsial Astro SSG, mesin pengurai dokumen Mammoth.js, antarmuka Web Speech Synthesis API untuk pemutar suara, dan mesin perender graf kanvas berbasis GPU lokal.
2. **Simpul Jaringan Cloudflare Global Anycast Edge (`<<cloud edge infrastructure>>`):** Terdiri dari dua sub-lingkungan terpadu:
   - *Cloudflare Pages Edge CDN Node:* Menampung artefak statis hasil kompilasi (HTML, CSS, JavaScript, dan templat unduhan) yang didistribusikan ke lebih dari 300 pusat data global, diakses melalui protokol HTTP/3 (QUIC) terenkripsi TLS 1.3 pada port 443.
   - *Cloudflare Pages Functions Node:* Lingkungan komputasi mikro V8 Isolates yang menjalankan API Ingesti (`/api/submissions`), generator tiket `KTK`, dan pengaman CORS dengan waktu bangun instan (*zero cold-start* di bawah 5 ms).
3. **Simpul Basis Data Terdistribusi Cloudflare D1 (`<<cloud database cluster>>`):** Berjalan di atas mesin SQLite serverless terdistribusi. Node ini terhubung langsung ke Pages Functions melalui *in-process binding* zero-latency (`env.DB`), menyimpan tabel `guides`, `submissions`, serta `profiles` dengan dukungan replikasi baca global berkecepatan tinggi.

## Perancangan Arsitektur Sistem Terpadu

Arsitektur KataKating dirancang dengan pendekatan *Unified Edge Stack*, di mana seluruh lapisan presentasi, komputasi serverless, dan penyimpanan basis data dikonsolidasikan di bawah jaringan edge terpadu Cloudflare.

![Arsitektur Terpadu Sistem KataKating Berbasis Cloudflare Edge dan Astro SSG](gambar/arsitektur-sistem.png)

Seperti diilustrasikan pada Gambar 3.6, arsitektur sistem terbagi menjadi tiga tingkatan utama:

1. **Presentation Layer (Astro SSG):** Seluruh berkas halaman web dikompilasi menjadi artefak HTML, CSS, dan aset statis murni yang didistribusikan ke simpul Content Delivery Network (CDN) Cloudflare Pages di lebih dari 300 kota di dunia.
2. **Computation Layer (Pages Functions V8 Isolates):** Permintaan dinamis mahasiswa (seperti pengajuan naskah baru dan kueri status tiket) ditangani oleh fungsi API mikro yang dieksekusi langsung di simpul edge terdekat pengguna tanpa melibatkan peladen fisik mandiri.
3. **Storage Layer (Cloudflare D1 SQLite):** Data relasional disimpan dalam basis data SQLite serverless terdistribusi yang direplikasi secara lokal untuk akses baca berkecepatan tinggi.

## Perancangan Basis Data Relasional Cloudflare D1

Struktur basis data `katakating-db` dirancang secara relasional menggunakan skema SQLite yang dinormalisasi guna menjamin integritas data dan kecepatan kueri.

*Tabel 3.1. Spesifikasi Entitas Tabel Basis Data `katakating-db`.*

| Nama Tabel | Fungsi Utama | Kunci Primer | Kolom Relasional Kunci |
| :--- | :--- | :--- | :--- |
| `guides` | Menyimpan naskah catatan praktikum yang telah lolos kurasi dan terbit ke publik. | `id` (TEXT) | `title`, `category`, `prodi_tags`, `views_count`, `content` |
| `submissions` | Menampung berkas pengajuan mahasiswa yang berstatus `pending_review`. | `id` (TEXT) | `title`, `author_name`, `author_npm`, `status`, `submitted_at` |
| `profiles` | Menyimpan data profil kontributor mahasiswa dan peran otorisasi (*role*). | `id` (TEXT) | `email`, `full_name`, `nim`, `prodi`, `role` |
| `guide_likes` | Mencatat riwayat apresiasi (*like*) mahasiswa terhadap naskah tertentu. | `id` (TEXT) | `user_id`, `guide_id`, `created_at` |
| `bookmarks` | Menyimpan daftar catatan praktikum yang disimpan oleh mahasiswa. | `id` (TEXT) | `user_id`, `guide_id`, `created_at` |

Indeks sekunder dibuat secara eksplisit pada kolom `guides(category)`, `submissions(status)`, dan `submissions(submitted_at DESC)` untuk memastikan waktu eksekusi kueri agregasi tetap berada di bawah 5 milidetik meskipun volume catatan terus bertambah.

## Perancangan Alur Pengajuan Naskah (Ingestion Workflow)

Alur pengajuan naskah dirancang dengan prinsip minim hambatan (*zero-friction*), sehingga mahasiswa yang telah memiliki laporan praktikum dalam format Word atau PDF tidak perlu mengetik ulang naskahnya dari awal.

![Diagram Alur Pengajuan Naskah Praktikum dan Penerbitan Tiket KTK](gambar/flowchart-ingestion.png)

Alur kerja pada Gambar 3.7 diuraikan dalam empat tahapan kronologis:

1. Mahasiswa menyeret (*drag-and-drop*) dokumen (.docx, .pdf, .txt, .md) ke dalam area *Universal Dropzone*.
2. Engine sisi klien membaca berkas menggunakan `FileReader.readAsArrayBuffer()`. Apabila berkas berformat Word, pustaka `Mammoth.js` mengekstrak struktur paragraf, tabel, dan kode program menjadi sintaks Markdown murni. Apabila berkas berupa Markdown dengan metadata frontmatter, kolom judul, kategori, dan identitas penulis langsung diisi secara otomatis (*auto-fill*).
3. Mahasiswa meninjau hasil ekstraksi pada tab pratinjau (*live preview*), melengkapi data NIM dan program studi, lalu menekan tombol "Ajukan Catatan".
4. Permintaan dikirim melalui metode `POST /api/submissions` menuju Cloudflare Pages Functions. Sistem menerbitkan kode tiket pelacak unik bertformat `KTK-[TIMESTAMP_BASE36]` dan mencatat naskah ke tabel `submissions` dengan status `pending_review`.

# PENDAHULUAN

## Latar Belakang Masalah

Kegiatan praktikum laboratorium dan pengerjaan tugas mandiri merupakan komponen inti dalam kurikulum pendidikan vokasi dan keteknikan di lingkungan Program Studi Teknologi Rekayasa Multimedia, Fakultas Sains, Teknologi dan Informasi, Universitas Boash. Melalui kegiatan praktikum, mahasiswa mengimplementasikan teori-teori komputasi, algoritma, rekayasa web, hingga produksi multimedia interaktif menjadi karya teknologi yang fungsional.

Namun, dalam pelaksanaan operasional perkuliahan sehari-hari, proses transfer pengetahuan (*knowledge transfer*) antar-angkatan mahasiswa menghadapi kendala struktural yang berulang setiap semester. Catatan praktikum, konfigurasi lingkungan pengembangan (*environment setup*), solusi atas galat (*error troubleshooting*), serta ringkasan materi kuliah yang telah disusun oleh mahasiswa tingkat atas (*kakak tingkat*) kerap kali tersebar secara sporadis. Dokumen-dokumen tersebut umumnya tersimpan di akun Google Drive pribadi, grup obrolan instan (WhatsApp dan Telegram) yang lekas tertimbun pesan baru, atau bahkan hilang sepenuhnya begitu mahasiswa menyelesaikan masa studinya.

Kondisi tersebut diperburuk oleh ketidakseragaman format naskah akademik yang beredar. Sebagian mahasiswa mendokumentasikan catatan dalam bentuk Microsoft Word (.docx), pindaian dokumen fisik (.pdf), foto catatan tangan di buku tulis, atau cuplikan kode mentah yang tidak disertai penjelasan konteks. Dokumen-dokumen ini sulit diindeks mesin pencari internal, memiliki ukuran berkas yang relatif besar, serta lambat diakses ketika dibuka melalui perangkat bergerak (*smartphone*) mahasiswa dengan keterbatasan sinyal internet kampus.

Selain kendala teknis format dokumen, terdapat faktor krusial berupa keterbatasan waktu tatap muka di laboratorium kampus yang rata-rata hanya berkisar antara dua hingga tiga jam per minggu. Alokasi waktu ini terbukti tidak mencukupi untuk membimbing mahasiswa membedah permasalahan teknis hingga tuntas. Mahasiswa dituntut untuk memiliki paradigma belajar mandiri (*self-educated*) di luar ruang kelas, di mana meja belajar dan kamar tidur mahasiswa difungsikan layaknya laboratorium riset mandiri (*the bedroom lab*). Untuk mendukung ekosistem belajar mandiri tersebut, dibutuhkan repositori pengetahuan yang terpusat, cepat dibuka, bebas iklan dan *bloatware*, serta dapat diakses secara cuma-cuma oleh seluruh sivitas akademika.

Proyek KataKating dirancang untuk mengatasi permasalahan tersebut melalui pembangunan repositori naskah akademik terbuka berbasis arsitektur *Edge Computing* terkini. Dengan memanfaatkan Cloudflare Pages, Cloudflare D1 sebagai basis data relasional serverless di jaringan *edge*, serta Astro sebagai mesin *Static Site Generation* (SSG), sistem ini mampu menyajikan dokumen akademik berkecepatan tinggi dengan latensi di bawah 15 milidetik dan efisiensi biaya infrastruktur 100%.

## Rumusan Masalah

Berdasarkan latar belakang masalah yang telah diuraikan, rumusan masalah dalam perancangan dan implementasi proyek KataKating adalah sebagai berikut:

1. Bagaimana merancang arsitektur repositori akademik terbuka yang memiliki performa muat tinggi (*ultra-fast*), bebas dari waktu tunda bangun (*zero cold-sleep*), dan efisien dari segi biaya operasional server?
2. Bagaimana membangun modul penerimaan berkas (*ingestion pipeline*) yang mampu mengekstrak dokumen praktikum berformat Microsoft Word (.docx), PDF digital, dan teks polos ke format Markdown secara otomatis di sisi peramban klien?
3. Bagaimana mengintegrasikan basis data relasional *serverless* berbasis edge (Cloudflare D1) dengan antarmuka web statis Astro guna mengelola antrean kurasi naskah (*staged submissions*) sebelum diterbitkan ke katalog publik?
4. Bagaimana mengimplementasikan fitur aksesibilitas multimedia berupa pemutar audio *Neural Text-to-Speech* (TTS) dan visualisasi keterhubungan materi (*Knowledge Graph*) untuk memperkaya pengalaman belajar mandiri mahasiswa?

## Batasan Masalah

Guna menjaga fokus perancangan dan kedalaman analisis, batasan masalah dalam laporan proyek ini ditentukan sebagai berikut:

1. Sistem diterapkan pada lingkup repositori catatan praktikum dan panduan akademik Program Studi Teknologi Rekayasa Multimedia, Fakultas Sains, Teknologi dan Informasi, Universitas Boash.
2. Format berkas masukan yang didukung oleh modul ekstraksi otomatis pada sistem dibatasi pada berkas dokumen berekstensi `.docx`, `.pdf` digital (berisi teks murni, bukan hasil pemindaian gambar), `.txt`, dan `.md`.
3. Komputasi kompilasi antarmuka web menggunakan Astro Static Site Generation (SSG) dengan integrasi Cloudflare Pages Functions berbasis runtime V8 Isolates.
4. Penyimpanan data naskah terbitan dan antrean pengajuan mahasiswa dikelola menggunakan basis data Cloudflare D1 (SQLite terdistribusi pada Region Asia Pasifik).
5. Pengujian kinerja sistem berfokus pada metrik *Core Web Vitals*, skor audit Google Lighthouse, latensi eksekusi *edge*, dan kompatibilitas peramban desktop serta perangkat bergerak.

## Tujuan Proyek

Tujuan yang ingin dicapai melalui pelaksanaan proyek rekayasa perangkat lunak ini adalah:

1. Membangun platform repositori akademik terbuka (KataKating) yang menyajikan arsip catatan praktikum dan panduan mandiri mahasiswa Universitas Boash secara terpusat dan terstandarisasi.
2. Mengembangkan alur kerja ekstraksi dokumen (*client-side ingestion*) yang mempermudah mahasiswa mengunggah laporan praktikum tanpa perlu melakukan penyalinan dan pemformatan ulang secara manual.
3. Mengeliminasi kelemahan infrastruktur sebelumnya (kombinasi Vercel dan Supabase) dengan melakukan migrasi terpadu ke ekosistem Cloudflare Pages dan Cloudflare D1 yang bebas dari masalah hibernasi basis data (*zero cold-sleep*).
4. Menyediakan fitur visualisasi *Knowledge Graph* dan pemutar audio *Neural TTS* guna mendukung gaya belajar multimodal bagi seluruh mahasiswa.

## Manfaat Proyek

Hasil perancangan platform KataKating ini diharapkan memberikan manfaat nyata bagi berbagai pihak:

1. **Bagi Mahasiswa Baru dan Mahasiswa Tingkat Pertama:**  
   Memperoleh referensi naskah praktikum yang terstruktur, kredibel, dan telah teruji untuk mempercepat pemahaman materi perkuliahan tanpa mengalami kebingungan teknis dasar.
2. **Bagi Mahasiswa Tingkat Atas (*Kontributor Naskah*):**  
   Menjadi wadah portofolio akademik dan penerapan teknik Feynman, di mana mahasiswa memperdalam penguasaan ilmu mereka dengan cara mendokumentasikan dan mengajarkannya kembali kepada orang lain.
3. **Bagi Asisten Laboratorium dan Dosen Pengampu:**  
   Mengurangi beban asistensi praktikum yang bersifat repetitif, sehingga interaksi asistensi di laboratorium kampus dapat lebih difokuskan pada diskusi logika pemecahan masalah tingkat tinggi.
4. **Bagi Institusi Universitas Boash:**  
   Menghasilkan aset digital dan bank pengetahuan akademik terbuka (*Open Educational Resources*) yang memperkuat reputasi akademik dan literasi teknologi digital institusi.

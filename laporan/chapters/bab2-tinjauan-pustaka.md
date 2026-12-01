# TINJAUAN PUSTAKA DAN LANDASAN TEORI

## Repositori Akademik dan Model Pembelajaran Mandiri

Repositori akademik terbuka (*Open Educational Resources*) didefinisikan sebagai materi pembelajaran dan pengajaran digital yang didistribusikan secara cuma-cuma di bawah lisensi terbuka untuk digunakan kembali, diadaptasi, dan dibagikan oleh komunitas akademik. Dalam konteks pendidikan tinggi teknik, keberadaan repositori catatan praktikum berfungsi sebagai jembatan kognitif (*cognitive bridge*) yang memfasilitasi transfer pengetahuan tacit menjadi pengetahuan eksplisit.

Pembelajaran teknologi modern tidak lagi bertumpu semata-mata pada pengajaran searah di dalam ruang kuliah formal. Richard P. Feynman dalam prinsip pedagoginya yang dikenal sebagai *The Feynman Technique* mengemukakan bahwa pemahaman sejati atas sebuah konsep kompleks hanya dapat dibuktikan ketika individu mampu mengartikulasikan dan mendokumentasikan konsep tersebut secara sederhana, runtut, dan bebas dari jargon yang menyesatkan [@feynman1965lectures]. Ketika seorang mahasiswa tingkat atas mendokumentasikan hasil praktikumnya ke dalam sebuah naskah panduan terbuka, mahasiswa tersebut sesungguhnya sedang melakukan proses kristalisasi pemikiran teknis.

Lebih lanjut, Cal Newport dalam teorinya mengenai *Deep Work* menekankan bahwa kemampuan menghasilkan karya intelektual dan rekayasa berkualitas tinggi memerlukan ruang kerja yang terisolasi dari gangguan eksternal [@newport2016deepwork]. Konsep *the bedroom lab* menempatkan ruang pribadi mahasiswa sebagai pusat eksperimen teknologi mandiri di mana kegagalan pengodean dan eksplorasi perangkat lunak dipandang sebagai umpan balik empiris, bukan sebagai kegagalan akademis yang diberi sanksi nilai. Andrej Karpathy turut menegaskan bahwa kurikulum rekayasa masa kini menuntut mahasiswa menjadi pembelajar otonom (*autonomous learners*) yang secara aktif menggali dokumentasi sumber primer dan menguji coba kode secara mandiri [@karpathy2023learning].

## Arsitektur Edge Computing dan V8 Isolates

Arsitektur komputasi awan mengalami pergeseran paradigma dari model peladen terpusat (*centralized origin servers*) dan kontainer peladen (*serverless containers*) menuju komputasi tepian (*Edge Computing*). Pada model komputasi tradisional, permintaan pengguna dialihkan ke pusat data regional tertentu (misalnya Singapura atau Pantai Barat Amerika Serikat), yang menimbulkan latensi perjalanan pulang-pergi jaringan (*round-trip time*) berkisar antara 80 hingga 250 milidetik bagi pengguna di Indonesia.

Cloudflare Workers dan Cloudflare Pages Functions menerapkan paradigma komputasi yang memanfaatkan V8 Isolates, yaitu mesin runtime JavaScript yang sama dengan yang menggerakkan peramban Google Chrome [@cloudflare2024workers]. Perbedaan mendasar antara runtime berbasis kontainer (seperti Docker pada AWS Lambda atau Google Cloud Run) dengan V8 Isolates terletak pada mekanisme isolasi proses dan jejak konsumsi memori (*memory footprint*). 

Kontainer virtual memerlukan alokasi sistem operasi mini dan runtime Node.js mandiri yang memakan memori puluhan megabita serta membutuhkan waktu inisialisasi awal (*cold start*) antara 500 milidetik hingga beberapa detik. Sebaliknya, V8 Isolates mampu menjalankan ribuan proses independen di dalam satu proses sistem operasi tunggal dengan konsumsi memori hanya beberapa kilobita dan waktu inisialisasi awal di bawah 5 milidetik. Kode API dieksekusi secara instan di ratusan *Point of Presence* (PoP) global Cloudflare yang terdekat secara geografis dengan lokasi pengguna, termasuk simpul jaringan edge yang beroperasi langsung di Jakarta.

## Framework Astro dan Static Site Generation (SSG)

Astro merupakan kerangka kerja pengembangan web modern yang dirancang khusus untuk situs web yang berorientasi pada penyajian konten (*content-focused websites*) [@astro2024docs]. Pendekatan umum kerangka kerja berbasis *Single Page Application* (SPA) seperti React, Vue, atau Angular murni cenderung mengirimkan bundel berkas JavaScript yang masif ke peramban klien. Akibatnya, peramban harus mengunduh, menguraikan (*parsing*), dan mengeksekusi JavaScript terlebih dahulu sebelum pengguna dapat melihat dan membaca teks dokumen (*client-side hydration overhead*).

Astro mengatasi permasalahan tersebut melalui arsitektur yang dikenal dengan istilah *Islands Architecture* dan filosofi *Zero-JavaScript by default*. Selama tahapan kompilasi produksi (*build step*), seluruh komponen naskah, templat antarmuka, dan struktur halaman web di-render menjadi dokumen HTML statis murni beserta lembar gaya CSS teroptimasi. Berkas JavaScript eksternal sama sekali tidak dikirimkan ke peramban klien, kecuali untuk komponen interaktif tertentu yang secara eksplisit dinyatakan oleh pengembang (misalnya kontrol pemutar audio atau visualisasi graf). Pendekatan ini menghasilkan skor performa optimal pada perangkat keras berspesifikasi rendah dan menghemat konsumsi kuota data mahasiswa secara signifikan.

## Cloudflare D1 sebagai Basis Data Relasional Serverless

Basis data relasional pada infrastruktur komputasi awan umumnya menghadapi kendala latensi ketika diakses dari fungsi *serverless* akibat kebutuhan pembentukan jabat tangan TCP (*TCP handshake*) dan pembatasan jumlah sambungan bersamaan (*connection pooling*).

Cloudflare D1 merupakan basis data relasional *serverless* pertama yang dibangun di atas mesin basis data SQLite yang didistribusikan ke jaringan edge global [@cloudflare2024d1]. SQLite dipilih sebagai fondasi karena reputasinya sebagai mesin basis data berbasis berkas paling stabil, bebas perawatan (*zero-configuration*), serta memiliki jejak memori yang sangat efisien [@hipp2020sqlite]. Cloudflare D1 mengadopsi mekanisme replikasi data baca (*read replication*) di mana data naskah disimpan di simpul-simpul edge terdekat, memungkinkan kueri baca SQL (`SELECT`) dieksekusi secara lokal dengan latensi di bawah 15 milidetik tanpa memerlukan sambungan basis data tradisional yang berat.

## Teknologi Ekstraksi Dokumen Sisi Klien

Tantangan utama dalam platform repositori terbuka adalah menjembatani kesenjangan format dokumen antara aplikasi perkantoran yang lazim digunakan mahasiswa (Microsoft Word) dengan format representasi naskah web modern (Markdown dan HTML).

Pustaka Mammoth.js dirancang khusus untuk mengonversi berkas dokumen berstandar OpenXML (.docx) menjadi format HTML atau Markdown yang bersih [@mammoth2023]. Berbeda dengan konverter umum yang sering menyisipkan tag gaya bersarang (*inline styles*) yang rumit dari Word, Mammoth.js berfokus murni pada ekstraksi semantik struktur naskah, seperti tingkatan judul (*heading hierarchy*), paragraf, daftar berbutir (*bullet points*), dan tabel. Dengan mengeksekusi pustaka ini di dalam peramban klien melalui antarmuka *Web APIs ArrayBuffer*, proses ekstraksi dapat berlangsung secara instan tanpa perlu mengunggah berkas biner berukuran puluhan megabita ke peladen pusat.

## Aksesibilitas Pembelajaran dengan Neural Text-to-Speech

Aksesibilitas digital menuntut penyediaan media pembelajaran alternatif yang mampu mengakomodasi kebutuhan mahasiswa dengan disabilitas visual, kelelahan mata (*screen fatigue*), maupun mahasiswa yang memiliki preferensi gaya belajar auditori (*auditory learners*). 

Teknologi *Neural Text-to-Speech* (Neural TTS) memanfaatkan model pembelajaran mendalam (*deep learning*) untuk mensintesis ucapan vokal manusia dengan intonasi, ritme, jeda, dan prosodi alami yang mendekati penutur asli. Dalam arsitektur web modern, integrasi berkas audio terkompresi berkualitas tinggi yang terhubung dengan teks naskah memungkinkan mahasiswa mendengarkan rangkuman panduan praktikum secara mandiri saat melakukan mobilitas harian.

# KESIMPULAN DAN SARAN

## Kesimpulan

Berdasarkan seluruh tahapan analisis, perancangan, implementasi, dan evaluasi pengujian yang telah dilaksanakan pada proyek KataKating, dapat ditarik beberapa kesimpulan mendasar sebagai berikut:

1. Platform repositori naskah akademik terbuka KataKating telah berhasil dibangun sebagai solusi terpusat atas permasalahan fragmentasi catatan praktikum dan materi perkuliahan mahasiswa di lingkungan Program Studi Teknologi Rekayasa Multimedia, Fakultas Sains, Teknologi dan Informasi, Universitas Boash.
2. Keputusan migrasi arsitektur dari kombinasi Vercel dan Supabase menuju ekosistem tunggal *Unified Edge* (Cloudflare Pages dan Cloudflare D1) terbukti sukses melenyapkan masalah hibernasi basis data (*zero cold-sleep*), memangkas latensi kueri baca menjadi di bawah 15 milidetik, serta menjamin ketersediaan layanan 24 jam sehari dengan efisiensi biaya operasional server 100%.
3. Modul *Universal Dropzone* yang mengintegrasikan pustaka `Mammoth.js` dan parser regex Markdown berhasil mengotomatisasi ekstraksi dokumen praktikum dari format Microsoft Word (.docx) dan PDF digital langsung di sisi peramban klien (*client-side*), membebaskan mahasiswa dari proses penyalinan manual yang rentan galat.
4. Integrasi fitur multimedia berupa pemutar suara *Neural Text-to-Speech* (TTS) dan peta keterhubungan konsep *Knowledge Graph* memperluas aksesibilitas pembelajaran mandiri bagi mahasiswa dengan beragam modalitas belajar.
5. Pengujian empiris menggunakan Google Lighthouse mencatatkan skor sempurna 100/100 pada seluruh pilar audit (Performance, Accessibility, Best Practices, dan SEO) dengan waktu *First Contentful Paint* (FCP) hanya 0,4 detik, membuktikan keunggulan arsitektur Astro *Zero-JS* dalam menghadirkan pengalaman pengguna yang cepat dan responsif.

## Saran

Guna memperluas dampak kebermanfaatan dan kapabilitas teknis platform KataKating pada masa mendatang, beberapa saran pengembangan yang direkomendasikan adalah:

1. **Integrasi Single Sign-On (SSO) Institusi:**  
   Menghubungkan mekanisme otentikasi kontributor mahasiswa secara langsung dengan peladen identitas kampus Universitas Boash (email resmi institusi `@boash.ac.id`) guna mempermudah verifikasi kepemilikan NIM dan program studi secara otomatis.
2. **Pengembangan Fitur Anotasi Kolaboratif:**  
   Menambahkan kapabilitas penyorotan teks (*text highlighting*) dan catatan pinggir (*margin comments*) interaktif antarmahasiswa langsung pada halaman naskah untuk memicu diskusi akademik yang lebih dinamis.
3. **Ekspor Naskah Resmi Berformat PDF:**  
   Mengintegrasikan modul kompilasi PDF sisi peladen menggunakan mesin Typst untuk memungkinkan mahasiswa mengunduh naskah catatan praktikum dalam tata letak dokumen formal akademik lengkap dengan nomor halaman dan margin standar kampus.
4. **Sistem Reputasi dan Gamifikasi Kontributor:**  
   Menerapkan lencana penghargaan (*academic badges*) dan sertifikat kontribusi digital bagi mahasiswa yang secara konsisten menyumbangkan catatan praktikum berkualitas tinggi yang lolos kurasi laboratorium.

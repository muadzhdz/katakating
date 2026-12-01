#!/usr/bin/env python3
import os
import subprocess

OUT_DIR = "/home/muadzhdz/Projects/katakating/laporan/gambar"
os.makedirs(OUT_DIR, exist_ok=True)

# 1. DIAGRAM AGILE
svg_agile = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 950" width="1600" height="950">
  <defs>
    <style>
      .title { font-family: 'Inter', -apple-system, sans-serif; font-size: 26px; font-weight: 800; fill: #0f172a; letter-spacing: -0.5px; }
      .subtitle { font-family: 'Inter', -apple-system, sans-serif; font-size: 14px; fill: #64748b; }
      .box-title { font-family: 'Inter', -apple-system, sans-serif; font-size: 15px; font-weight: 700; fill: #0f172a; }
      .box-desc { font-family: 'Inter', -apple-system, sans-serif; font-size: 12px; fill: #475569; line-height: 1.45; }
      .tag { font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 600; text-anchor: middle; }
      .mono { font-family: 'JetBrains Mono', monospace; font-size: 12px; fill: #334155; }
      .arrow-text { font-family: 'Inter', -apple-system, sans-serif; font-size: 11.5px; font-weight: 600; fill: #475569; }
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#475569" />
    </marker>
    <marker id="arrow-orange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#ea580c" />
    </marker>
    <marker id="arrow-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#059669" />
    </marker>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#0284c7" />
    </marker>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0f172a" flood-opacity="0.05" />
    </filter>
  </defs>

  <!-- Background -->
  <rect width="100%" height="100%" fill="#ffffff" />
  <rect x="25" y="25" width="1550" height="900" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5" />

  <!-- Header -->
  <g transform="translate(60, 75)">
    <rect x="0" y="0" width="8" height="38" rx="4" fill="#ea580c" />
    <text x="24" y="22" class="title">SIKLUS PENGEMBANGAN AGILE SCRUM ITERATIVE &amp; INCREMENTAL</text>
    <text x="24" y="38" class="subtitle">Platform Repositori Akademik &amp; Panduan Belajar Mandiri Mahasiswa (KataKating) - Universitas Boash</text>
  </g>

  <!-- Left: Qualitative Research & Backlog -->
  <!-- Step 1: Input Kualitatif -->
  <g transform="translate(60, 150)" filter="url(#shadow)">
    <rect width="280" height="180" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <rect x="0" y="0" width="280" height="34" rx="10" fill="#f1f5f9" />
    <rect x="0" y="24" width="280" height="10" fill="#f1f5f9" />
    <circle cx="20" cy="17" r="4" fill="#0284c7" />
    <text x="32" y="22" class="box-title">1. Riset &amp; Masukan Kualitatif</text>
    
    <text x="18" y="60" class="box-desc">• Wawancara mendalam mahasiswa Boash</text>
    <text x="18" y="80" class="box-desc">• Observasi kendala format laporan</text>
    <text x="18" y="100" class="box-desc">• Identifikasi fragmentasi materi kuliah</text>
    <text x="18" y="120" class="box-desc">• Kebutuhan panduan praktikum mandiri</text>
    
    <rect x="18" y="142" width="130" height="22" rx="4" fill="#e0f2fe" stroke="#bae6fd" />
    <text x="83" y="157" class="tag" fill="#0369a1">USER EMPATHY</text>
  </g>

  <!-- Arrow to Step 2 -->
  <path d="M 200 330 L 200 380" fill="none" stroke="#64748b" stroke-width="2" marker-end="url(#arrow)" />

  <!-- Step 2: Product Backlog -->
  <g transform="translate(60, 390)" filter="url(#shadow)">
    <rect width="280" height="210" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <rect x="0" y="0" width="280" height="34" rx="10" fill="#f1f5f9" />
    <rect x="0" y="24" width="280" height="10" fill="#f1f5f9" />
    <circle cx="20" cy="17" r="4" fill="#ea580c" />
    <text x="32" y="22" class="box-title">2. Product Backlog Prioritas</text>
    
    <text x="18" y="60" class="box-desc">[PB-01] Antarmuka monokromatik bebas bloat</text>
    <text x="18" y="80" class="box-desc">[PB-02] Ekstraktor Word/PDF/MD Mammoth.js</text>
    <text x="18" y="100" class="box-desc">[PB-03] Basis data edge serverless Cloudflare D1</text>
    <text x="18" y="120" class="box-desc">[PB-04] Penerbitan tiket pengajuan KTK</text>
    <text x="18" y="140" class="box-desc">[PB-05] Pemutar suara Neural Audio TTS</text>
    <text x="18" y="160" class="box-desc">[PB-06] Visualisasi relasi Knowledge Graph</text>

    <rect x="18" y="174" width="140" height="22" rx="4" fill="#ffedd5" stroke="#fed7aa" />
    <text x="88" y="189" class="tag" fill="#c2410c">USER STORIES POOL</text>
  </g>

  <!-- Arrow to Sprint Planning -->
  <path d="M 340 495 L 430 495" fill="none" stroke="#ea580c" stroke-width="2.5" marker-end="url(#arrow-orange)" />
  <text x="385" y="485" class="arrow-text" text-anchor="middle">Slicing</text>

  <!-- Big Agile Loop Container -->
  <g transform="translate(440, 150)" filter="url(#shadow)">
    <rect width="720" height="690" rx="16" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="720" height="44" rx="16" fill="#0f172a" />
    <rect x="0" y="30" width="720" height="14" fill="#0f172a" />
    <text x="24" y="28" font-family="'Inter', sans-serif" font-size="16" font-weight="700" fill="#ffffff">SIKLUS SPRINT ITERATIF &amp; INCREMENTAL (2 MINGGU / SPRINT)</text>
    <rect x="580" y="10" width="120" height="24" rx="12" fill="#334155" />
    <text x="640" y="26" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="600" fill="#38bdf8" text-anchor="middle">LIVE CYCLE</text>

    <!-- Sprint Planning Box -->
    <g transform="translate(40, 65)">
      <rect width="640" height="75" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5" />
      <text x="18" y="26" class="box-title">Sprint Planning &amp; Task Breakdown</text>
      <text x="18" y="46" class="box-desc">Penentuan sasaran sprint, pembagian tugas anggota tim (Mu'adz: Arsitektur/Code, Ardi &amp; Bariq: Docs &amp; Asset),</text>
      <text x="18" y="62" class="box-desc">dan estimasi beban implementasi per user story.</text>
    </g>

    <!-- 3 Sprint Cards in Row -->
    <!-- Sprint 1 -->
    <g transform="translate(40, 160)">
      <rect width="200" height="175" rx="8" fill="#fafafa" stroke="#e4e4e7" stroke-width="1.5" />
      <rect x="0" y="0" width="200" height="28" rx="8" fill="#f4f4f5" />
      <rect x="0" y="20" width="200" height="8" fill="#f4f4f5" />
      <text x="12" y="19" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700" fill="#18181b">SPRINT 1 (W1-W2)</text>
      <text x="12" y="48" font-size="12" font-weight="700" fill="#09090b">Fondasi Antarmuka &amp; SSG</text>
      <text x="12" y="70" class="box-desc">• Inisiasi Astro SSG v5</text>
      <text x="12" y="88" class="box-desc">• Design System Monokrom</text>
      <text x="12" y="106" class="box-desc">• Markdown Parser Statis</text>
      <text x="12" y="124" class="box-desc">• Katalog Naskah Awal</text>
      <rect x="12" y="142" width="85" height="20" rx="4" fill="#dcfce7" stroke="#bbf7d0" />
      <text x="54" y="156" class="tag" fill="#15803d">SELESAI</text>
    </g>

    <!-- Sprint 2 -->
    <g transform="translate(260, 160)">
      <rect width="200" height="175" rx="8" fill="#fffaf5" stroke="#fed7aa" stroke-width="1.5" />
      <rect x="0" y="0" width="200" height="28" rx="8" fill="#ffedd5" />
      <rect x="0" y="20" width="200" height="8" fill="#ffedd5" />
      <text x="12" y="19" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700" fill="#9a3412">SPRINT 2 (W3-W4)</text>
      <text x="12" y="48" font-size="12" font-weight="700" fill="#7c2d12">Migrasi Edge &amp; Ingesti</text>
      <text x="12" y="70" class="box-desc">• Bongkar Vercel/Supabase</text>
      <text x="12" y="88" class="box-desc">• Cloudflare D1 &amp; Functions</text>
      <text x="12" y="106" class="box-desc">• Dropzone &amp; Mammoth.js</text>
      <text x="12" y="124" class="box-desc">• Generator Tiket KTK</text>
      <rect x="12" y="142" width="85" height="20" rx="4" fill="#dcfce7" stroke="#bbf7d0" />
      <text x="54" y="156" class="tag" fill="#15803d">SELESAI</text>
    </g>

    <!-- Sprint 3 -->
    <g transform="translate(480, 160)">
      <rect width="200" height="175" rx="8" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.5" />
      <rect x="0" y="0" width="200" height="28" rx="8" fill="#e0f2fe" />
      <rect x="0" y="20" width="200" height="8" fill="#e0f2fe" />
      <text x="12" y="19" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="700" fill="#0369a1">SPRINT 3 (W5-W6)</text>
      <text x="12" y="48" font-size="12" font-weight="700" fill="#0c4a6e">Interaktif &amp; Aksesibilitas</text>
      <text x="12" y="70" class="box-desc">• Pemutar Neural Audio TTS</text>
      <text x="12" y="88" class="box-desc">• Knowledge Graph Visual</text>
      <text x="12" y="106" class="box-desc">• Audit Google Lighthouse</text>
      <text x="12" y="124" class="box-desc">• Skripsi/Laporan Formal</text>
      <rect x="12" y="142" width="100" height="20" rx="4" fill="#fef9c3" stroke="#fef08a" />
      <text x="62" y="156" class="tag" fill="#854d0e">SELESAI (100%)</text>
    </g>

    <!-- Execution Circle Center -->
    <g transform="translate(40, 360)">
      <rect width="640" height="135" rx="10" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5" />
      <text x="24" y="30" class="box-title">Sprint Execution &amp; Continuous Integration</text>
      
      <g transform="translate(24, 50)">
        <rect width="180" height="65" rx="6" fill="#ffffff" stroke="#e2e8f0" />
        <text x="12" y="24" font-size="12" font-weight="700" fill="#0f172a">1. Desain &amp; Kode</text>
        <text x="12" y="44" class="box-desc">TypeScript, Astro, CSS</text>
      </g>
      <path d="M 210 82 L 236 82" fill="none" stroke="#64748b" stroke-width="2" marker-end="url(#arrow)" />

      <g transform="translate(242, 50)">
        <rect width="180" height="65" rx="6" fill="#ffffff" stroke="#e2e8f0" />
        <text x="12" y="24" font-size="12" font-weight="700" fill="#0f172a">2. Testing &amp; Sync</text>
        <text x="12" y="44" class="box-desc">Wrangler Edge Local Sim</text>
      </g>
      <path d="M 428 82 L 454 82" fill="none" stroke="#64748b" stroke-width="2" marker-end="url(#arrow)" />

      <g transform="translate(460, 50)">
        <rect width="156" height="65" rx="6" fill="#ffffff" stroke="#e2e8f0" />
        <text x="12" y="24" font-size="12" font-weight="700" fill="#0f172a">3. Daily Sync</text>
        <text x="12" y="44" class="box-desc">Informal Review Tim</text>
      </g>
    </g>

    <!-- Review & Retrospective Boxes -->
    <g transform="translate(40, 520)">
      <rect width="305" height="140" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
      <text x="18" y="26" class="box-title">Sprint Review &amp; Demo</text>
      <text x="18" y="50" class="box-desc">• Demo live staging kepada dosen pembimbing</text>
      <text x="18" y="70" class="box-desc">• Uji coba langsung pengajuan oleh mahasiswa</text>
      <text x="18" y="90" class="box-desc">• Verifikasi kepatuhan format &amp; aksesibilitas</text>
      <rect x="18" y="108" width="115" height="20" rx="4" fill="#e0e7ff" stroke="#c7d2fe" />
      <text x="75" y="122" class="tag" fill="#3730a3">DEMO &amp; VALIDATION</text>
    </g>

    <g transform="translate(375, 520)">
      <rect width="305" height="140" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
      <text x="18" y="26" class="box-title">Sprint Retrospective</text>
      <text x="18" y="50" class="box-desc">• Evaluasi hambatan teknis (e.g. cold-sleep)</text>
      <text x="18" y="70" class="box-desc">• Peningkatan alur parser dokumen klien</text>
      <text x="18" y="90" class="box-desc">• Tindak lanjut backlog untuk sprint berikut</text>
      <rect x="18" y="108" width="125" height="20" rx="4" fill="#fae8ff" stroke="#f5d0fe" />
      <text x="80" y="122" class="tag" fill="#86198f">PROCESS REFINEMENT</text>
    </g>
  </g>

  <!-- Right: Shippable Increment & Cloudflare Live -->
  <!-- Arrow out from Agile container -->
  <path d="M 1160 495 L 1230 495" fill="none" stroke="#059669" stroke-width="2.5" marker-end="url(#arrow-green)" />
  <text x="1195" y="485" class="arrow-text" text-anchor="middle">Deploy</text>

  <g transform="translate(1240, 310)" filter="url(#shadow)">
    <rect width="300" height="370" rx="12" fill="#ffffff" stroke="#86efac" stroke-width="2" />
    <rect x="0" y="0" width="300" height="40" rx="12" fill="#059669" />
    <rect x="0" y="26" width="300" height="14" fill="#059669" />
    <text x="20" y="26" font-family="'Inter', sans-serif" font-size="15" font-weight="700" fill="#ffffff">POTENTIALLY SHIPPABLE INCREMENT</text>
    
    <g transform="translate(20, 60)">
      <text x="0" y="20" class="box-title" fill="#065f46">Rilis Publik Terdistribusi</text>
      <text x="0" y="40" class="box-desc">Setiap akhir sprint menghasilkan versi stabil</text>
      <text x="0" y="58" class="box-desc">yang langsung terdeploy ke production edge.</text>
      
      <rect x="0" y="75" width="260" height="85" rx="8" fill="#f0fdf4" stroke="#bbf7d0" />
      <text x="12" y="96" class="mono" font-weight="700" fill="#166534">PRODUCTION READY:</text>
      <text x="12" y="116" class="mono" font-size="11">Domain: katakating.pages.dev</text>
      <text x="12" y="134" class="mono" font-size="11">Latensi Edge: &lt; 25 ms</text>
      <text x="12" y="150" class="mono" font-size="11">Lighthouse Score: 100/100</text>
    </g>

    <!-- Feedback Arrow back to Step 1 -->
    <g transform="translate(20, 245)">
      <rect x="0" y="0" width="260" height="95" rx="8" fill="#f8fafc" stroke="#e2e8f0" />
      <text x="12" y="22" font-size="12" font-weight="700" fill="#0f172a">Continuous Feedback Loop</text>
      <text x="12" y="42" class="box-desc">Umpan balik langsung dari mahasiswa</text>
      <text x="12" y="60" class="box-desc">yang mencoba platform menjadi dasar</text>
      <text x="12" y="78" class="box-desc">penyusunan backlog sprint selanjutnya.</text>
    </g>
  </g>

  <!-- Big Feedback Loop Path from Bottom Right to Bottom Left -->
  <path d="M 1390 680 L 1390 880 L 200 880 L 200 605" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6,6" marker-end="url(#arrow)" />
  <rect x="680" y="865" width="240" height="26" rx="13" fill="#ffffff" stroke="#cbd5e1" />
  <text x="800" y="882" class="arrow-text" fill="#64748b" text-anchor="middle">Iterative Feedback Loop Mahasiswa</text>

</svg>"""

# 2. UML USE CASE DIAGRAM
svg_usecase = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1100" width="1600" height="1100">
  <defs>
    <style>
      .title { font-family: 'Inter', sans-serif; font-size: 26px; font-weight: 800; fill: #0f172a; }
      .subtitle { font-family: 'Inter', sans-serif; font-size: 14px; fill: #64748b; }
      .boundary-title { font-family: 'Inter', sans-serif; font-size: 16px; font-weight: 700; fill: #0f172a; }
      .actor-label { font-family: 'Inter', sans-serif; font-size: 14px; font-weight: 700; fill: #0f172a; text-anchor: middle; }
      .actor-sub { font-family: 'Inter', sans-serif; font-size: 11px; fill: #64748b; text-anchor: middle; }
      .uc-text { font-family: 'Inter', sans-serif; font-size: 12.5px; font-weight: 600; fill: #1e293b; text-anchor: middle; }
      .uc-id { font-family: 'JetBrains Mono', monospace; font-size: 10px; font-weight: 700; fill: #64748b; text-anchor: middle; }
      .stereotype { font-family: 'JetBrains Mono', monospace; font-size: 11px; font-style: italic; fill: #ea580c; text-anchor: middle; }
      .stereotype-ext { font-family: 'JetBrains Mono', monospace; font-size: 11px; font-style: italic; fill: #0284c7; text-anchor: middle; }
    </style>
    <marker id="uc-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#64748b" />
    </marker>
    <marker id="uc-arrow-orange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#ea580c" />
    </marker>
    <marker id="uc-arrow-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#0284c7" />
    </marker>
    <filter id="uc-shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.04" />
    </filter>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" />
  <rect x="25" y="25" width="1550" height="1050" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5" />

  <!-- Header -->
  <g transform="translate(60, 75)">
    <rect x="0" y="0" width="8" height="38" rx="4" fill="#0284c7" />
    <text x="24" y="22" class="title">UML USE CASE DIAGRAM SISTEM REPOSITORI KATAKATING</text>
    <text x="24" y="38" class="subtitle">Pemetaan Fungsionalitas Pengguna Umum, Kontributor Naskah, dan Kurator Laboratorium</text>
  </g>

  <!-- System Boundary Box -->
  <g transform="translate(360, 140)">
    <rect width="880" height="900" rx="12" fill="#ffffff" stroke="#94a3b8" stroke-width="2" stroke-dasharray="8,4" />
    <rect x="0" y="0" width="880" height="40" rx="12" fill="#f1f5f9" />
    <rect x="0" y="25" width="880" height="15" fill="#f1f5f9" />
    <text x="24" y="26" class="boundary-title">Batasan Sistem: Platform Repositori &amp; Panduan Praktikum KataKating</text>
  </g>

  <!-- ACTORS (Left) -->
  <!-- Actor 1: Mahasiswa / Pembaca -->
  <g transform="translate(180, 290)">
    <!-- Stick Figure -->
    <circle cx="0" cy="-45" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="2.5" />
    <line x1="0" y1="-29" x2="0" y2="15" stroke="#0f172a" stroke-width="2.5" />
    <line x1="-30" y1="-12" x2="30" y2="-12" stroke="#0f172a" stroke-width="2.5" />
    <line x1="0" y1="15" x2="-22" y2="52" stroke="#0f172a" stroke-width="2.5" />
    <line x1="0" y1="15" x2="22" y2="52" stroke="#0f172a" stroke-width="2.5" />
    <text x="0" y="78" class="actor-label">Mahasiswa</text>
    <text x="0" y="96" class="actor-sub">(Pengguna / Pembaca)</text>
  </g>

  <!-- Actor 2: Mahasiswa Kontributor -->
  <g transform="translate(180, 710)">
    <!-- Stick Figure -->
    <circle cx="0" cy="-45" r="16" fill="#ffffff" stroke="#ea580c" stroke-width="2.5" />
    <line x1="0" y1="-29" x2="0" y2="15" stroke="#ea580c" stroke-width="2.5" />
    <line x1="-30" y1="-12" x2="30" y2="-12" stroke="#ea580c" stroke-width="2.5" />
    <line x1="0" y1="15" x2="-22" y2="52" stroke="#ea580c" stroke-width="2.5" />
    <line x1="0" y1="15" x2="22" y2="52" stroke="#ea580c" stroke-width="2.5" />
    <text x="0" y="78" class="actor-label" fill="#c2410c">Kontributor</text>
    <text x="0" y="96" class="actor-sub">(Penulis Naskah)</text>
  </g>

  <!-- Actor 3: Kurator / Admin Lab (Right) -->
  <g transform="translate(1420, 520)">
    <!-- Stick Figure -->
    <circle cx="0" cy="-45" r="16" fill="#ffffff" stroke="#059669" stroke-width="2.5" />
    <line x1="0" y1="-29" x2="0" y2="15" stroke="#059669" stroke-width="2.5" />
    <line x1="-30" y1="-12" x2="30" y2="-12" stroke="#059669" stroke-width="2.5" />
    <line x1="0" y1="15" x2="-22" y2="52" stroke="#059669" stroke-width="2.5" />
    <line x1="0" y1="15" x2="22" y2="52" stroke="#059669" stroke-width="2.5" />
    <text x="0" y="78" class="actor-label" fill="#047857">Kurator Lab</text>
    <text x="0" y="96" class="actor-sub">(Admin / Asisten)</text>
  </g>

  <!-- USE CASES OVALS -->
  <!-- UC-01: Cari & Jelajah Katalog -->
  <g transform="translate(560, 220)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="145" ry="34" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" />
    <text x="0" y="-8" class="uc-id">UC-01</text>
    <text x="0" y="10" class="uc-text">Menjelajah Katalog &amp; Filter Prodi</text>
  </g>

  <!-- UC-02: Baca Naskah & Copy Kode -->
  <g transform="translate(560, 310)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="145" ry="34" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" />
    <text x="0" y="-8" class="uc-id">UC-02</text>
    <text x="0" y="10" class="uc-text">Membaca Naskah &amp; Salin Sintaks</text>
  </g>

  <!-- UC-03: Putar Neural Audio TTS (Extend UC-02) -->
  <g transform="translate(980, 260)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="155" ry="34" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="1.8" />
    <text x="0" y="-8" class="uc-id" fill="#0369a1">UC-03</text>
    <text x="0" y="10" class="uc-text" fill="#0c4a6e">Mendengarkan Neural Audio (TTS)</text>
  </g>

  <!-- UC-04: Eksplorasi Knowledge Graph -->
  <g transform="translate(560, 400)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="145" ry="34" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" />
    <text x="0" y="-8" class="uc-id">UC-04</text>
    <text x="0" y="10" class="uc-text">Eksplorasi Graf Pengetahuan</text>
  </g>

  <!-- UC-05: Unduh Template Praktikum -->
  <g transform="translate(560, 490)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="145" ry="34" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" />
    <text x="0" y="-8" class="uc-id">UC-05</text>
    <text x="0" y="10" class="uc-text">Mengunduh Format Template (.md/.docx)</text>
  </g>

  <!-- UC-06: Unggah Dokumen Praktikum -->
  <g transform="translate(560, 630)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="145" ry="34" fill="#fff7ed" stroke="#fdba74" stroke-width="2" />
    <text x="0" y="-8" class="uc-id" fill="#c2410c">UC-06</text>
    <text x="0" y="10" class="uc-text" fill="#7c2d12">Mengunggah Berkas Praktikum</text>
  </g>

  <!-- UC-07: Ekstraksi Otomatis Dokumen (Include UC-06) -->
  <g transform="translate(980, 580)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="155" ry="34" fill="#fff7ed" stroke="#fed7aa" stroke-width="1.8" />
    <text x="0" y="-8" class="uc-id" fill="#9a3412">UC-07</text>
    <text x="0" y="10" class="uc-text" fill="#7c2d12">Ekstraksi Dokumen (Mammoth.js)</text>
  </g>

  <!-- UC-08: Penerbitan & Cek Tiket KTK (Include UC-06) -->
  <g transform="translate(980, 680)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="155" ry="34" fill="#fff7ed" stroke="#fed7aa" stroke-width="1.8" />
    <text x="0" y="-8" class="uc-id" fill="#9a3412">UC-08</text>
    <text x="0" y="10" class="uc-text" fill="#7c2d12">Penerbitan &amp; Pelacakan Tiket KTK</text>
  </g>

  <!-- UC-09: Tinjau Antrean Pengajuan (Review Queue) -->
  <g transform="translate(980, 790)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="155" ry="34" fill="#f0fdf4" stroke="#86efac" stroke-width="2" />
    <text x="0" y="-8" class="uc-id" fill="#15803d">UC-09</text>
    <text x="0" y="10" class="uc-text" fill="#14532d">Meninjau Antrean Naskah Masuk</text>
  </g>

  <!-- UC-10: Verifikasi & Publikasi Naskah -->
  <g transform="translate(980, 890)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="155" ry="34" fill="#f0fdf4" stroke="#86efac" stroke-width="2" />
    <text x="0" y="-8" class="uc-id" fill="#15803d">UC-10</text>
    <text x="0" y="10" class="uc-text" fill="#14532d">Verifikasi &amp; Persetujuan Naskah</text>
  </g>

  <!-- UC-11: Sinkronisasi Basis Data Cloudflare D1 (Include UC-10) -->
  <g transform="translate(560, 930)" filter="url(#uc-shadow)">
    <ellipse cx="0" cy="0" rx="145" ry="34" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.8" />
    <text x="0" y="-8" class="uc-id">UC-11</text>
    <text x="0" y="10" class="uc-text">Sinkronisasi Basis Data Edge D1</text>
  </g>

  <!-- ASSOCIATIONS (Lines) -->
  <!-- Mahasiswa to UC-01, 02, 04, 05 -->
  <line x1="220" y1="280" x2="415" y2="225" stroke="#64748b" stroke-width="1.8" />
  <line x1="220" y1="290" x2="415" y2="310" stroke="#64748b" stroke-width="1.8" />
  <line x1="220" y1="300" x2="415" y2="400" stroke="#64748b" stroke-width="1.8" />
  <line x1="220" y1="310" x2="415" y2="480" stroke="#64748b" stroke-width="1.8" />

  <!-- Kontributor to UC-06 & Generalize from Mahasiswa -->
  <line x1="220" y1="710" x2="415" y2="635" stroke="#ea580c" stroke-width="2" />
  <line x1="220" y1="720" x2="825" y2="685" stroke="#ea580c" stroke-width="1.8" />
  <!-- Generalization Kontributor is a Mahasiswa -->
  <path d="M 180 630 L 180 390" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="6,4" />
  <polygon points="180,375 174,390 186,390" fill="#ffffff" stroke="#64748b" stroke-width="2" />

  <!-- Kurator to UC-09, UC-10 -->
  <line x1="1380" y1="520" x2="1135" y2="785" stroke="#059669" stroke-width="2" />
  <line x1="1380" y1="530" x2="1135" y2="885" stroke="#059669" stroke-width="2" />

  <!-- STEREOTYPES (<<include>> and <<extend>>) -->
  <!-- UC-03 extends UC-02 -->
  <path d="M 825 285 L 705 305" fill="none" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="5,5" marker-end="url(#uc-arrow-blue)" />
  <text x="765" y="285" class="stereotype-ext">&lt;&lt;extend&gt;&gt;</text>

  <!-- UC-06 includes UC-07 -->
  <path d="M 705 615 L 825 590" fill="none" stroke="#ea580c" stroke-width="1.8" stroke-dasharray="5,5" marker-end="url(#uc-arrow-orange)" />
  <text x="765" y="595" class="stereotype">&lt;&lt;include&gt;&gt;</text>

  <!-- UC-06 includes UC-08 -->
  <path d="M 705 645 L 825 670" fill="none" stroke="#ea580c" stroke-width="1.8" stroke-dasharray="5,5" marker-end="url(#uc-arrow-orange)" />
  <text x="765" y="670" class="stereotype">&lt;&lt;include&gt;&gt;</text>

  <!-- UC-10 includes UC-11 -->
  <path d="M 835 905 L 705 925" fill="none" stroke="#059669" stroke-width="1.8" stroke-dasharray="5,5" marker-end="url(#uc-arrow)" />
  <text x="770" y="910" class="stereotype" fill="#059669">&lt;&lt;include&gt;&gt;</text>

</svg>"""

# 3. UML ACTIVITY DIAGRAM
svg_activity = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1200" width="1600" height="1200">
  <defs>
    <style>
      .title { font-family: 'Inter', sans-serif; font-size: 26px; font-weight: 800; fill: #0f172a; }
      .subtitle { font-family: 'Inter', sans-serif; font-size: 14px; fill: #64748b; }
      .swimlane-title { font-family: 'Inter', sans-serif; font-size: 15px; font-weight: 700; fill: #ffffff; text-anchor: middle; }
      .act-text { font-family: 'Inter', sans-serif; font-size: 12px; font-weight: 600; fill: #1e293b; text-anchor: middle; }
      .act-sub { font-family: 'Inter', sans-serif; font-size: 10.5px; fill: #64748b; text-anchor: middle; }
      .decision-text { font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; fill: #0f172a; text-anchor: middle; }
      .edge-label { font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 600; fill: #ea580c; }
    </style>
    <marker id="act-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#475569" />
    </marker>
    <marker id="act-arrow-orange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#ea580c" />
    </marker>
    <marker id="act-arrow-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#059669" />
    </marker>
    <filter id="act-shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.06" />
    </filter>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" />
  <rect x="25" y="25" width="1550" height="1150" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5" />

  <!-- Header -->
  <g transform="translate(60, 75)">
    <rect x="0" y="0" width="8" height="38" rx="4" fill="#059669" />
    <text x="24" y="22" class="title">UML ACTIVITY DIAGRAM ALUR INGESTI, PENGAJUAN &amp; KURASI</text>
    <text x="24" y="38" class="subtitle">Aktivitas Partisi Mahasiswa Kontributor, Mesin Klien, Edge API, dan Kurator Laboratorium</text>
  </g>

  <!-- SWIMLANES (4 Partitions) -->
  <!-- Lane 1: Mahasiswa Kontributor (x=60 to 420, width=360) -->
  <rect x="60" y="130" width="360" height="1010" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
  <rect x="60" y="130" width="360" height="42" fill="#1e293b" />
  <text x="240" y="156" class="swimlane-title">Mahasiswa (Kontributor)</text>

  <!-- Lane 2: Client-side Engine (x=420 to 800, width=380) -->
  <rect x="420" y="130" width="380" height="1010" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" />
  <rect x="420" y="130" width="380" height="42" fill="#0f172a" />
  <text x="610" y="156" class="swimlane-title">Frontend Engine (Astro/Mammoth)</text>

  <!-- Lane 3: Cloudflare Edge & D1 (x=800 to 1180, width=380) -->
  <rect x="800" y="130" width="380" height="1010" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
  <rect x="800" y="130" width="380" height="42" fill="#ea580c" />
  <text x="990" y="156" class="swimlane-title">Cloudflare Edge &amp; D1 Database</text>

  <!-- Lane 4: Kurator / Admin (x=1180 to 1540, width=360) -->
  <rect x="1180" y="130" width="360" height="1010" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" />
  <rect x="1180" y="130" width="360" height="42" fill="#047857" />
  <text x="1360" y="156" class="swimlane-title">Kurator / Asisten Lab</text>

  <!-- WORKFLOW STEPS -->
  <!-- 1. Start Node in Lane 1 -->
  <circle cx="240" cy="210" r="14" fill="#0f172a" />
  <path d="M 240 224 L 240 260" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#act-arrow)" />

  <!-- Action: Seret berkas -->
  <g transform="translate(130, 260)" filter="url(#act-shadow)">
    <rect width="220" height="55" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <text x="110" y="24" class="act-text">Drag-and-Drop Berkas</text>
    <text x="110" y="42" class="act-sub">Format .docx, .pdf, atau .md</text>
  </g>
  <path d="M 350 287 L 500 287" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#act-arrow)" />

  <!-- Lane 2: Deteksi format berkas -->
  <g transform="translate(500, 260)" filter="url(#act-shadow)">
    <rect width="220" height="55" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <text x="110" y="24" class="act-text">Baca File Header Sisi Klien</text>
    <text x="110" y="42" class="act-sub">FileReader ArrayBuffer</text>
  </g>
  <path d="M 610 315 L 610 355" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#act-arrow)" />

  <!-- Lane 2: Decision Tipe Berkas -->
  <g transform="translate(545, 355)">
    <polygon points="65,0 130,35 65,70 0,35" fill="#ffffff" stroke="#0f172a" stroke-width="1.8" />
    <text x="65" y="38" class="decision-text">Tipe Berkas?</text>
  </g>

  <!-- Path if Word (.docx) -->
  <path d="M 545 390 L 480 390 L 480 460" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#act-arrow)" />
  <text x="495" y="380" class="edge-label">.docx</text>
  <g transform="translate(380, 460)" filter="url(#act-shadow)">
    <rect width="200" height="50" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <text x="100" y="22" class="act-text">Ekstraksi Mammoth.js</text>
    <text x="100" y="38" class="act-sub">Konversi Word ke Markdown</text>
  </g>

  <!-- Path if Markdown (.md) -->
  <path d="M 675 390 L 740 390 L 740 460" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#act-arrow)" />
  <text x="690" y="380" class="edge-label">.md / .txt</text>
  <g transform="translate(640, 460)" filter="url(#act-shadow)">
    <rect width="200" height="50" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <text x="100" y="22" class="act-text">Ekstraksi Frontmatter</text>
    <text x="100" y="38" class="act-sub">Auto-fill Judul &amp; Topik</text>
  </g>

  <!-- Join Bar -->
  <line x1="460" y1="545" x2="760" y2="545" stroke="#0f172a" stroke-width="5" stroke-linecap="round" />
  <path d="M 480 510 L 480 545" fill="none" stroke="#475569" stroke-width="2" />
  <path d="M 740 510 L 740 545" fill="none" stroke="#475569" stroke-width="2" />
  <path d="M 610 545 L 610 575" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#act-arrow)" />

  <!-- Lane 2: Render Live Preview -->
  <g transform="translate(500, 575)" filter="url(#act-shadow)">
    <rect width="220" height="50" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <text x="110" y="22" class="act-text">Render Pratinjau Naskah</text>
    <text x="110" y="38" class="act-sub">Tab Live Preview &amp; Editor</text>
  </g>
  <path d="M 500 600 L 350 600" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#act-arrow)" />

  <!-- Lane 1: Verifikasi & Submit -->
  <g transform="translate(130, 575)" filter="url(#act-shadow)">
    <rect width="220" height="50" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <text x="110" y="22" class="act-text">Lengkapi NIM &amp; Prodi</text>
    <text x="110" y="38" class="act-sub">Tekan Tombol "Ajukan Catatan"</text>
  </g>
  <path d="M 240 625 L 240 670 L 890 670" fill="none" stroke="#ea580c" stroke-width="2" marker-end="url(#act-arrow-orange)" />
  <text x="320" y="660" class="edge-label">POST /api/submissions</text>

  <!-- Lane 3: Edge Validation -->
  <g transform="translate(890, 645)" filter="url(#act-shadow)">
    <rect width="220" height="50" rx="8" fill="#fff7ed" stroke="#fdba74" stroke-width="1.5" />
    <text x="110" y="22" class="act-text" fill="#9a3412">Validasi Skema di Edge</text>
    <text x="110" y="38" class="act-sub">Pages Functions V8 Isolate</text>
  </g>
  <path d="M 1000 695 L 1000 735" fill="none" stroke="#ea580c" stroke-width="2" marker-end="url(#act-arrow-orange)" />

  <!-- Lane 3: Generate Ticket & Store D1 -->
  <g transform="translate(890, 735)" filter="url(#act-shadow)">
    <rect width="220" height="60" rx="8" fill="#fff7ed" stroke="#fdba74" stroke-width="1.5" />
    <text x="110" y="22" class="act-text" fill="#9a3412">Terbitkan Tiket KTK-XXXX</text>
    <text x="110" y="38" class="act-sub">Simpan ke Basis Data D1</text>
    <text x="110" y="52" class="act-sub">(Status: pending_review)</text>
  </g>

  <!-- Parallel fork: Ticket to Mahasiswa, Queue to Curator -->
  <line x1="860" y1="835" x2="1400" y2="835" stroke="#0f172a" stroke-width="5" stroke-linecap="round" />
  <path d="M 1000 795 L 1000 835" fill="none" stroke="#ea580c" stroke-width="2" />

  <!-- Branch to Mahasiswa: Display Ticket -->
  <path d="M 880 835 L 880 870 L 350 870" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#act-arrow)" />
  <g transform="translate(130, 845)" filter="url(#act-shadow)">
    <rect width="220" height="50" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" />
    <text x="110" y="22" class="act-text" fill="#166534">Terima Bukti Tiket KTK</text>
    <text x="110" y="38" class="act-sub">Pelacakan Status Pengajuan</text>
  </g>

  <!-- Branch to Kurator: Review Queue -->
  <path d="M 1360 835 L 1360 870" fill="none" stroke="#047857" stroke-width="2" marker-end="url(#act-arrow-green)" />
  <g transform="translate(1250, 870)" filter="url(#act-shadow)">
    <rect width="220" height="50" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" />
    <text x="110" y="22" class="act-text" fill="#14532d">Periksa Antrean Moderasi</text>
    <text x="110" y="38" class="act-sub">Verifikasi Kualitas &amp; Orisinalitas</text>
  </g>
  <path d="M 1360 920 L 1360 955" fill="none" stroke="#047857" stroke-width="2" marker-end="url(#act-arrow-green)" />

  <!-- Lane 4: Decision Persetujuan Kurator -->
  <g transform="translate(1295, 955)">
    <polygon points="65,0 130,35 65,70 0,35" fill="#ffffff" stroke="#047857" stroke-width="1.8" />
    <text x="65" y="38" class="decision-text">Disetujui?</text>
  </g>

  <!-- Rejection Path -->
  <path d="M 1425 990 L 1500 990 L 1500 1080 L 1000 1080" fill="none" stroke="#dc2626" stroke-width="2" marker-end="url(#act-arrow)" />
  <text x="1440" y="980" class="edge-label" fill="#dc2626">[Tidak/Revisi]</text>

  <!-- Approval Path to Edge D1 -->
  <path d="M 1295 990 L 1110 990" fill="none" stroke="#059669" stroke-width="2" marker-end="url(#act-arrow-green)" />
  <text x="1170" y="980" class="edge-label" fill="#059669">[Ya/Lolos]</text>

  <!-- Lane 3: Publish to D1 & Edge Catalog -->
  <g transform="translate(890, 965)" filter="url(#act-shadow)">
    <rect width="220" height="55" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="2" />
    <text x="110" y="24" class="act-text" fill="#166534">Update D1 (published)</text>
    <text x="110" y="42" class="act-sub">Katalog Publik &amp; Knowledge Graph</text>
  </g>
  <path d="M 1000 1020 L 1000 1055" fill="none" stroke="#475569" stroke-width="2" marker-end="url(#act-arrow)" />

  <!-- Final Node (Double Circle) -->
  <circle cx="1000" cy="1080" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="2" />
  <circle cx="1000" cy="1080" r="8" fill="#0f172a" />

</svg>"""

# 4. UML CLASS DIAGRAM
svg_class = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1100" width="1600" height="1100">
  <defs>
    <style>
      .title { font-family: 'Inter', sans-serif; font-size: 26px; font-weight: 800; fill: #0f172a; }
      .subtitle { font-family: 'Inter', sans-serif; font-size: 14px; fill: #64748b; }
      .class-name { font-family: 'Inter', sans-serif; font-size: 14px; font-weight: 700; fill: #ffffff; text-anchor: middle; }
      .class-name-dark { font-family: 'Inter', sans-serif; font-size: 14px; font-weight: 700; fill: #0f172a; text-anchor: middle; }
      .class-sub { font-family: 'JetBrains Mono', monospace; font-size: 10.5px; fill: #94a3b8; text-anchor: middle; }
      .code-attr { font-family: 'JetBrains Mono', monospace; font-size: 11.5px; fill: #1e293b; }
      .code-meth { font-family: 'JetBrains Mono', monospace; font-size: 11.5px; fill: #0f766e; }
      .mult { font-family: 'JetBrains Mono', monospace; font-size: 12px; font-weight: 700; fill: #475569; }
      .rel-label { font-family: 'Inter', sans-serif; font-size: 11px; font-weight: 600; fill: #64748b; text-anchor: middle; }
    </style>
    <marker id="class-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#475569" />
    </marker>
    <filter id="cls-shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#0f172a" flood-opacity="0.06" />
    </filter>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" />
  <rect x="25" y="25" width="1550" height="1050" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5" />

  <!-- Header -->
  <g transform="translate(60, 75)">
    <rect x="0" y="0" width="8" height="38" rx="4" fill="#6366f1" />
    <text x="24" y="22" class="title">UML CLASS DIAGRAM STRUKTUR ENTITAS &amp; KOMPONEN SISTEM</text>
    <text x="24" y="38" class="subtitle">Diagram Kelas Terstruktur: Entitas Naskah, Alur Pengajuan, Mesin Ekstraksi Klien, dan Layanan Aksesibilitas</text>
  </g>

  <!-- CLASS 1: User (Abstract Base) -->
  <g transform="translate(60, 160)" filter="url(#cls-shadow)">
    <rect width="280" height="190" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <rect x="0" y="0" width="280" height="42" rx="8" fill="#334155" />
    <rect x="0" y="25" width="280" height="17" fill="#334155" />
    <text x="140" y="20" class="class-sub">&lt;&lt;abstract&gt;&gt;</text>
    <text x="140" y="36" class="class-name">UserAccount</text>
    
    <!-- Attributes -->
    <text x="14" y="65" class="code-attr">+ id: String</text>
    <text x="14" y="83" class="code-attr">+ nim: String</text>
    <text x="14" y="101" class="code-attr">+ fullName: String</text>
    <text x="14" y="119" class="code-attr">+ prodi: String</text>
    <line x1="0" y1="130" x2="280" y2="130" stroke="#e2e8f0" stroke-width="1" />
    
    <!-- Methods -->
    <text x="14" y="152" class="code-meth">+ getRole(): UserRole</text>
    <text x="14" y="172" class="code-meth">+ validateIdentity(): Boolean</text>
  </g>

  <!-- CLASS 2: Contributor (Subclass of User) -->
  <g transform="translate(60, 410)" filter="url(#cls-shadow)">
    <rect width="280" height="170" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <rect x="0" y="0" width="280" height="38" rx="8" fill="#ea580c" />
    <rect x="0" y="22" width="280" height="16" fill="#ea580c" />
    <text x="140" y="25" class="class-name">StudentContributor</text>
    
    <text x="14" y="62" class="code-attr">+ totalUploads: Integer</text>
    <text x="14" y="80" class="code-attr">+ reputationScore: Integer</text>
    <line x1="0" y1="92" x2="280" y2="92" stroke="#e2e8f0" stroke-width="1" />
    
    <text x="14" y="114" class="code-meth">+ submitDocument(doc: File): Ticket</text>
    <text x="14" y="134" class="code-meth">+ trackSubmission(id: String): Status</text>
    <text x="14" y="154" class="code-meth">+ getMyGuides(): List&lt;Guide&gt;</text>
  </g>
  <!-- Inheritance Arrow: Contributor -> User -->
  <line x1="200" y1="410" x2="200" y2="368" stroke="#475569" stroke-width="1.8" />
  <polygon points="200,352 193,368 207,368" fill="#ffffff" stroke="#475569" stroke-width="1.8" />

  <!-- CLASS 3: Curator (Subclass of User) -->
  <g transform="translate(60, 640)" filter="url(#cls-shadow)">
    <rect width="280" height="170" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <rect x="0" y="0" width="280" height="38" rx="8" fill="#047857" />
    <rect x="0" y="22" width="280" height="16" fill="#047857" />
    <text x="140" y="25" class="class-name">LabCurator</text>
    
    <text x="14" y="62" class="code-attr">+ curatorLevel: String</text>
    <text x="14" y="80" class="code-attr">+ assignedProdi: String</text>
    <line x1="0" y1="92" x2="280" y2="92" stroke="#e2e8f0" stroke-width="1" />
    
    <text x="14" y="114" class="code-meth">+ reviewQueue(): List&lt;Submission&gt;</text>
    <text x="14" y="134" class="code-meth">+ approve(ticketId, note): Boolean</text>
    <text x="14" y="154" class="code-meth">+ reject(ticketId, reason): Boolean</text>
  </g>
  <!-- Inheritance Arrow: Curator -> User -->
  <path d="M 120 640 L 120 370" fill="none" stroke="#475569" stroke-width="1.8" />
  <polygon points="120,352 113,370 127,370" fill="#ffffff" stroke="#475569" stroke-width="1.8" />

  <!-- CLASS 4: SubmissionTicket (Central Workflow) -->
  <g transform="translate(450, 410)" filter="url(#cls-shadow)">
    <rect width="320" height="260" rx="8" fill="#ffffff" stroke="#fdba74" stroke-width="2" />
    <rect x="0" y="0" width="320" height="42" rx="8" fill="#ffedd5" />
    <rect x="0" y="25" width="320" height="17" fill="#ffedd5" />
    <text x="160" y="18" class="class-sub" fill="#c2410c">&lt;&lt;entity / workflow&gt;&gt;</text>
    <text x="160" y="34" class="class-name-dark">SubmissionTicket</text>
    
    <!-- Attributes -->
    <text x="14" y="65" class="code-attr">+ ticketCode: String [KTK-XXXX]</text>
    <text x="14" y="83" class="code-attr">+ originalFileName: String</text>
    <text x="14" y="101" class="code-attr">+ fileFormat: FileType [DOCX|PDF|MD]</text>
    <text x="14" y="119" class="code-attr">+ rawContentBuffer: ArrayBuffer</text>
    <text x="14" y="137" class="code-attr">+ parsedMarkdown: Text</text>
    <text x="14" y="155" class="code-attr">+ status: SubmissionStatus</text>
    <text x="14" y="173" class="code-attr">+ submittedAt: DateTime</text>
    <line x1="0" y1="185" x2="320" y2="185" stroke="#fed7aa" stroke-width="1" />
    
    <!-- Methods -->
    <text x="14" y="206" class="code-meth">+ generateTicketCode(): String</text>
    <text x="14" y="226" class="code-meth">+ persistToD1(): Boolean</text>
    <text x="14" y="246" class="code-meth">+ transitionState(newStatus): Void</text>
  </g>

  <!-- Association: Contributor submits SubmissionTicket -->
  <line x1="340" y1="495" x2="450" y2="495" stroke="#475569" stroke-width="1.8" />
  <text x="350" y="485" class="mult">1</text>
  <text x="430" y="485" class="mult">0..*</text>
  <text x="395" y="515" class="rel-label">mengajukan</text>

  <!-- Association: Curator reviews SubmissionTicket -->
  <line x1="340" y1="710" x2="520" y2="710" stroke="#475569" stroke-width="1.8" />
  <line x1="520" y1="710" x2="520" y2="670" stroke="#475569" stroke-width="1.8" />
  <text x="350" y="700" class="mult">1</text>
  <text x="535" y="685" class="mult">0..*</text>
  <text x="430" y="730" class="rel-label">memoderasi</text>

  <!-- CLASS 5: ClientDocumentParser (Utility / Boundary) -->
  <g transform="translate(450, 160)" filter="url(#cls-shadow)">
    <rect width="320" height="200" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <rect x="0" y="0" width="320" height="42" rx="8" fill="#0284c7" />
    <rect x="0" y="25" width="320" height="17" fill="#0284c7" />
    <text x="160" y="18" class="class-sub" fill="#e0f2fe">&lt;&lt;client boundary / utility&gt;&gt;</text>
    <text x="160" y="34" class="class-name">ClientDocumentParser</text>
    
    <text x="14" y="65" class="code-attr">+ supportedMimeTypes: List&lt;String&gt;</text>
    <text x="14" y="83" class="code-attr">+ maxFileSizeBytes: 10485760 (10MB)</text>
    <line x1="0" y1="95" x2="320" y2="95" stroke="#e2e8f0" stroke-width="1" />
    
    <text x="14" y="117" class="code-meth">+ parseDocxMammoth(buf: ArrayBuffer): MD</text>
    <text x="14" y="137" class="code-meth">+ extractFrontmatterYaml(txt: String): Meta</text>
    <text x="14" y="157" class="code-meth">+ sanitizeMarkdown(rawMd: String): MD</text>
    <text x="14" y="177" class="code-meth">+ validateMetadata(meta: Meta): Boolean</text>
  </g>
  <!-- Dependency: SubmissionTicket uses ClientDocumentParser -->
  <line x1="610" y1="360" x2="610" y2="410" stroke="#0284c7" stroke-width="1.8" stroke-dasharray="5,5" marker-end="url(#class-arrow)" />
  <text x="650" y="385" class="rel-label" fill="#0284c7">&lt;&lt;uses&gt;&gt;</text>

  <!-- CLASS 6: GuideDocument (Published Catalog Entity) -->
  <g transform="translate(870, 410)" filter="url(#cls-shadow)">
    <rect width="330" height="280" rx="8" fill="#ffffff" stroke="#86efac" stroke-width="2" />
    <rect x="0" y="0" width="330" height="42" rx="8" fill="#f0fdf4" />
    <rect x="0" y="25" width="330" height="17" fill="#f0fdf4" />
    <text x="165" y="18" class="class-sub" fill="#15803d">&lt;&lt;entity / catalog item&gt;&gt;</text>
    <text x="165" y="34" class="class-name-dark">GuideDocument</text>
    
    <text x="14" y="65" class="code-attr">+ id: String (UUID/Slug)</text>
    <text x="14" y="83" class="code-attr">+ title: String</text>
    <text x="14" y="101" class="code-attr">+ category: ScientificOrgan</text>
    <text x="14" y="119" class="code-attr">+ prodiTags: List&lt;String&gt;</text>
    <text x="14" y="137" class="code-attr">+ contentMarkdown: Text</text>
    <text x="14" y="155" class="code-attr">+ authorRefId: String</text>
    <text x="14" y="173" class="code-attr">+ viewsCount: Integer</text>
    <text x="14" y="191" class="code-attr">+ publishedAt: DateTime</text>
    <line x1="0" y1="203" x2="330" y2="203" stroke="#bbf7d0" stroke-width="1" />
    
    <text x="14" y="225" class="code-meth">+ renderHtmlAstro(): SafeHtml</text>
    <text x="14" y="245" class="code-meth">+ generateReadingTime(): Integer</text>
    <text x="14" y="265" class="code-meth">+ incrementViews(): Void</text>
  </g>

  <!-- Submission produces GuideDocument -->
  <line x1="770" y1="520" x2="870" y2="520" stroke="#059669" stroke-width="2" marker-end="url(#class-arrow)" />
  <text x="785" y="510" class="mult">1</text>
  <text x="850" y="510" class="mult">1</text>
  <text x="820" y="540" class="rel-label" fill="#059669">terbit ke</text>

  <!-- CLASS 7: NeuralAudioService (Accessibility Feature) -->
  <g transform="translate(1260, 230)" filter="url(#cls-shadow)">
    <rect width="280" height="210" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <rect x="0" y="0" width="280" height="42" rx="8" fill="#0284c7" />
    <rect x="0" y="25" width="280" height="17" fill="#0284c7" />
    <text x="140" y="18" class="class-sub" fill="#e0f2fe">&lt;&lt;service / audio&gt;&gt;</text>
    <text x="140" y="34" class="class-name">NeuralAudioEngine</text>
    
    <text x="14" y="65" class="code-attr">+ synthesisVoice: SpeechVoice</text>
    <text x="14" y="83" class="code-attr">+ speechRate: Float [0.8 .. 1.5]</text>
    <text x="14" y="101" class="code-attr">+ isPlaying: Boolean</text>
    <text x="14" y="119" class="code-attr">+ currentSectionIndex: Integer</text>
    <line x1="0" y1="131" x2="280" y2="131" stroke="#e2e8f0" stroke-width="1" />
    
    <text x="14" y="153" class="code-meth">+ loadArticleText(text): Void</text>
    <text x="14" y="173" class="code-meth">+ playNarrative(): Void</text>
    <text x="14" y="193" class="code-meth">+ pauseOrResume(): Void</text>
  </g>
  <!-- GuideDocument narrated by AudioService -->
  <line x1="1200" y1="460" x2="1320" y2="460" stroke="#0284c7" stroke-width="1.8" />
  <line x1="1320" y1="460" x2="1320" y2="440" stroke="#0284c7" stroke-width="1.8" />
  <text x="1210" y="450" class="mult">1</text>
  <text x="1335" y="435" class="mult">0..1</text>
  <text x="1265" y="480" class="rel-label">disuarakan</text>

  <!-- CLASS 8: KnowledgeGraphEngine (Relational Visualizer) -->
  <g transform="translate(1260, 560)" filter="url(#cls-shadow)">
    <rect width="280" height="230" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
    <rect x="0" y="0" width="280" height="42" rx="8" fill="#1e293b" />
    <rect x="0" y="25" width="280" height="17" fill="#1e293b" />
    <text x="140" y="18" class="class-sub" fill="#94a3b8">&lt;&lt;graph visualizer&gt;&gt;</text>
    <text x="140" y="34" class="class-name">KnowledgeGraphCluster</text>
    
    <text x="14" y="65" class="code-attr">+ nodes: List&lt;CortexNode&gt;</text>
    <text x="14" y="83" class="code-attr">+ synapses: List&lt;SynapseEdge&gt;</text>
    <text x="14" y="101" class="code-attr">+ activeFilterCategory: String</text>
    <text x="14" y="119" class="code-attr">+ zoomLevel: Float</text>
    <line x1="0" y1="131" x2="280" y2="131" stroke="#e2e8f0" stroke-width="1" />
    
    <text x="14" y="153" class="code-meth">+ calculateLayoutForce(): Void</text>
    <text x="14" y="173" class="code-meth">+ highlightPrerequisites(id): Void</text>
    <text x="14" y="193" class="code-meth">+ filterByProdi(prodi): Void</text>
    <text x="14" y="213" class="code-meth">+ renderCanvas(): Void</text>
  </g>
  <!-- GuideDocument mapped into KnowledgeGraph -->
  <line x1="1200" y1="620" x2="1260" y2="620" stroke="#475569" stroke-width="1.8" />
  <text x="1210" y="610" class="mult">1..*</text>
  <text x="1240" y="610" class="mult">1</text>
  <text x="1230" y="640" class="rel-label">dipetakan</text>

  <!-- CLASS 9: CloudflareD1Driver (Data Access Layer) -->
  <g transform="translate(660, 780)" filter="url(#cls-shadow)">
    <rect width="380" height="180" rx="8" fill="#ffffff" stroke="#fed7aa" stroke-width="2" />
    <rect x="0" y="0" width="380" height="42" rx="8" fill="#ea580c" />
    <rect x="0" y="25" width="380" height="17" fill="#ea580c" />
    <text x="190" y="18" class="class-sub" fill="#fff7ed">&lt;&lt;edge database binding / dao&gt;&gt;</text>
    <text x="190" y="34" class="class-name">CloudflareD1DatabaseDriver</text>
    
    <text x="14" y="65" class="code-attr">+ dbBinding: D1Database [env.DB]</text>
    <text x="14" y="83" class="code-attr">+ replicaRegion: String [global-edge]</text>
    <line x1="0" y1="95" x2="380" y2="95" stroke="#fed7aa" stroke-width="1" />
    
    <text x="14" y="117" class="code-meth">+ prepareStatement(sql: String): D1PreparedStatement</text>
    <text x="14" y="137" class="code-meth">+ executeTransaction(batch: List&lt;Query&gt;): D1Result</text>
    <text x="14" y="157" class="code-meth">+ syncReadReplicas(): Void</text>
  </g>
  <!-- Submission and Guide link to D1 Driver -->
  <line x1="610" y1="670" x2="610" y2="870" stroke="#ea580c" stroke-width="1.8" stroke-dasharray="5,5" />
  <line x1="610" y1="870" x2="660" y2="870" stroke="#ea580c" stroke-width="1.8" stroke-dasharray="5,5" marker-end="url(#class-arrow)" />

  <line x1="950" y1="690" x2="950" y2="780" stroke="#ea580c" stroke-width="1.8" stroke-dasharray="5,5" marker-end="url(#class-arrow)" />

</svg>"""

# 5. UML DEPLOYMENT DIAGRAM
svg_deployment = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1050" width="1600" height="1050">
  <defs>
    <style>
      .title { font-family: 'Inter', sans-serif; font-size: 26px; font-weight: 800; fill: #0f172a; }
      .subtitle { font-family: 'Inter', sans-serif; font-size: 14px; fill: #64748b; }
      .node-title { font-family: 'Inter', sans-serif; font-size: 15px; font-weight: 700; fill: #0f172a; }
      .node-sub { font-family: 'JetBrains Mono', monospace; font-size: 10.5px; fill: #64748b; }
      .artifact-title { font-family: 'Inter', sans-serif; font-size: 12.5px; font-weight: 700; fill: #0f172a; }
      .artifact-desc { font-family: 'Inter', sans-serif; font-size: 11px; fill: #475569; }
      .proto-title { font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; fill: #ea580c; text-anchor: middle; }
      .proto-sub { font-family: 'Inter', sans-serif; font-size: 10.5px; fill: #64748b; text-anchor: middle; }
    </style>
    <marker id="dep-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#475569" />
    </marker>
    <marker id="dep-arrow-orange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#ea580c" />
    </marker>
    <filter id="dep-shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0f172a" flood-opacity="0.06" />
    </filter>
  </defs>

  <rect width="100%" height="100%" fill="#ffffff" />
  <rect x="25" y="25" width="1550" height="1000" rx="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5" />

  <!-- Header -->
  <g transform="translate(60, 75)">
    <rect x="0" y="0" width="8" height="38" rx="4" fill="#f97316" />
    <text x="24" y="22" class="title">UML DEPLOYMENT &amp; CONFIGURATION DIAGRAM</text>
    <text x="24" y="38" class="subtitle">Topologi Fisik &amp; Cloud Arsitektur Terdistribusi Serverless Edge KataKating</text>
  </g>

  <!-- NODE 1: Client Device Node (Left) -->
  <g transform="translate(60, 160)" filter="url(#dep-shadow)">
    <!-- 3D Node Header Isometric effect -->
    <polygon points="0,0 20,-16 460,-16 440,0" fill="#e2e8f0" stroke="#cbd5e1" stroke-width="1.5" />
    <polygon points="440,0 460,-16 460,764 440,780" fill="#cbd5e1" stroke="#94a3b8" stroke-width="1.5" />
    <rect width="440" height="780" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5" />
    
    <g transform="translate(24, 28)">
      <text x="0" y="0" class="node-sub">&lt;&lt;device&gt;&gt;</text>
      <text x="0" y="20" class="node-title">Klien Mahasiswa (PC / Smartphone)</text>
    </g>

    <!-- Execution Environment: Web Browser -->
    <g transform="translate(20, 70)">
      <rect width="400" height="680" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" />
      <text x="16" y="22" class="node-sub">&lt;&lt;execution environment&gt;&gt;</text>
      <text x="16" y="40" font-family="'Inter', sans-serif" font-size="13.5" font-weight="700" fill="#1e293b">Modern Web Browser Engine</text>

      <!-- Artifact 1: Astro Runtime -->
      <g transform="translate(16, 65)">
        <rect width="368" height="120" rx="6" fill="#ffffff" stroke="#e2e8f0" />
        <rect x="12" y="10" width="8" height="8" fill="#ea580c" />
        <text x="26" y="18" class="node-sub">&lt;&lt;artifact&gt;&gt;</text>
        <text x="12" y="38" class="artifact-title">Astro Partial Hydration Runtime</text>
        <text x="12" y="58" class="artifact-desc">• Zero JS by default static HTML rendering</text>
        <text x="12" y="76" class="artifact-desc">• Islands architecture untuk interaktivitas</text>
        <text x="12" y="94" class="artifact-desc">• CSS Monokromatik &amp; Dark/Light Mode state</text>
      </g>

      <!-- Artifact 2: Mammoth.js Parser -->
      <g transform="translate(16, 205)">
        <rect width="368" height="125" rx="6" fill="#ffffff" stroke="#e2e8f0" />
        <rect x="12" y="10" width="8" height="8" fill="#0284c7" />
        <text x="26" y="18" class="node-sub">&lt;&lt;artifact / library&gt;&gt;</text>
        <text x="12" y="38" class="artifact-title">Mammoth.js Document Ingestion Engine</text>
        <text x="12" y="58" class="artifact-desc">• Ekstraksi lokal biner berkas .docx (.zip/xml)</text>
        <text x="12" y="76" class="artifact-desc">• Konversi heading, list, dan kode ke Markdown</text>
        <text x="12" y="94" class="artifact-desc">• Menghilangkan kebutuhan server upload berat</text>
      </g>

      <!-- Artifact 3: Web Speech TTS -->
      <g transform="translate(16, 350)">
        <rect width="368" height="125" rx="6" fill="#ffffff" stroke="#e2e8f0" />
        <rect x="12" y="10" width="8" height="8" fill="#10b981" />
        <text x="26" y="18" class="node-sub">&lt;&lt;artifact / api&gt;&gt;</text>
        <text x="12" y="38" class="artifact-title">Web Speech Synthesis API</text>
        <text x="12" y="58" class="artifact-desc">• Sintesis suara berbasis browser lokal</text>
        <text x="12" y="76" class="artifact-desc">• Rate speed control (0.8x - 1.25x)</text>
        <text x="12" y="94" class="artifact-desc">• Floating audio mini-player controller</text>
      </g>

      <!-- Artifact 4: Interactive Knowledge Graph -->
      <g transform="translate(16, 495)">
        <rect width="368" height="155" rx="6" fill="#ffffff" stroke="#e2e8f0" />
        <rect x="12" y="10" width="8" height="8" fill="#6366f1" />
        <text x="26" y="18" class="node-sub">&lt;&lt;artifact / canvas&gt;&gt;</text>
        <text x="12" y="38" class="artifact-title">Cytoscape / Interactive Canvas Graph</text>
        <text x="12" y="58" class="artifact-desc">• Render visual 14 simpul rumpun keilmuan</text>
        <text x="12" y="76" class="artifact-desc">• Force-directed physics calculation di GPU klien</text>
        <text x="12" y="94" class="artifact-desc">• Interaksi zoom, pan, lock, dan relasi prasyarat</text>
      </g>
    </g>
  </g>

  <!-- PROTOCOL 1 (Client to Cloudflare Pages PoP) -->
  <path d="M 500 310 L 630 310" fill="none" stroke="#0f172a" stroke-width="2.5" marker-end="url(#dep-arrow)" />
  <rect x="510" y="275" width="110" height="30" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="565" y="293" class="proto-title" fill="#0f172a">HTTP/3 (QUIC)</text>
  <text x="565" y="303" class="proto-sub">Port 443 / TLS 1.3</text>

  <!-- PROTOCOL 2 (Client to Cloudflare Functions API) -->
  <path d="M 500 590 L 630 590" fill="none" stroke="#ea580c" stroke-width="2.5" marker-end="url(#dep-arrow-orange)" />
  <rect x="505" y="555" width="120" height="30" rx="4" fill="#fff7ed" stroke="#fed7aa" />
  <text x="565" y="573" class="proto-title">REST / JSON</text>
  <text x="565" y="583" class="proto-sub">POST /api/submissions</text>

  <!-- NODE 2: Cloudflare Global Anycast Edge Network (Middle) -->
  <g transform="translate(630, 160)" filter="url(#dep-shadow)">
    <!-- 3D Node Header Isometric effect -->
    <polygon points="0,0 20,-16 480,-16 460,0" fill="#fed7aa" stroke="#fdba74" stroke-width="1.5" />
    <polygon points="460,0 480,-16 480,764 460,780" fill="#fdba74" stroke="#f97316" stroke-width="1.5" />
    <rect width="460" height="780" rx="4" fill="#ffffff" stroke="#f97316" stroke-width="2" />

    <g transform="translate(24, 28)">
      <text x="0" y="0" class="node-sub" fill="#ea580c">&lt;&lt;cloud edge infrastructure&gt;&gt;</text>
      <text x="0" y="20" class="node-title" fill="#9a3412">Cloudflare Global Edge Anycast Network</text>
    </g>

    <!-- Sub-Node A: Pages Edge CDN Host -->
    <g transform="translate(20, 70)">
      <rect width="420" height="290" rx="6" fill="#fffaf5" stroke="#fed7aa" stroke-width="1.5" />
      <text x="16" y="22" class="node-sub" fill="#ea580c">&lt;&lt;execution environment / static host&gt;&gt;</text>
      <text x="16" y="42" font-family="'Inter', sans-serif" font-size="14" font-weight="700" fill="#7c2d12">Cloudflare Pages CDN Edge Node</text>

      <g transform="translate(16, 60)">
        <rect width="388" height="95" rx="6" fill="#ffffff" stroke="#fed7aa" />
        <text x="12" y="20" class="node-sub">&lt;&lt;component / asset cache&gt;&gt;</text>
        <text x="12" y="38" class="artifact-title">Katalog Statis Terkompilasi (SSG)</text>
        <text x="12" y="58" class="artifact-desc">• 300+ Edge Data Centers di seluruh dunia</text>
        <text x="12" y="76" class="artifact-desc">• HTML, Tailwind CSS, &amp; aset terkompresi Brotli</text>
      </g>

      <g transform="translate(16, 170)">
        <rect width="388" height="95" rx="6" fill="#ffffff" stroke="#fed7aa" />
        <text x="12" y="20" class="node-sub">&lt;&lt;component / download templates&gt;&gt;</text>
        <text x="12" y="38" class="artifact-title">Paket Berkas Unduhan Akademik</text>
        <text x="12" y="58" class="artifact-desc">• Template laporan praktikum (.docx / .md)</text>
        <text x="12" y="76" class="artifact-desc">• Panduan sitasi IEEE dan APA standar Boash</text>
      </g>
    </g>

    <!-- Sub-Node B: Pages Functions Compute (V8 Isolates) -->
    <g transform="translate(20, 390)">
      <rect width="420" height="360" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" />
      <text x="16" y="22" class="node-sub" fill="#0284c7">&lt;&lt;serverless compute environment&gt;&gt;</text>
      <text x="16" y="42" font-family="'Inter', sans-serif" font-size="14" font-weight="700" fill="#0c4a6e">Cloudflare Pages Functions (V8 Isolates)</text>

      <g transform="translate(16, 60)">
        <rect width="388" height="85" rx="6" fill="#ffffff" stroke="#cbd5e1" />
        <text x="12" y="20" class="node-sub">&lt;&lt;component / api router&gt;&gt;</text>
        <text x="12" y="38" class="artifact-title">Ingestion API (/api/submissions)</text>
        <text x="12" y="58" class="artifact-desc">• Validasi payload JSON &amp; frontmatter schema</text>
        <text x="12" y="74" class="artifact-desc">• Zero cold-start (&lt; 5 ms startup time)</text>
      </g>

      <g transform="translate(16, 160)">
        <rect width="388" height="85" rx="6" fill="#ffffff" stroke="#cbd5e1" />
        <text x="12" y="20" class="node-sub">&lt;&lt;component / service&gt;&gt;</text>
        <text x="12" y="38" class="artifact-title">Ticket Generator Engine</text>
        <text x="12" y="58" class="artifact-desc">• Format unik KTK-[TIMESTAMP_BASE36]</text>
        <text x="12" y="74" class="artifact-desc">• Hashing integritas naskah SHA-256</text>
      </g>

      <g transform="translate(16, 260)">
        <rect width="388" height="80" rx="6" fill="#ffffff" stroke="#cbd5e1" />
        <text x="12" y="20" class="node-sub">&lt;&lt;component / security&gt;&gt;</text>
        <text x="12" y="38" class="artifact-title">CORS Guard &amp; Rate Limiting Edge</text>
        <text x="12" y="58" class="artifact-desc">• Proteksi anti-spam pengajuan dokumen</text>
      </g>
    </g>
  </g>

  <!-- PROTOCOL 3 (Edge Functions to D1 Storage Cluster) -->
  <path d="M 1090 570 L 1210 570" fill="none" stroke="#ea580c" stroke-width="2.5" marker-end="url(#dep-arrow-orange)" />
  <rect x="1100" y="535" width="100" height="30" rx="4" fill="#fff7ed" stroke="#fed7aa" />
  <text x="1150" y="553" class="proto-title">env.DB</text>
  <text x="1150" y="563" class="proto-sub">In-Process Binding</text>

  <!-- NODE 3: Cloudflare D1 Storage Node (Right) -->
  <g transform="translate(1210, 160)" filter="url(#dep-shadow)">
    <!-- 3D Node Header Isometric effect -->
    <polygon points="0,0 20,-16 350,-16 330,0" fill="#bbf7d0" stroke="#86efac" stroke-width="1.5" />
    <polygon points="330,0 350,-16 350,764 330,780" fill="#86efac" stroke="#16a34a" stroke-width="1.5" />
    <rect width="330" height="780" rx="4" fill="#ffffff" stroke="#16a34a" stroke-width="2" />

    <g transform="translate(20, 28)">
      <text x="0" y="0" class="node-sub" fill="#15803d">&lt;&lt;cloud database cluster&gt;&gt;</text>
      <text x="0" y="20" class="node-title" fill="#14532d">Cloudflare D1 Storage Engine</text>
    </g>

    <!-- Execution Environment: Distributed SQLite -->
    <g transform="translate(16, 70)">
      <rect width="298" height="680" rx="6" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5" />
      <text x="14" y="22" class="node-sub" fill="#15803d">&lt;&lt;database system&gt;&gt;</text>
      <text x="14" y="42" font-family="'Inter', sans-serif" font-size="13.5" font-weight="700" fill="#14532d">Serverless SQLite Engine</text>

      <!-- Table 1: Guides -->
      <g transform="translate(14, 65)">
        <rect width="270" height="135" rx="6" fill="#ffffff" stroke="#bbf7d0" />
        <rect x="10" y="10" width="8" height="8" fill="#16a34a" />
        <text x="24" y="18" class="node-sub">&lt;&lt;table artifact&gt;&gt;</text>
        <text x="10" y="38" class="artifact-title">guides (Naskah Terbit)</text>
        <text x="10" y="58" class="artifact-desc">• id (TEXT PRIMARY KEY)</text>
        <text x="10" y="74" class="artifact-desc">• title, category, prodi</text>
        <text x="10" y="90" class="artifact-desc">• content (Markdown Text)</text>
        <text x="10" y="106" class="artifact-desc">• views_count, published_at</text>
        <text x="10" y="122" class="artifact-desc">• INDEX on category, prodi</text>
      </g>

      <!-- Table 2: Submissions -->
      <g transform="translate(14, 215)">
        <rect width="270" height="145" rx="6" fill="#ffffff" stroke="#bbf7d0" />
        <rect x="10" y="10" width="8" height="8" fill="#ea580c" />
        <text x="24" y="18" class="node-sub">&lt;&lt;table artifact&gt;&gt;</text>
        <text x="10" y="38" class="artifact-title">submissions (Antrean)</text>
        <text x="10" y="58" class="artifact-desc">• id (KTK-XXXX PRIMARY KEY)</text>
        <text x="10" y="74" class="artifact-desc">• title, author_name, nim</text>
        <text x="10" y="90" class="artifact-desc">• status (pending|approved|rejected)</text>
        <text x="10" y="106" class="artifact-desc">• raw_payload, parsed_markdown</text>
        <text x="10" y="122" class="artifact-desc">• submitted_at, reviewed_at</text>
      </g>

      <!-- Table 3: Profiles & Likes -->
      <g transform="translate(14, 375)">
        <rect width="270" height="120" rx="6" fill="#ffffff" stroke="#bbf7d0" />
        <rect x="10" y="10" width="8" height="8" fill="#3b82f6" />
        <text x="24" y="18" class="node-sub">&lt;&lt;table artifact&gt;&gt;</text>
        <text x="10" y="38" class="artifact-title">profiles &amp; interactions</text>
        <text x="10" y="58" class="artifact-desc">• profiles (nim, name, role)</text>
        <text x="10" y="74" class="artifact-desc">• guide_likes (guide_id, user_id)</text>
        <text x="10" y="90" class="artifact-desc">• bookmarks (guide_id, user_id)</text>
      </g>

      <!-- Replication info -->
      <g transform="translate(14, 510)">
        <rect width="270" height="135" rx="6" fill="#ffffff" stroke="#cbd5e1" />
        <text x="10" y="22" class="node-sub">&lt;&lt;replication strategy&gt;&gt;</text>
        <text x="10" y="42" class="artifact-title">Replikasi Serverless</text>
        <text x="10" y="62" class="artifact-desc">• Single Primary Leader di APAC</text>
        <text x="10" y="78" class="artifact-desc">• Global Read Replicas di edge</text>
        <text x="10" y="94" class="artifact-desc">• Waktu kueri baca: &lt; 5 ms</text>
        <text x="10" y="110" class="artifact-desc">• Otomatis snapshot &amp; time travel</text>
      </g>
    </g>
  </g>

</svg>"""

diagrams = [
    ("diagram-agile.svg", "diagram-agile.png", svg_agile),
    ("uml-usecase.svg", "uml-usecase.png", svg_usecase),
    ("uml-activity.svg", "uml-activity.png", svg_activity),
    ("uml-class.svg", "uml-class.png", svg_class),
    ("uml-deployment.svg", "uml-deployment.png", svg_deployment)
]

for svg_name, png_name, content in diagrams:
    svg_path = os.path.join(OUT_DIR, svg_name)
    png_path = os.path.join(OUT_DIR, png_name)
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {svg_path}")
    
    # Convert to high-res PNG using rsvg-convert (2x zoom or crisp rendering)
    cmd = ["rsvg-convert", "--zoom=1.2", "-f", "png", "-o", png_path, svg_path]
    subprocess.run(cmd, check=True)
    print(f"Generated {png_path} ({os.path.getsize(png_path)} bytes)")

print("All 5 diagrams generated successfully!")

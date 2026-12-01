---
marp: true
theme: default
paginate: true
size: 16:9
transition: slide
style: |
  :root {
    --bg-page: #fafafa;
    --bg-card: #ffffff;
    --border-card: #e4e4e7;
    --border-subtle: #f4f4f5;
    --text-primary: #09090b;
    --text-secondary: #52525b;
    --text-muted: #71717a;
    --cf-orange: #f38020;
    --astro-accent: #ff5d01;
    --accent-green: #059669;
    --accent-blue: #0284c7;
    --accent-purple: #7c3aed;
    --accent-rose: #e11d48;
    --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.04);
    --shadow-md: 0 8px 24px -4px rgba(0, 0, 0, 0.07);
    --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  }

  section {
    background-color: var(--bg-page);
    background-image: 
      linear-gradient(rgba(0, 0, 0, 0.032) 1px, transparent 1px),
      linear-gradient(90deg, rgba(0, 0, 0, 0.032) 1px, transparent 1px);
    background-size: 26px 26px;
    color: var(--text-primary);
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Plus Jakarta Sans", sans-serif;
    padding: 36px 54px;
    letter-spacing: -0.015em;
    overflow: hidden;
  }

  header {
    font-family: "JetBrains Mono", monospace;
    font-size: 11px;
    letter-spacing: 0.12em;
    color: #71717a;
    text-transform: uppercase;
    display: flex;
    align-items: center;
    gap: 8px;
  }

  footer {
    font-family: "JetBrains Mono", monospace;
    font-size: 11px;
    color: #a1a1aa;
    border-top: 1px solid #e4e4e7;
    padding-top: 8px;
  }

  h1, h2, h3 {
    color: var(--text-primary);
    font-weight: 800;
    margin-top: 0;
    letter-spacing: -0.035em;
  }
  h1 { font-size: 48px; line-height: 1.1; }
  h2 { font-size: 30px; margin-bottom: 20px; }
  p { color: var(--text-secondary); font-size: 14.5px; line-height: 1.55; margin: 0; }

  /* ══════════════════════════════════════════════════════════════════
     MOTION GRAPHICS: STAGGERED COMPONENT CHOREOGRAPHY
     ══════════════════════════════════════════════════════════════════ */
  @keyframes motionEnter {
    0% {
      opacity: 0;
      transform: translateY(22px) scale(0.97);
    }
    100% {
      opacity: 1;
      transform: translateY(0) scale(1);
    }
  }

  @keyframes pulseDot {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.35; transform: scale(0.85); }
  }

  /* Entrance choreography on every active slide */
  section.bespoke-marp-active .badge,
  section.bespoke-marp-active .top-eyebrow {
    animation: motionEnter 0.4s var(--ease-out) 0.05s both;
  }

  section.bespoke-marp-active h1,
  section.bespoke-marp-active h2 {
    animation: motionEnter 0.45s var(--ease-out) 0.12s both;
  }

  section.bespoke-marp-active .hero-subtitle {
    animation: motionEnter 0.45s var(--ease-out) 0.18s both;
  }

  section.bespoke-marp-active .grid-2 > :nth-child(1),
  section.bespoke-marp-active .grid-3 > :nth-child(1),
  section.bespoke-marp-active .grid-4 > :nth-child(1) {
    animation: motionEnter 0.5s var(--ease-out) 0.2s both;
  }

  section.bespoke-marp-active .grid-2 > :nth-child(2),
  section.bespoke-marp-active .grid-3 > :nth-child(2),
  section.bespoke-marp-active .grid-4 > :nth-child(2) {
    animation: motionEnter 0.5s var(--ease-out) 0.27s both;
  }

  section.bespoke-marp-active .grid-3 > :nth-child(3),
  section.bespoke-marp-active .grid-4 > :nth-child(3) {
    animation: motionEnter 0.5s var(--ease-out) 0.34s both;
  }

  section.bespoke-marp-active .grid-4 > :nth-child(4) {
    animation: motionEnter 0.5s var(--ease-out) 0.41s both;
  }

  section.bespoke-marp-active .banner-callout,
  section.bespoke-marp-active .author-row,
  section.bespoke-marp-active .demo-pill-link,
  section.bespoke-marp-active .closing-qa-box {
    animation: motionEnter 0.5s var(--ease-out) 0.46s both;
  }

  /* ══════════════════════════════════════════════════════════════════
     COMPONENTS: BADGES, WINDOW BARS, ICONS & CARDS
     ══════════════════════════════════════════════════════════════════ */
  .badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 4px 12px;
    border-radius: 6px;
    font-size: 11.5px;
    font-family: "JetBrains Mono", monospace;
    font-weight: 600;
    background: #ffffff;
    border: 1px solid #e4e4e7;
    color: #18181b;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
    margin-bottom: 12px;
  }
  .badge-green {
    background: #f0fdf4;
    border-color: #bbf7d0;
    color: #15803d;
  }
  .badge-orange {
    background: #fff7ed;
    border-color: #fed7aa;
    color: #c2410c;
  }
  .badge-blue {
    background: #f0f9ff;
    border-color: #bae6fd;
    color: #0369a1;
  }

  .pulse-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background-color: #059669;
    display: inline-block;
    box-shadow: 0 0 8px rgba(5, 150, 105, 0.5);
    animation: pulseDot 2s infinite ease-in-out;
  }

  .window-bar {
    display: flex;
    align-items: center;
    gap: 6px;
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid #f4f4f5;
  }
  .w-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    display: inline-block;
  }
  .w-red { background: #fda4af; border: 1px solid #f43f5e; }
  .w-yellow { background: #fde68a; border: 1px solid #f59e0b; }
  .w-green { background: #86efac; border: 1px solid #10b981; }

  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
    align-items: stretch;
  }
  .grid-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    align-items: stretch;
  }
  .grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    align-items: stretch;
  }

  .card {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 8px;
    padding: 20px;
    box-shadow: var(--shadow-sm);
    position: relative;
    transition: transform 0.25s var(--ease-out), box-shadow 0.25s var(--ease-out);
  }
  .card:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
  }
  .card-highlight-orange {
    border-color: #fdba74;
    background: linear-gradient(180deg, #fffaf5 0%, #ffffff 100%);
    box-shadow: 0 4px 18px rgba(243, 128, 32, 0.08);
  }
  .card-highlight-green {
    border-color: #86efac;
    background: linear-gradient(180deg, #f6fef9 0%, #ffffff 100%);
    box-shadow: 0 4px 18px rgba(5, 150, 105, 0.08);
  }
  .card-highlight-blue {
    border-color: #7dd3fc;
    background: linear-gradient(180deg, #f0f9ff 0%, #ffffff 100%);
    box-shadow: 0 4px 18px rgba(2, 132, 199, 0.08);
  }

  .icon-box {
    width: 38px;
    height: 38px;
    border-radius: 6px;
    background: #f4f4f5;
    border: 1px solid #e4e4e7;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 12px;
  }

  .tag {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 2px 7px;
    border-radius: 4px;
    font-size: 11px;
    font-family: "JetBrains Mono", monospace;
    font-weight: 600;
    background: #f4f4f5;
    color: #3f3f46;
    border: 1px solid #e4e4e7;
  }

  .live-link {
    color: #059669;
    font-weight: 700;
    text-decoration: none;
    border-bottom: 1.5px solid #059669;
    padding-bottom: 1px;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    transition: opacity 0.2s ease, transform 0.2s ease;
  }
  .live-link:hover {
    opacity: 0.8;
    transform: translateY(-1px);
  }
---

<!-- 
_class: lead
_paginate: false
-->

<div style="display: flex; flex-direction: column; height: 100%; justify-content: center;">

<div style="display: flex; align-items: center; gap: 12px; margin-bottom: 6px;">
<div class="badge badge-green">
<span class="pulse-dot"></span> UTS PRESENTATION • 2026
</div>
<span class="top-eyebrow" style="font-family: 'JetBrains Mono', monospace; font-size: 11.5px; color: #71717a; display: flex; align-items: center; gap: 6px;">
<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#71717a" stroke-width="2.5"><polyline points="4 17 10 11 4 5"/><line x1="12" y1="19" x2="20" y2="19"/></svg>
OMARCHY EDITION
</span>
</div>

<h1 style="font-size: 52px; margin-bottom: 12px; color: #09090b; letter-spacing: -0.04em;">
KATAKATING
</h1>

<p class="hero-subtitle" style="font-size: 19.5px; color: #3f3f46; max-width: 840px; margin-bottom: 32px; line-height: 1.45;">
Repositori naskah catatan praktikum & panduan mandiri terbuka mahasiswa Universitas Boash. Dirancang monokromatik, bebas bloatware, dan ditenagai <strong style="color: #ea580c;">Cloudflare Global Edge</strong>.
</p>

<div class="author-row" style="display: flex; gap: 28px; align-items: center; border-top: 1px solid #e4e4e7; padding-top: 20px;">
<div style="display: flex; align-items: center; gap: 10px;">
<div class="icon-box" style="margin-bottom: 0; width: 34px; height: 34px;">
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#09090b" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
</div>
<div>
<span style="font-size: 10.5px; font-family: 'JetBrains Mono', monospace; color: #71717a; text-transform: uppercase;">Lead Architect</span>
<div style="font-weight: 700; font-size: 15px; color: #09090b;">Mu'adz Hudzaifah</div>
</div>
</div>

<div style="border-left: 1px solid #e4e4e7; height: 26px;"></div>

<div style="display: flex; align-items: center; gap: 10px;">
<div class="icon-box" style="margin-bottom: 0; width: 34px; height: 34px;">
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#09090b" stroke-width="2"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/></svg>
</div>
<div>
<span style="font-size: 10.5px; font-family: 'JetBrains Mono', monospace; color: #71717a; text-transform: uppercase;">Design & Docs</span>
<div style="font-weight: 700; font-size: 15px; color: #09090b;">Ardi H. & Bariq</div>
</div>
</div>

<div style="border-left: 1px solid #e4e4e7; height: 26px;"></div>

<div style="display: flex; align-items: center; gap: 10px;">
<div class="icon-box" style="margin-bottom: 0; width: 34px; height: 34px; background: #ecfdf5; border-color: #a7f3d0;">
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>
</div>
<div>
<span style="font-size: 10.5px; font-family: 'JetBrains Mono', monospace; color: #71717a; text-transform: uppercase;">Dosen Pembimbing</span>
<div style="font-weight: 700; font-size: 15px; color: #059669;">Khadijah, S.Kom., M.Kom.</div>
</div>
</div>
</div>

</div>

<!--
Note:
- Selamat pagi/siang bapak/ibu dosen dan rekan-rekan.
- Kami mempresentasikan KataKating: platform repositori naskah catatan praktikum mahasiswa.
- Seluruh arsitektur ditenagai teknologi edge computing modern, open source, dan bebas hambatan.
-->

---

<!-- 
header: 'KATAKATING // LATAR BELAKANG & SOLUSI'
-->

<div class="badge">01 // PROBLEM STATEMENT</div>
<h2>Mengapa Mahasiswa Membutuhkan KataKating?</h2>

<div class="grid-3" style="margin-top: 20px;">
  
<div class="card">
<div class="window-bar">
<span class="w-dot w-red"></span><span class="w-dot w-yellow"></span><span class="w-dot w-green"></span>
<span style="font-family: monospace; font-size: 10px; color: #a1a1aa; margin-left: auto;">issue_01.log</span>
</div>
<div class="icon-box">
<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#e11d48" stroke-width="2"><path d="M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.93a2 2 0 0 1-1.66-.9l-.82-1.2A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13c0 1.1.9 2 2 2Z"/><line x1="2" y1="2" x2="22" y2="22"/></svg>
</div>
<h3 style="font-size: 17.5px; margin-bottom: 6px;">Catatan Terfragmentasi</h3>
<p>Materi praktikum & panduan kating hilang di Google Drive pribadi atau grup WhatsApp tiap pergantian semester.</p>
</div>

<div class="card">
<div class="window-bar">
<span class="w-dot w-red"></span><span class="w-dot w-yellow"></span><span class="w-dot w-green"></span>
<span style="font-family: monospace; font-size: 10px; color: #a1a1aa; margin-left: auto;">issue_02.log</span>
</div>
<div class="icon-box">
<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#d97706" stroke-width="2"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/><line x1="9" y1="13" x2="15" y2="13"/><line x1="9" y1="17" x2="13" y2="17"/></svg>
</div>
<h3 style="font-size: 17.5px; margin-bottom: 6px;">Format Tidak Standar</h3>
<p>Campuran Word, PDF scan, dan tulisan tangan yang berat dibuka di smartphone serta sulit dilakukan pencarian.</p>
</div>

<div class="card card-highlight-green">
<div class="window-bar">
<span class="w-dot w-green"></span><span class="w-dot w-green"></span><span class="w-dot w-green"></span>
<span style="font-family: monospace; font-size: 10px; color: #059669; margin-left: auto;">solution.sh</span>
</div>
<div class="icon-box" style="background: #ecfdf5; border-color: #a7f3d0;">
<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
</div>
<h3 style="font-size: 17.5px; color: #059669; margin-bottom: 6px;">Solusi: KataKating</h3>
<p><strong style="color: #09090b;">Satu Repositori Bersama:</strong> Format markdown terstandar, ekstraksi instan, ramah kuota mahasiswa, dan bebas bloatware.</p>
</div>

</div>

<!--
Note:
- Masalah utama mahasiswa: transfer ilmu dari kating sering terputus antar angkatan.
- Solusi: KataKating menyediakan repositori terpusat dan terstandarisasi.
-->

---

<!-- 
header: 'KATAKATING // METODOLOGI'
-->

<div class="badge badge-blue">02 // METODE PENGEMBANGAN</div>
<h2>Pengembangan: Agile Iterative & Incremental</h2>

<div class="grid-3" style="margin-top: 18px;">

<div class="card">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
<span class="tag">SPRINT 01</span>
<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 11.5px; font-weight: 700; color: #059669; font-family: monospace;">
<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> DONE
</span>
</div>
<h3 style="font-size: 17.5px; margin-bottom: 6px;">Fondasi & UI Engine</h3>
<p>• Scaffold arsitektur Astro SSG<br>• Sistem desain monokromatik light/dark<br>• Markdown reader & search catalog</p>
</div>

<div class="card card-highlight-orange">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
<span class="tag" style="background: #fff7ed; color: #c2410c; border-color: #fed7aa;">SPRINT 02</span>
<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 11.5px; font-weight: 700; color: #ea580c; font-family: monospace;">
<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#ea580c" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> DONE
</span>
</div>
<h3 style="font-size: 17.5px; margin-bottom: 6px;">Edge Migration & Submit</h3>
<p>• Migrasi total ke Cloudflare Pages & D1<br>• Universal dropzone DOCX / PDF parser<br>• Sistem tiket antrean <code>KTK-XXXX</code></p>
</div>

<div class="card card-highlight-blue">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
<span class="tag" style="background: #f0f9ff; color: #0369a1; border-color: #bae6fd;">SPRINT 03</span>
<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 11.5px; font-weight: 700; color: #0284c7; font-family: monospace;">
<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#0284c7" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> DONE
</span>
</div>
<h3 style="font-size: 17.5px; margin-bottom: 6px;">Neural Audio & Graph</h3>
<p>• Pemutar suara Neural Audio (TTS)<br>• Visualisasi peta materi (Knowledge Graph)<br>• Skor audit Lighthouse 100/100</p>
</div>

</div>

<div class="banner-callout" style="margin-top: 18px; padding: 11px 16px; background: #ffffff; border: 1px dashed #d4d4d8; border-radius: 8px; font-size: 13.5px; color: #3f3f46; display: flex; align-items: center; gap: 12px; box-shadow: var(--shadow-sm);">
<div class="icon-box" style="margin-bottom: 0; width: 28px; height: 28px; background: #fff7ed; border-color: #fed7aa; flex-shrink: 0;">
<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#ea580c" stroke-width="2.5"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
</div>
<span><strong>Mengapa Menggunakan Agile?</strong> Memungkinkan tim melakukan <em>architectural pivot</em> (dari Vercel & Supabase ke Cloudflare) secara terkontrol tanpa menghentikan fitur yang telah berjalan.</span>
</div>

<!--
Note:
- Metodologi yang digunakan adalah Agile Iterative.
- Kami membaginya ke dalam 3 sprint utama.
- Pendekatan ini memungkinkan kami melakukan migrasi backend di Sprint 2 secara mulus.
-->

---

<!-- 
header: 'KATAKATING // ARSITEKTUR SISTEM'
-->

<div class="badge badge-orange">03 // EDGE-FIRST ARCHITECTURE</div>
<h2>Arsitektur Teknologi Berbasis Cloudflare Edge</h2>

<div class="grid-3" style="margin-top: 22px;">

<div class="card">
<div class="icon-box">
<svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="#ea580c" stroke-width="2"><path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/></svg>
</div>
<div style="font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #ea580c; font-weight: 700;">01 // FRONTEND SSG</div>
<h3 style="font-size: 17.5px; margin: 4px 0 8px;">Astro Engine</h3>
<p>Static Site Generation dengan <em>Zero JS by default</em>. Naskah disajikan sebagai HTML murni berkecepatan tinggi.</p>
</div>

<div class="card card-highlight-orange">
<div class="icon-box" style="background: #fff7ed; border-color: #fed7aa;">
<svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="#f38020" stroke-width="2"><path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/></svg>
</div>
<div style="font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #c2410c; font-weight: 700;">02 // EDGE RUNTIME</div>
<h3 style="font-size: 17.5px; margin: 4px 0 8px;">Cloudflare Pages</h3>
<p>API Functions berbasis V8 Isolates. Tanpa cold start, melayani endpoint di point-of-presence terdekat (Jakarta).</p>
</div>

<div class="card">
<div class="icon-box">
<svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="#0284c7" stroke-width="2"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.66 4.03 3 9 3s9-1.34 9-3V5"/><path d="M3 12c0 1.66 4.03 3 9 3s9-1.34 9-3"/></svg>
</div>
<div style="font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #0284c7; font-weight: 700;">03 // SERVERLESS DB</div>
<h3 style="font-size: 17.5px; margin: 4px 0 8px;">Cloudflare D1</h3>
<p>Serverless SQLite terdistribusi di edge. Latensi baca di bawah 15ms, optimal untuk pola konsumsi naskah akademik.</p>
</div>

</div>

<!--
Note:
- Sistem kami memanfaatkan stack modern Cloudflare.
- Astro untuk SSG murni, Cloudflare Pages untuk hosting & edge function, serta Cloudflare D1 untuk basis data SQLite.
-->

---

<!-- 
header: 'KATAKATING // PERUBAHAN ARSITEKTUR'
-->

<div class="badge badge-orange">04 // THE GREAT MIGRATION</div>
<h2>Evolusi: Dari Supabase & Vercel ke Cloudflare</h2>

<div class="grid-2" style="margin-top: 18px;">

<div class="card" style="border-color: #fecdd3; background: #fff5f5;">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
<span style="font-family: 'JetBrains Mono', monospace; font-size: 12px; color: #e11d48; font-weight: 700;">// ARSITEKTUR AWAL (LEGACY)</span>
<span class="tag" style="background: #ffe4e6; color: #be123c; border-color: #fecdd3;">Multi-Vendor</span>
</div>
<ul style="margin: 0; padding-left: 18px; font-size: 14.5px; color: #4b5563; line-height: 1.8;">
<li><strong>Frontend:</strong> Vercel Serverless Hosting</li>
<li><strong>Database:</strong> Supabase (PostgreSQL Region SG)</li>
<li>
<span style="display: inline-flex; align-items: center; gap: 5px; color: #e11d48; font-weight: 700;">
<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#e11d48" stroke-width="2.5"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
Kendala Teknis:
</span>
<br>— Database Supabase free tier <em>otomatis hibernasi</em>
<br>— Jeda tunda awal 5–8 detik saat dibuka kembali
<br>— Manajemen konfigurasi terpisah di 2 dashboard</li>
</ul>
</div>

<div class="card card-highlight-green">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
<span style="font-family: 'JetBrains Mono', monospace; font-size: 12px; color: #059669; font-weight: 700;">// ARSITEKTUR BARU (CURRENT)</span>
<span class="tag" style="background: #dcfce7; color: #15803d; border-color: #86efac;">Unified Edge</span>
</div>
<ul style="margin: 0; padding-left: 18px; font-size: 14.5px; color: #374151; line-height: 1.8;">
<li><strong>Hosting + API:</strong> Cloudflare Pages & Functions</li>
<li><strong>Database:</strong> Cloudflare D1 (Edge SQLite)</li>
<li>
<span style="display: inline-flex; align-items: center; gap: 5px; color: #059669; font-weight: 700;">
<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>
Keuntungan Nyata:
</span>
<br>— <strong style="color: #059669;">Zero Sleep:</strong> Selalu responsif 24/7 tanpa delay
<br>— <strong style="color: #059669;">Satu Ekosistem:</strong> Deploy terpadu via <code>npx wrangler</code>
<br>— <strong style="color: #059669;">Bebas Biaya:</strong> Bandwidth unlimited & tanpa kartu kredit</li>
</ul>
</div>

</div>

<!--
Note:
- Poin ini penting untuk dosen penguji: kami memindahkan seluruh backend dari Supabase dan Vercel ke Cloudflare.
- Alasan utamanya: Supabase gratisan sering hibernasi, sedangkan D1 selalu bangun dan tersinkronisasi di edge terdekat.
-->

---

<!-- 
header: 'KATAKATING // FITUR & ALUR SUBMIT'
-->

<div class="badge">05 // INGESTION PIPELINE</div>
<h2>Alur Pengajuan & Konversi Naskah Mahasiswa</h2>

<div class="grid-4" style="margin-top: 24px;">

<div class="card" style="text-align: center;">
<div class="icon-box" style="margin: 0 auto 10px;">
<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#ea580c" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
</div>
<div style="font-family: monospace; font-size: 11px; color: #ea580c; font-weight: 700;">STEP 01</div>
<h3 style="font-size: 15.5px; margin: 4px 0 6px;">Universal Dropzone</h3>
<p style="font-size: 12.5px;">Unggah berkas Word (.docx), PDF digital, TXT, atau Markdown.</p>
</div>

<div class="card" style="text-align: center;">
<div class="icon-box" style="margin: 0 auto 10px;">
<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#0284c7" stroke-width="2"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>
</div>
<div style="font-family: monospace; font-size: 11px; color: #0284c7; font-weight: 700;">STEP 02</div>
<h3 style="font-size: 15.5px; margin: 4px 0 6px;">Client Parser</h3>
<p style="font-size: 12.5px;">Diekstrak otomatis di browser via <code>mammoth.js</code> ke format Markdown.</p>
</div>

<div class="card" style="text-align: center;">
<div class="icon-box" style="margin: 0 auto 10px;">
<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2"><path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M13 5v2"/><path d="M13 17v2"/><path d="M13 11v2"/></svg>
</div>
<div style="font-family: monospace; font-size: 11px; color: #059669; font-weight: 700;">STEP 03</div>
<h3 style="font-size: 15.5px; margin: 4px 0 6px;">Generate Tiket</h3>
<p style="font-size: 12.5px;">Input identitas (NIM, Prodi). Penerbitan nomor tiket unik <code>KTK-XXXX</code>.</p>
</div>

<div class="card" style="text-align: center;">
<div class="icon-box" style="margin: 0 auto 10px;">
<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#7c3aed" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/></svg>
</div>
<div style="font-family: monospace; font-size: 11px; color: #7c3aed; font-weight: 700;">STEP 04</div>
<h3 style="font-size: 15.5px; margin: 4px 0 6px;">Staged Curation</h3>
<p style="font-size: 12.5px;">Masuk tabel <code>submissions</code> D1 untuk validasi kurasi sebelum tayang.</p>
</div>

</div>

<!--
Note:
- Alur submit sangat mudah: mahasiswa tidak perlu ketik ulang dari nol.
- Mereka cukup drag file Word laporan praktikum yang sudah ada.
- Mammoth.js mengekstrak teks Word menjadi Markdown di sisi browser.
- Data dikirim ke API Cloudflare D1 dan mahasiswa mendapat tiket pengajuan.
-->

---

<!-- 
header: 'KATAKATING // DEMONSTRASI'
-->

<div class="badge badge-green">06 // LIVE DEMONSTRATION</div>
<h2>Skenario Live Demo Aplikasi</h2>

<div class="grid-3" style="margin-top: 22px;">

<div class="card">
<div class="icon-box">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#09090b" stroke-width="2"><path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/></svg>
</div>
<h3 style="font-size: 17.5px; margin-bottom: 6px;">1. Pembaca Naskah & Audio</h3>
<p>Navigasi katalog monokromatik dan uji coba pemutar audio rangkuman praktikum (Neural TTS).</p>
</div>

<div class="card card-highlight-orange">
<div class="icon-box" style="background: #fff7ed; border-color: #fed7aa;">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ea580c" stroke-width="2"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/><line x1="12" y1="18" x2="12" y2="12"/><line x1="9" y1="15" x2="12" y2="12"/><line x1="15" y1="15" x2="12" y2="12"/></svg>
</div>
<h3 style="font-size: 17.5px; color: #ea580c; margin-bottom: 6px;">2. Pengajuan Dokumen</h3>
<p>Uji coba drag berkas .docx pada formulir <code>/upload</code> dan penerbitan tiket <code>KTK</code>.</p>
</div>

<div class="card card-highlight-blue">
<div class="icon-box" style="background: #f0f9ff; border-color: #bae6fd;">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0284c7" stroke-width="2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/></svg>
</div>
<h3 style="font-size: 17.5px; color: #0284c7; margin-bottom: 6px;">3. Knowledge Graph</h3>
<p>Eksplorasi peta visual interaktif keterkaitan materi praktikum pada menu <code>/graph</code>.</p>
</div>

</div>

<div class="demo-pill-link" style="text-align: center; margin-top: 34px;">
<span style="font-family: 'JetBrains Mono', monospace; font-size: 14px; background: #ffffff; padding: 10px 24px; border-radius: 6px; border: 1px solid #d4d4d8; box-shadow: var(--shadow-sm); display: inline-flex; align-items: center; gap: 8px;">
<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>
Akses Live Web: <a href="https://katakating.pages.dev" target="_blank" rel="noopener noreferrer" class="live-link">katakating.pages.dev <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.5"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="7 7 17 7 17 17"/></svg></a>
</span>
</div>

<!--
Note:
- Sekarang kami akan mendemokan langsung aplikasinya.
- Pertama: katalog bacaan & pemutar suara.
- Kedua: halaman upload untuk submit catatan.
- Ketiga: peta keterhubungan materi (Knowledge Graph).
-->

---

<!-- 
_class: lead
_paginate: false
-->

<div style="display: flex; flex-direction: column; height: 100%; justify-content: center; align-items: center; text-align: center;">

<div class="badge badge-green">KATAKATING // KESIMPULAN</div>

<h1 style="font-size: 46px; margin: 14px 0 10px; color: #09090b;">
Terpusat. Ringan. Edge-Native.
</h1>

<p class="hero-subtitle" style="font-size: 18.5px; color: #52525b; max-width: 680px; margin-bottom: 32px; line-height: 1.5;">
Menghilangkan friksi transfer ilmu akademik antar-mahasiswa dengan arsitektur edge modern berbiaya nol.
</p>

<div class="closing-qa-box" style="display: inline-flex; align-items: center; gap: 10px; padding: 12px 28px; background: #ffffff; border: 1px solid #d4d4d8; border-radius: 8px; box-shadow: var(--shadow-sm);">
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#09090b" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
<span style="font-size: 16px; font-weight: 700; color: #09090b;">Terima Kasih • Sesi Tanya Jawab (Q&A)</span>
</div>

</div>

<!--
Note:
- Demikian presentasi kami mengenai KataKating.
- Kami mengundang pertanyaan dan masukan dari bapak/ibu dosen serta rekan-rekan. Terima kasih!
-->

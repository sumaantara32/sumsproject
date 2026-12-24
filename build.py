"""Writes index.html from the content below. Edit prices here, then run: python3 build.py"""
import html, json

WA = '6282247436202'
P = lambda k: f'assets/p/{k}.webp'
T = lambda k: f'assets/t/{k}.webp'

PHOTO = [
    ('4 Jam', '900.000', ['Semua foto diedit, resolusi tinggi', 'Video slideshow', 'Dikirim lewat flashdisk']),
    ('6 Jam', '1.200.000', ['Semua foto diedit, resolusi tinggi', 'Video slideshow', 'Dikirim lewat flashdisk']),
    ('8 Jam', '1.500.000', ['Semua foto diedit, resolusi tinggi', 'Video slideshow', 'Album kolase 10 halaman (30–50 foto)', 'Flashdisk + Google Drive']),
]
VIDEO = [
    ('4 Jam', '1.200.000', ['Video sinematik 6–10 menit', 'Lagu pilihan sendiri', 'Instagram 1 menit atau IGTV 2–4 menit', 'Dikirim lewat flashdisk']),
    ('6 Jam', '1.500.000', ['Video sinematik 10–15 menit', 'Lagu pilihan sendiri', 'Instagram 1 menit atau IGTV 2–6 menit', 'Dikirim lewat flashdisk']),
    ('8 Jam', '2.000.000', ['Video sinematik 10+ menit sesuai permintaan', 'Lagu pilihan sendiri', 'Instagram 1 menit atau IGTV 2–8 menit', 'Dikirim lewat flashdisk']),
]
COMBO = [
    ('4 Jam', '1.900.000', ['Semua isi paket Foto 4 jam', 'Semua isi paket Video 4 jam', 'Lebih hemat dari pesan terpisah']),
    ('6 Jam', '2.450.000', ['Semua isi paket Foto 6 jam', 'Semua isi paket Video 6 jam', 'Lebih hemat dari pesan terpisah']),
    ('8 Jam', '3.150.000', ['Semua isi paket Foto 8 jam', 'Semua isi paket Video 8 jam', 'Lebih hemat dari pesan terpisah']),
]
FILMS = [('vzd5fHxFhcw', 'Upacara Pawiwahan — Andika & Mila'), ('l0dCrU6IO74', 'Mepandes Massal, Desa Samsam')]
FAQ = [
    ('Upacara apa saja yang didokumentasikan?', 'Pawiwahan, metatah (mepandes), tiga bulanan, ulang tahun dan acara keluarga lainnya.'),
    ('Apakah hanya melayani Tabanan?', 'Kami berbasis di Tabanan dan bisa datang ke daerah lain di Bali. Kirim lokasi acaranya untuk kami konfirmasi.'),
    ('Bagaimana hasil foto dan video dikirim?', 'Lewat flashdisk. Paket foto 8 jam juga lewat Google Drive.'),
    ('Bisa pilih lagu untuk video?', 'Bisa, paket video upacara menerima permintaan lagu.'),
    ('Bagaimana cara booking?', 'Isi form di bawah atau kirim pesan WhatsApp berisi tanggal, lokasi dan jenis upacara.'),
]
e = html.escape

def plans(items, kind, dark=None):
    out = []
    for i, (name, price, lines) in enumerate(items):
        lis = ''.join(f'<li>{e(x)}</li>' for x in lines)
        out.append(f'<article class="plan{" dark" if i == dark else ""}" style="animation-delay:{i*70}ms"><h3>{name}</h3><p class="price">Rp {price}</p><ul>{lis}</ul><a class="btn" href="#book" data-pick="{kind} — {name} (Rp {price})">Pilih</a></article>')
    return ''.join(out)

films = ''.join(f'<a class="film" data-reveal href="https://youtu.be/{v}" target="_blank" rel="noopener" data-yt="{v}"><div class="shot"><img src="assets/v/{v}.jpg" alt="" loading="lazy"></div><h3>{e(t)}</h3></a>' for v, t in FILMS)
faq = ''.join(f'<details data-reveal><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
options = ''.join(f'<option>{k} — {n} (Rp {p})</option>' for k, l in (('Foto upacara', PHOTO), ('Video upacara', VIDEO), ('Foto + video', COMBO)) for n, p, _ in l)

def reel(ids):
    a = ''.join(f'<img src="{T(k)}" alt="" loading="eager">' for k in ids)
    return a + a

slides = ''.join(f'<img src="{P(k)}" alt="" {"class=on" if i == 0 else "loading=lazy"}>' for i, k in enumerate(['091', '095', '093', '050', '030']))

ld = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Sums Project", "description": "Dokumentasi foto dan video upacara adat di Bali",
      "telephone": "+" + WA, "email": "sumsproject22@gmail.com", "foundingDate": "2017",
      "address": {"@type": "PostalAddress", "streetAddress": "Jl. Raya Pasut, Banjar Langan, Desa Belumbang, Kerambitan", "addressLocality": "Tabanan", "addressRegion": "Bali", "postalCode": "82161", "addressCountry": "ID"}}

page = f'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sums Project — Foto &amp; Video Upacara Adat Bali</title>
<meta name="description" content="Dokumentasi pawiwahan, metatah, tiga bulanan dan acara keluarga di Tabanan dan Bali. Lihat karya, film dan paket harga.">
<meta property="og:title" content="Sums Project — Foto &amp; Video Upacara Adat Bali">
<meta property="og:image" content="{P('095')}">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Jost:wght@300;400;500&display=swap">
<link rel="stylesheet" href="style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
<div id="loader" aria-hidden="true">Sums Project</div>
<header>
  <a class="logo" href="#top">Sums Project<small>Upacara Bali</small></a>
  <button id="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
  <nav aria-label="Utama"><a href="#stories">Karya</a><a href="#films">Film</a><a href="#packages">Paket</a><a href="#faq">Tanya</a><a href="#book">Booking</a></nav>
</header>
<main id="top">
<section class="hero">
  <div class="slides" aria-hidden="true">{slides}</div>
  <div class="in">
    <div><p class="eyebrow">Foto &amp; Video Upacara Adat · Bali</p>
    <h1><span class="line"><span>Setiap upacara,</span></span><span class="line"><span><em>abadi dalam cerita.</em></span></span></h1></div>
    <div class="side"><p>Pawiwahan, metatah, tiga bulanan dan acara keluarga, direkam dengan hormat pada setiap prosesinya.</p>
      <div class="btns"><a class="btn gold" href="#book">Cek tanggal</a><a class="btn" href="#stories">Lihat karya</a></div></div>
  </div>
  <button id="pause" aria-pressed="false">Jeda</button>
</section>

<section class="light intro">
  <div class="duo"><figure data-wipe><img src="{P('013')}" alt="Pengantin Bali saat upacara" loading="lazy"></figure><figure data-wipe data-speed="-0.08"><img src="{P('020')}" alt="Pasangan berbusana adat Bali" loading="lazy"></figure></div>
  <div data-reveal><p class="eyebrow">Sums Project · sejak 2017</p><h2>Harinya sekali. <em>Kenangannya selamanya.</em></h2>
  <p>Upacara Bali punya urutan, doa dan momen yang tidak bisa diulang. Dari persiapan sampai persembahyangan, kami rekam agar keluarga bisa melihatnya kembali.</p></div>
</section>

<section class="light" style="padding-top:0">
  <div class="services">
    <article class="svc" data-reveal><img src="{P('016')}" alt="Upacara pawiwahan" loading="lazy"><div><h3>Pawiwahan</h3><p>Upacara pernikahan adat, foto dan video.</p></div></article>
    <article class="svc" data-reveal><img src="{P('042')}" alt="Upacara metatah" loading="lazy"><div><h3>Metatah</h3><p>Mepandes keluarga maupun massal.</p></div></article>
    <article class="svc" data-reveal><img src="{P('083')}" alt="Upacara tiga bulanan" loading="lazy"><div><h3>Acara Keluarga</h3><p>Tiga bulanan, ulang tahun dan lainnya.</p></div></article>
  </div>
</section>

<section id="stories">
  <div class="head" data-reveal><div><p class="eyebrow">Portofolio</p><h2>Cerita <em>upacara</em></h2></div>
    <div class="filters" role="group" aria-label="Saring karya"><button data-f="all" aria-pressed="true">Semua</button><button data-f="pawiwahan" aria-pressed="false">Pawiwahan</button><button data-f="metatah" aria-pressed="false">Metatah</button><button data-f="keluarga" aria-pressed="false">Keluarga</button></div></div>
  <div class="grid" id="grid"></div>
</section>
<div class="reel" aria-hidden="true"><div class="row">{reel(['016','030','049','092','102','038','073','012'])}</div><div class="row rev">{reel(['026','041','081','094','105','047','070','087'])}</div></div>

<section id="films" style="background:var(--ink2)">
  <div class="head" data-reveal><div><p class="eyebrow">Videografi</p><h2>Film <em>upacara</em></h2></div><p>Suasana, gamelan dan doa dalam gambar bergerak.</p></div>
  <div class="films">{films}</div>
</section>

<section id="packages" class="light">
  <div class="head" data-reveal><div><p class="eyebrow">Paket</p><h2>Harga yang <em>jelas</em></h2></div><p>Pilih sesuai lama acara. Kebutuhan lain bisa kita bicarakan.</p></div>
  <div class="tabs" role="tablist"><button role="tab" id="t2" aria-controls="p2" aria-selected="true">Foto upacara</button><button role="tab" id="t3" aria-controls="p3" aria-selected="false">Video upacara</button><button role="tab" id="t4" aria-controls="p4" aria-selected="false">Foto + Video</button></div>
  <div class="plans" role="tabpanel" id="p2" aria-labelledby="t2">{plans(PHOTO, 'Foto upacara', 2)}</div>
  <div class="plans" role="tabpanel" id="p3" aria-labelledby="t3" hidden>{plans(VIDEO, 'Video upacara', 2)}</div>
  <div class="plans" role="tabpanel" id="p4" aria-labelledby="t4" hidden>{plans(COMBO, 'Foto + video', 2)}</div>
  <ul class="promise">
    <li data-reveal><b>H+1</b>10 foto pilihan sudah kamu terima, di paket dengan foto</li>
    <li data-reveal><b>3 hari</b>Video vertikal 1 menit untuk Instagram, di paket dengan video</li>
    <li data-reveal><b>14 hari</b>Semua file selesai, paling lambat</li>
  </ul>
</section>

<section>
  <div class="head" data-reveal><div><p class="eyebrow">Alur</p><h2>Dari chat sampai <em>kenangan</em></h2></div></div>
  <ol class="steps">
    <li data-reveal><h3>Hubungi kami</h3><p>Kirim tanggal, lokasi dan jenis upacara.</p></li>
    <li data-reveal><h3>Susun rencana</h3><p>Pilih paket dan bahas urutan acara serta momen penting keluarga.</p></li>
    <li data-reveal><h3>Hari upacara</h3><p>Jalani prosesinya dengan tenang. Kami mengikuti setiap momen.</p></li>
    <li data-reveal><h3>Serah hasil</h3><p>Kami edit, lalu serahkan foto dan video.</p></li>
  </ol>
</section>

<section id="faq" class="light"><div class="faq"><p class="eyebrow">Pertanyaan</p><h2 data-reveal style="margin-bottom:36px">Sering <em>ditanya</em></h2>{faq}</div></section>

<section id="book" class="book">
  <img class="bg" src="{P('093')}" alt="" loading="lazy">
  <div data-reveal><p class="eyebrow">Booking</p><h2>Tanggalmu <em>masih kosong?</em></h2><p style="margin-top:22px">Isi form ini, pesan WhatsApp langsung siap dikirim.</p></div>
  <form id="form">
    <label>Nama<input name="name" required autocomplete="name"></label>
    <label>Tanggal<input name="date" type="date" required></label>
    <label class="full">Paket<select name="package"><option>Belum tahu</option>{options}<option>Ulang tahun / acara keluarga</option><option>Lainnya</option></select></label>
    <label class="full">Lokasi<input name="location" placeholder="Banjar, desa atau tempat acara"></label>
    <label class="full">Pesan<textarea name="message" rows="3"></textarea></label>
    <div class="full"><button class="btn gold" type="submit">Kirim lewat WhatsApp</button></div>
    <p class="full" id="sent" role="status"></p>
  </form>
</section>
</main>
<footer>
  <div><p class="logo">Sums Project</p><p>Jl. Raya Pasut, Banjar Langan, Desa Belumbang,<br>Kerambitan, Tabanan, Bali 82161</p><a href="https://www.google.com/maps/search/?api=1&query=Jl.+Raya+Pasut+Belumbang+Kerambitan+Tabanan" target="_blank" rel="noopener">Buka di Google Maps ↗</a></div>
  <div><p class="eyebrow">Kontak</p><a href="https://wa.me/{WA}" target="_blank" rel="noopener">+62 822-4743-6202</a><br><a href="mailto:sumsproject22@gmail.com">sumsproject22@gmail.com</a></div>
  <div><p class="eyebrow">Ikuti</p><a href="https://www.instagram.com/sumsproject22/" target="_blank" rel="noopener">Instagram</a><br><a href="https://www.youtube.com/channel/UC5QJcCQH50vFJj5MzF7mt6w" target="_blank" rel="noopener">YouTube</a><br><a href="https://www.facebook.com/SUMs-Project-108082694124899/" target="_blank" rel="noopener">Facebook</a></div>
</footer>
<a id="wa" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Chat WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3a3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1.1 2.7s1.9 3 4.7 4.1c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.4-.2z"/></svg></a>
<dialog id="box" aria-labelledby="boxt">
  <div class="bar"><h3 id="boxt"></h3><span id="count"></span><button id="close" aria-label="Close">×</button></div>
  <div class="stage" id="stage"></div>
  <div class="thumbs" id="thumbs"></div>
</dialog>
<script src="data.js"></script>
<script src="app.js"></script>
</body>
</html>
'''
open('index.html', 'w').write(page)

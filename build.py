"""Writes index.html from the content below. Edit prices here, then run: python3 build.py"""
import html, json

WA = '6282247436202'
P = lambda k: f'assets/p/{k}.webp'
W = lambda k: f'assets/w/{k}.webp'  # lighter copy for large display
from PIL import Image
T = lambda k: f'assets/t/{k}.webp'

e = html.escape
SVG = """<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3a3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1.1 2.7s1.9 3 4.7 4.1c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.4-.2z"/></svg>"""

def en(text, attr='data-en'):
    """English version of an element; the Indonesian one is what the element contains."""
    return f' {attr}="{e(text)}"'

def tag(name, id_, en_, attrs=''):
    return f'<{name}{attrs}{en(en_)}>{id_}</{name}>'

# (id, english)
P_ALL = [('Semua foto diedit, resolusi tinggi', 'Every photo edited, in high resolution'), ('Video slideshow', 'Slideshow video'), ('Dikirim di flashdisk', 'Delivered on a flash drive')]
PHOTO = [
    ('4', '900.000', P_ALL),
    ('6', '1.200.000', P_ALL),
    ('8', '1.500.000', P_ALL[:2] + [('Album kolase 10 halaman, isi 30–50 foto', '10-page collage album with 30–50 photos'), ('Flashdisk dan Google Drive', 'Flash drive and Google Drive')]),
]
def video(mins_id, mins_en, igtv):
    return [(f'Video sinematik {mins_id}', f'Cinematic film, {mins_en}'), ('Lagunya boleh Anda pilih', 'You pick the music'),
            (f'Versi Instagram 1 menit atau IGTV {igtv} menit', f'1-minute Instagram cut or {igtv}-minute IGTV cut'), ('Dikirim di flashdisk', 'Delivered on a flash drive')]
VIDEO = [
    ('4', '1.200.000', video('6–10 menit', '6–10 minutes', '2–4')),
    ('6', '1.500.000', video('10–15 menit', '10–15 minutes', '2–6')),
    ('8', '2.000.000', video('10 menit lebih, sesuai permintaan', '10+ minutes if you like', '2–8')),
]
COMBO = [(h, price, [(f'Semua isi paket foto {h} jam', f'Everything in the {h}-hour photo package'), (f'Semua isi paket video {h} jam', f'Everything in the {h}-hour video package'),
                     (f'Hemat Rp{save} dibanding pesan terpisah', f'Rp {save} less than booking them separately')])
         for h, price, save in [('4', '1.900.000', '200.000'), ('6', '2.450.000', '250.000'), ('8', '3.150.000', '350.000')]]
KINDS = [('foto', 'Foto', 'Photo', PHOTO), ('video', 'Video', 'Video', VIDEO), ('combo', 'Foto + Video', 'Photo + Video', COMBO)]
FILMS = [('vzd5fHxFhcw', 'Pawiwahan', 'Pawiwahan'),
         ('l0dCrU6IO74', 'Metatah', 'Metatah')]
FAQ = [
    ('Sums Project itu apa?', 'What is Sums Project?',
     'Sums Project adalah jasa foto dan video upacara adat Bali yang berbasis di Kerambitan, Tabanan, sejak 2017. Kami meliput pawiwahan, metatah, tiga bulanan, dan acara keluarga.',
     'Sums Project is a photography and video service for Balinese ceremonies, based in Kerambitan, Tabanan, since 2017. We cover weddings (pawiwahan), tooth filing (metatah), three-month ceremonies and family events.'),
    ('Berapa harga foto dan video upacara di Tabanan?', 'How much does ceremony photography cost in Tabanan?',
     'Harganya terjangkau dan jelas sejak awal. Untuk 4 jam: paket foto Rp900.000, video Rp1.200.000, foto dan video Rp1.900.000. Ada juga pilihan 6 dan 8 jam.',
     'Prices are affordable and published up front. For 4 hours: photos Rp 900,000, video Rp 1,200,000, photos and video Rp 1,900,000. 6 and 8-hour packages are also available.'),
    ('Acara apa saja yang bisa diliput?', 'Which ceremonies do you cover?',
     'Pawiwahan, metatah atau mepandes, tiga bulanan, ulang tahun, dan acara keluarga lain. Kalau acaranya beda, tanyakan saja.',
     'Balinese weddings (pawiwahan), tooth filing (metatah), three-month ceremonies, birthdays and other family events. Planning something else? Just ask.'),
    ('Bisa datang ke luar Tabanan?', 'Do you travel outside Tabanan?',
     'Bisa. Kami berbasis di Tabanan, jadi kirim dulu lokasinya supaya bisa kami pastikan.', "Yes. We're based in Tabanan, so send us the location and we'll confirm."),
    ('Hasilnya dikirim lewat apa?', 'How do we get the photos and videos?',
     'Lewat flashdisk. Untuk paket foto 8 jam, kami kirim juga lewat Google Drive.', 'On a flash drive. The 8-hour photo package also comes through Google Drive.'),
    ('Boleh minta lagu untuk videonya?', 'Can we choose the music?',
     'Boleh. Sebutkan judulnya saat booking atau sebelum video diedit.', 'Of course. Tell us the song when you book, or any time before we edit.'),
    ('Bagaimana cara booking?', 'How do we book?',
     'Isi form di bawah, atau langsung kirim WhatsApp berisi tanggal, lokasi, dan jenis upacara.', 'Fill in the form below, or message us on WhatsApp with your date, location and type of ceremony.'),
]

def plans(key, kind_id, kind_en, items):
    out = []
    for i, (h, price, lines) in enumerate(items):
        lis = ''.join(tag('li', e(a), e(b)) for a, b in lines)
        out.append(f'<article class="plan{" dark" if i == 2 else ""}" style="animation-delay:{i*70}ms">' + (tag('span', 'Paling lengkap', 'Most complete', ' class="badge"') if i == 2 else '') + tag('h3', f'{h} jam', f'{h} hours')
                   + f'<p class="price"><small>Rp</small>{price}</p><ul>{lis}</ul>' + tag('a', 'Pilih paket ini', 'Choose this', f' class="btn" href="#book" data-pick="{key}-{h}"') + '</article>')
    return ''.join(out)

tabs = ''.join(tag('button', a, b, f' role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if k == "foto" else "false"}"') for k, a, b, _ in KINDS)
panels = ''.join(f'<div class="plans" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if k == "foto" else " hidden"}>{plans(k, a, b, items)}</div>' for k, a, b, items in KINDS)
options = ''.join(tag('option', f'{a} {h} jam (Rp {p})', f'{b}, {h} hours (Rp {p})', f' value="{k}-{h}"') for k, a, b, items in KINDS for h, p, _ in items)
films = ''.join(f'<a class="film" data-reveal href="https://youtu.be/{v}" target="_blank" rel="noopener" data-yt="{v}"><div class="shot"><img src="assets/v/{v}.jpg" alt="" loading="lazy"></div>{tag("h3", e(a), e(b))}</a>' for v, a, b in FILMS)
faq = ''.join('<details data-reveal>' + tag('summary', q, qe) + tag('p', a, ae) + '</details>' for q, qe, a, ae in FAQ)

def reel(ids):
    a = ''.join(f'<img src="{T(k)}" alt="" loading="eager">' for k in ids)
    return a + a

slides = ''.join(f'<img src="{W(k)}" alt="" {"class=on" if i == 0 else "loading=lazy"}>' for i, k in enumerate(['091', '095', '093', '050', '030']))

def photo(k, alt_id, alt_en):
    w, h = Image.open(W(k)).size
    return f'<img src="{W(k)}" width="{w}" height="{h}" alt="{alt_id}"{en(alt_en, "data-en-alt")} loading="lazy">'

def head_(eyebrow, eyebrow_en, h2, h2_en, lead=None, lead_en=None):
    p = tag('p', lead, lead_en) if lead else ''
    return f'<div class="head" data-reveal><div>{tag("p", eyebrow, eyebrow_en, " class=eyebrow")}{tag("h2", h2, h2_en)}</div>{p}</div>'

def service(k, alt_id, alt_en, t, te, d, de):
    return f'<article class="svc" data-reveal>{photo(k, alt_id, alt_en)}<div>{tag("h3", t, te)}{tag("p", d, de)}</div></article>'

def step(t, te, d, de):
    return f'<li data-reveal>{tag("h3", t, te)}{tag("p", d, de)}</li>'

def promise(b, be, t, te):
    return f'<li data-reveal>{tag("b", b, be)}{tag("span", t, te)}</li>'

def field(id_, en_, control, cls=''):
    return f'<label{cls}>{tag("span", id_, en_)}{control}</label>'

SITE = 'https://project.sumsstudio.id/'
TITLE = 'Sums Project | Foto &amp; Video Pawiwahan &amp; Metatah di Tabanan, Bali'
TITLE_EN = 'Sums Project | Balinese Wedding &amp; Ceremony Photography, Tabanan'
DESC = 'Foto dan video pawiwahan, metatah, tiga bulanan, dan acara keluarga. Berbasis di Tabanan, Bali.'
DESC_EN = 'Photography and video for Balinese weddings, tooth filing and family ceremonies. Based in Tabanan, Bali.'

biz = {"@type": "ProfessionalService", "@id": SITE + "#business", "name": "Sums Project", "url": SITE, "description": DESC,
       "slogan": "Foto dan video upacara adat di Bali", "image": SITE + "assets/og.jpg", "logo": SITE + "assets/icon.png",
       "telephone": "+" + WA, "email": "sumsproject22@gmail.com", "foundingDate": "2017", "priceRange": "Rp900.000 - Rp3.150.000",
       "address": {"@type": "PostalAddress", "streetAddress": "Jl. Raya Pasut, Banjar Langan, Desa Belumbang, Kerambitan", "addressLocality": "Tabanan", "addressRegion": "Bali", "postalCode": "82161", "addressCountry": "ID"},
       "areaServed": [{"@type": "AdministrativeArea", "name": "Tabanan"}, {"@type": "AdministrativeArea", "name": "Bali"}],
       "knowsAbout": ["Foto pawiwahan", "Video pawiwahan", "Foto metatah", "Foto tiga bulanan", "Balinese wedding photography", "Balinese ceremony videography"],
       "sameAs": ["https://www.instagram.com/sumsproject22/", "https://www.youtube.com/channel/UC5QJcCQH50vFJj5MzF7mt6w"],
       "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Paket foto dan video", "itemListElement": [
           {"@type": "Offer", "name": f"Paket {a} {h} jam", "price": p.replace(".", ""), "priceCurrency": "IDR"} for k, a, b, items in KINDS for h, p, _ in items]}}
ld = {"@context": "https://schema.org", "@graph": [biz,
      {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Sums Project", "inLanguage": "id", "publisher": {"@id": SITE + "#business"}},
      {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, qe, a, ae in FAQ]}]}

# Indonesian browsers get Indonesian, everyone else English. ?lang=id or ?lang=en overrides.
PICK = "var q=new URLSearchParams(location.search).get('lang'),n=(navigator.languages&&navigator.languages[0])||navigator.language||'';document.documentElement.lang=/^(id|in)\\b/i.test(q||n)?'id':'en';document.documentElement.classList.add('js')"

page = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title{en(html.unescape(TITLE_EN))}>{TITLE}</title>
<meta name="description" content="{DESC}"{en(DESC_EN, "data-en-content")}>
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="{SITE}assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{SITE}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sums Project">
<meta property="og:locale" content="id_ID">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}">
<link rel="icon" href="assets/icon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/icon.png">
<meta name="theme-color" content="#1a0d0d">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Jost:wght@300;400;500&display=swap">
<link rel="stylesheet" href="style.css">
<script>{PICK}</script>
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
<header>
  <a class="logo" href="#top">Sums Project{tag('small', 'Upacara Bali', 'Bali Ceremonies')}</a>
  <button id="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
  <nav aria-label="Menu">{tag('a', 'Karya', 'Work', ' href="#stories"')}{tag('a', 'Video', 'Films', ' href="#films"')}{tag('a', 'Paket', 'Packages', ' href="#packages"')}{tag('a', 'Tanya Jawab', 'FAQ', ' href="#faq"')}{tag('a', 'Booking', 'Book', ' href="#book"')}<img class="navbg" src="assets/p/042.webp" alt="" loading="lazy"><div class="navfoot"><a class="navwa" href="https://wa.me/{WA}" target="_blank" rel="noopener">{SVG}{tag('span', 'Chat WhatsApp', 'Message us')}</a><p><a href="https://www.instagram.com/sumsproject22/" target="_blank" rel="noopener">Instagram</a><a href="https://www.youtube.com/channel/UC5QJcCQH50vFJj5MzF7mt6w" target="_blank" rel="noopener">YouTube</a></p></div></nav>
</header>
<main id="top">
<section class="hero">
  <div class="slides" aria-hidden="true">{slides}</div>
  <div class="in">
    <div>{tag('p', 'Sums Project · Tabanan, Bali', 'Sums Project · Tabanan, Bali', ' class="eyebrow"')}
    <h1><span class="line">{tag('span', 'Foto dan video', 'Balinese ceremony')}</span><span class="line"><span><em{en('photography and film.')}>upacara adat di Bali.</em></span></span></h1></div>
    <div class="side">{tag('p', 'Kami memotret dan merekam pawiwahan, metatah, tiga bulanan, sampai acara keluarga. Berangkat dari Tabanan.', "We photograph and film Balinese weddings, tooth filings, baby ceremonies and family celebrations. We're based in Tabanan.")}
      <div class="btns">{tag('a', 'Cek tanggal', 'Check your date', ' class="btn gold" href="#book"')}{tag('a', 'Lihat foto-foto', 'See our work', ' class="btn" href="#stories"')}</div></div>
  </div>
  <button id="pause" aria-pressed="false">Jeda</button>
</section>

<section class="intro">
  <div class="ih" data-reveal>{tag('p', 'Sums Project, sejak 2017', 'Sums Project, since 2017', ' class="eyebrow"')}{tag('h2', 'Ada momen yang baru kelihatan <em>setelah fotonya jadi.</em>', 'Some moments <em>you only see in the photos.</em>')}<i class="rule" aria-hidden="true"></i></div>
  <div class="duo" data-reveal><figure>{photo('013', 'Pengantin Bali saat upacara', 'A Balinese bride and groom during the ceremony')}</figure><figure>{photo('020', 'Pasangan berbusana adat Bali', 'A couple in Balinese ceremonial dress')}</figure></div>
  <div class="it" data-reveal>{tag('p', 'Ibu yang membetulkan kamen anaknya. Bapak yang diam-diam terharu. Si kecil yang ketiduran sebelum gilirannya natab. Di hari upacara, keluarga terlalu sibuk untuk melihat semuanya. Di situlah kami bekerja.', 'A mother fixing her daughter\'s kamen. A father quietly tearing up. A little one asleep before the blessing reaches them. Families are far too busy on the day to see it all. That is where we come in.')}</div>
</section>

<section class="light">
  <div class="services">
    {service('016', 'Upacara pawiwahan', 'A wedding ceremony', 'Pawiwahan', 'Weddings', 'Dari berhias di rumah, persembahyangan, sampai foto bersama keluarga besar.', 'From getting dressed at home to the prayers and the big family photos.')}
    {service('042', 'Upacara metatah', 'A tooth filing ceremony', 'Metatah', 'Tooth Filing', 'Untuk satu keluarga maupun metatah massal di desa.', 'For one family, or a whole village doing mepandes together.')}
    {service('083', 'Upacara tiga bulanan', 'A three-month ceremony', 'Acara Keluarga', 'Family Days', 'Tiga bulanan, ulang tahun, dan hari lain yang sayang kalau cuma diingat.', 'Three-month ceremonies, birthdays and other days you will want to look back on.')}
  </div>
</section>

<section id="stories">
  <div class="head" data-reveal><div>{tag('p', 'Karya kami', 'Our work', ' class="eyebrow"')}{tag('h2', 'Dari rumah <em>ke rumah</em>', 'From one home <em>to the next</em>')}</div>
    <div class="filters" role="group" aria-label="Saring karya"{en('Filter our work', 'data-en-aria-label')}>{tag('button', 'Semua', 'All', ' data-f="all" aria-pressed="true"')}{tag('button', 'Pawiwahan', 'Weddings', ' data-f="pawiwahan" aria-pressed="false"')}{tag('button', 'Metatah', 'Tooth filing', ' data-f="metatah" aria-pressed="false"')}{tag('button', 'Keluarga', 'Family', ' data-f="keluarga" aria-pressed="false"')}</div></div>
  <div class="grid" id="grid"></div>
</section>
<div class="reel" aria-hidden="true"><div class="row">{reel(['016','030','049','092','102','038','073','012'])}</div><div class="row rev">{reel(['026','041','081','094','105','047','070','087'])}</div></div>

<section id="films" style="background:var(--ink2)">
  <div class="head" data-reveal><div>{tag('p', 'Video', 'Films', ' class="eyebrow"')}{tag('h2', 'Lihat <em>suasananya</em>', 'See it <em>moving</em>')}</div>{tag('a', 'Lihat video lainnya ↗', 'Watch more videos ↗', ' class="btn more" href="https://www.youtube.com/channel/UC5QJcCQH50vFJj5MzF7mt6w" target="_blank" rel="noopener"')}</div>
  <div class="films">{films}</div>
</section>

<section id="packages" class="light">
  {head_('Paket dan harga', 'Packages and prices', 'Pilih sesuai <em>durasi acara</em>', 'Priced by how long <em>you need us</em>', 'Belum yakin butuh berapa jam? Ceritakan susunan acaranya, nanti kami bantu hitung.', "Not sure how many hours? Tell us the running order and we'll help you work it out.")}
  <div class="tabs" role="tablist">{tabs}</div>
  {panels}
  <ul class="promise">
    {promise('H+1', 'Next day', '10 foto pilihan sudah bisa Anda lihat (paket dengan foto).', '10 favourite photos are in your hands (packages with photos).')}
    {promise('3 hari', '3 days', 'Video vertikal 1 menit siap diunggah (paket dengan video).', 'A 1-minute vertical video, ready to post (packages with video).')}
    {promise('14 hari', '14 days', 'Paling lambat, semua file sudah Anda terima.', 'At the very latest, you have all your files.')}
  </ul>
</section>

<section>
  {head_('Cara pesan', 'How it works', 'Gampang, <em>lewat WhatsApp</em>', 'It starts with <em>a message</em>')}
  <ol class="steps">
    {step('Kabari kami', 'Get in touch', 'Kirim tanggal, tempat, dan jenis upacaranya.', 'Send us the date, the place and the kind of ceremony.')}
    {step('Ngobrol dulu', 'Talk it through', 'Kita bahas susunan acara dan siapa saja yang wajib masuk foto.', 'We go over the running order and who absolutely has to be in the photos.')}
    {step('Hari upacara', 'On the day', 'Jalani saja seperti biasa. Tidak perlu repot berpose.', 'Carry on as you normally would. No need to pose.')}
    {step('Terima hasil', 'Your photos', 'Foto pilihan datang duluan, sisanya menyusul setelah diedit.', 'A few favourites arrive first. The rest follows once edited.')}
  </ol>
</section>

<section id="faq" class="light"><div class="faq"><div class="faq-side">{tag('p', 'Tanya jawab', 'FAQ', ' class="eyebrow"')}{tag('h2', 'Yang sering <em>ditanyakan</em>', 'Before <em>you ask</em>', ' data-reveal')}{tag('p', 'Belum ketemu jawabannya? Tanya langsung saja.', "Didn't find your answer? Just ask us.")}{tag('a', 'Chat WhatsApp', 'Message us', f' class="btn" href="https://wa.me/{WA}" target="_blank" rel="noopener"')}</div><div>{faq}</div></div></section>

<section id="book" class="book">
  <img class="bg" src="{P('093')}" alt="" loading="lazy">
  <div data-reveal><p class="eyebrow">Booking</p>{tag('h2', 'Sudah dapat <em>dewasa ayu?</em>', 'Got your <em>date?</em>')}{tag('p', 'Kirim tanggalnya, kami cek jadwal. Form ini langsung membuka WhatsApp dengan pesan yang sudah terisi.', "Send it over and we'll check our calendar. This form opens WhatsApp with your message already written.", ' style="margin-top:22px"')}</div>
  <form id="form">
    {field('Nama', 'Your name', '<input name="name" required autocomplete="name">')}
    {field('Tanggal', 'Date', '<input name="date" type="date" required>')}
    {field('Paket', 'Package', f'<select name="package">{tag("option", "Belum tahu", "Not sure yet", " value=none")}{options}{tag("option", "Lainnya", "Something else", " value=other")}</select>', ' class="full"')}
    {field('Lokasi', 'Location', f'<input name="location" placeholder="Banjar, desa, atau tempat acara"{en("Banjar, village or venue", "data-en-placeholder")}>', ' class="full"')}
    {field('Pesan', 'Message', '<textarea name="message" rows="3"></textarea>', ' class="full"')}
    <div class="full"><button class="btn" type="submit">{SVG}{tag('span', 'Kirim lewat WhatsApp', 'Send on WhatsApp')}</button></div>
    <p class="full" id="sent" role="status"></p>
  </form>
</section>
</main>
<footer>
  <div><p class="logo">Sums Project</p><p>Jl. Raya Pasut, Banjar Langan, Desa Belumbang,<br>Kerambitan, Tabanan, Bali 82161</p>{tag('a', 'Buka di Google Maps ↗', 'Open in Google Maps ↗', ' href="https://www.google.com/maps/search/?api=1&query=Jl.+Raya+Pasut+Belumbang+Kerambitan+Tabanan" target="_blank" rel="noopener"')}</div>
  <div>{tag('p', 'Kontak', 'Contact', ' class="eyebrow"')}<a href="https://wa.me/{WA}" target="_blank" rel="noopener">+62 822-4743-6202</a><br><a href="mailto:sumsproject22@gmail.com">sumsproject22@gmail.com</a></div>
  <div>{tag('p', 'Ikuti kami', 'Follow us', ' class="eyebrow"')}<a href="https://www.instagram.com/sumsproject22/" target="_blank" rel="noopener">Instagram</a><br><a href="https://www.youtube.com/channel/UC5QJcCQH50vFJj5MzF7mt6w" target="_blank" rel="noopener">YouTube</a><br><a href="https://www.facebook.com/SUMs-Project-108082694124899/" target="_blank" rel="noopener">Facebook</a></div>
</footer>
<a id="wa" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Chat WhatsApp">{SVG}</a>
<dialog id="box" aria-labelledby="boxt">
  <div class="bar"><h3 id="boxt"></h3><span id="count"></span><button id="close" aria-label="Tutup"{en('Close', 'data-en-aria-label')}>×</button></div>
  <div class="stage" id="stage"></div>
  <div class="thumbs" id="thumbs"></div>
</dialog>
<script src="data.js"></script>
<script src="app.js"></script>
</body>
</html>
"""
# version the files in their links, so a phone never pairs a new page with an old cached stylesheet
import hashlib
for f in ('style.css', 'data.js', 'app.js'):
    page = page.replace(f'="{f}"', f'="{f}?v={hashlib.md5(open(f, "rb").read()).hexdigest()[:8]}"')
open('index.html', 'w').write(page)

# files for search engines and AI assistants
AI = ['OAI-SearchBot', 'ChatGPT-User', 'GPTBot', 'Claude-SearchBot', 'Claude-User', 'ClaudeBot', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Bingbot']
open('robots.txt', 'w').write(''.join(f'User-agent: {b}\nAllow: /\n\n' for b in AI) + f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
open('sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE}</loc><lastmod>{__import__("datetime").date.today()}</lastmod></url>\n</urlset>\n')
prices = '\n'.join(f'- {a} {h} jam / {b} {h} hours: Rp{p}' for k, a, b, items in KINDS for h, p, _ in items)
qa = '\n\n'.join(f'### {q}\n{a}\n\n### {qe}\n{ae}' for q, qe, a, ae in FAQ)
open('llms.txt', 'w').write(f"""# Sums Project

> {DESC} {DESC_EN}

- Website: {SITE}
- WhatsApp: +{WA}
- Email: sumsproject22@gmail.com
- Instagram: https://www.instagram.com/sumsproject22/
- Alamat / Address: Jl. Raya Pasut, Banjar Langan, Desa Belumbang, Kerambitan, Tabanan, Bali 82161
- Sejak / Since: 2017

## Halaman / Pages
- [Website]({SITE}): paket, harga, dan karya / packages, prices and work
- [Paket dan harga / Packages]({SITE}#packages)
- [Karya / Work]({SITE}#stories)
- [Booking]({SITE}#book)
- [WhatsApp](https://wa.me/{WA})
- [Instagram](https://www.instagram.com/sumsproject22/)

## Harga / Prices
{prices}

## Tanya jawab / FAQ

{qa}
""")

(() => {
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const img = (dir, k) => window.IMG ? IMG[k] : `assets/${dir}/${k}.webp`;

/* language: the page is written in Indonesian, swap in English when picked */
const EN = document.documentElement.lang === 'en';
const L = (id, en) => EN ? en : id;
if (EN) {
  $$('[data-en]').forEach(el => el.innerHTML = el.dataset.en);
  for (const at of ['alt', 'placeholder', 'aria-label', 'content']) $$(`[data-en-${at}]`).forEach(el => el.setAttribute(at, el.getAttribute(`data-en-${at}`)));
}

/* loader + header + menu */
const done = () => $('#loader').classList.add('done');
addEventListener('load', () => setTimeout(done, 500));
const header = $('header'), burger = $('#burger');
const menu = open => { document.body.classList.toggle('menu', open); burger.setAttribute('aria-expanded', open); };
burger.onclick = () => menu(!document.body.classList.contains('menu'));
$$('nav a').forEach(a => a.onclick = () => menu(false));
addEventListener('keydown', e => e.key === 'Escape' && menu(false));

/* hero slideshow */
const slides = $$('.slides img'), pause = $('#pause');
let cur = 0, playing = !still;
const label = () => { pause.textContent = playing ? L('Jeda', 'Pause') : L('Putar', 'Play'); pause.setAttribute('aria-pressed', !playing); };
pause.onclick = () => { playing = !playing; label(); };
label();
setInterval(() => {
  if (!playing || document.hidden) return;
  slides[cur].classList.remove('on');
  cur = (cur + 1) % slides.length;
  slides[cur].classList.add('on');
}, 5000);

/* story grid */
const grid = $('#grid');
STORIES.forEach((s, i) => {
  const [w, h] = DIM[s.cover];
  const b = document.createElement('button');
  b.className = 'story'; b.dataset.cat = s.cat; b.setAttribute('data-reveal', '');
  b.innerHTML = `<img src="${img('t', s.cover)}" width="${w}" height="${h}" alt="" loading="lazy"><span><small></small><b></b></span>`;
  $('b', b).textContent = L(s.title, s.titleEn);
  $('small', b).textContent = `${s.loc} · ${s.photos.length} ${L('foto', 'photos')}`;
  b.onclick = () => openStory(i);
  grid.append(b);
});
$$('.filters button').forEach(f => f.onclick = () => {
  $$('.filters button').forEach(x => x.setAttribute('aria-pressed', x === f));
  $$('.story').forEach(s => { s.hidden = f.dataset.f !== 'all' && s.dataset.cat !== f.dataset.f; s.classList.add('in'); });
});

/* viewer for photos and films */
const box = $('#box'), stage = $('#stage'), thumbs = $('#thumbs');
let story, n = 0;
function show(i) {
  n = (i + story.photos.length) % story.photos.length;
  stage.innerHTML = `<img src="${img('p', story.photos[n])}" alt=""><button class="arrow l" aria-label="${L('Sebelumnya', 'Previous')}">‹</button><button class="arrow r" aria-label="${L('Berikutnya', 'Next')}">›</button>`;
  $('.l', stage).onclick = () => show(n - 1);
  $('.r', stage).onclick = () => show(n + 1);
  $('img', stage).alt = `${L(story.title, story.titleEn)}, ${L('foto', 'photo')} ${n + 1}`;
  $('#count').textContent = `${n + 1} / ${story.photos.length}`;
  $$('button', thumbs).forEach((t, k) => { t.setAttribute('aria-current', k === n); if (k === n) t.scrollIntoView({ block: 'nearest', inline: 'center' }); });
}
function openStory(i) {
  story = STORIES[i];
  $('#boxt').textContent = L(story.title, story.titleEn);
  thumbs.innerHTML = story.photos.map((k, j) => `<button aria-label="${L('Foto', 'Photo')} ${j + 1}"><img src="${img('t', k)}" alt="" loading="lazy"></button>`).join('');
  $$('button', thumbs).forEach((t, j) => t.onclick = () => show(j));
  box.showModal(); show(0);
}
$('#close').onclick = () => box.close();
box.addEventListener('close', () => { stage.innerHTML = ''; thumbs.innerHTML = ''; story = null; });
box.addEventListener('keydown', e => { if (!story) return; if (e.key === 'ArrowLeft') show(n - 1); if (e.key === 'ArrowRight') show(n + 1); });
let x0 = null;
stage.addEventListener('pointerdown', e => x0 = e.clientX);
stage.addEventListener('pointerup', e => { if (story && x0 !== null && Math.abs(e.clientX - x0) > 50) show(n + (e.clientX < x0 ? 1 : -1)); x0 = null; });

/* films play in place on the live site; elsewhere the link opens YouTube */
if (/github\.io$/.test(location.hostname)) $$('[data-yt]').forEach(a => a.onclick = e => {
  e.preventDefault();
  $('#boxt').textContent = a.textContent; $('#count').textContent = '';
  stage.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${a.dataset.yt}?autoplay=1" allow="autoplay; fullscreen; encrypted-media" allowfullscreen title="Film"></iframe>`;
  box.showModal();
});

/* package tabs */
const tabs = $$('[role=tab]');
tabs.forEach(t => t.onclick = () => tabs.forEach(x => {
  x.setAttribute('aria-selected', x === t);
  document.getElementById(x.getAttribute('aria-controls')).hidden = x !== t;
}));
const form = $('#form');
$$('[data-pick]').forEach(a => a.addEventListener('click', () => { form.elements.package.value = a.dataset.pick; }));

/* booking via WhatsApp */
form.onsubmit = e => {
  e.preventDefault();
  const f = Object.fromEntries(new FormData(form));
  const pack = form.elements.package.selectedOptions[0].textContent;
  const text = `${L('Halo', 'Hi')} Sums Project!\n${L('Nama', 'Name')}: ${f.name}\n${L('Tanggal', 'Date')}: ${f.date}\n${L('Paket', 'Package')}: ${pack}\n${L('Lokasi', 'Location')}: ${f.location || '-'}\n${f.message || ''}`;
  const url = `https://wa.me/6282247436202?text=${encodeURIComponent(text)}`;
  const s = $('#sent');
  s.innerHTML = `${L('Membuka WhatsApp. Kalau tidak terbuka,', 'Opening WhatsApp. If nothing happens,')} <a target="_blank" rel="noopener"><u>${L('ketuk di sini', 'tap here')}</u></a>.`;
  $('a', s).href = url;
  window.open(url, '_blank', 'noopener');
};

/* scroll reveal + parallax */
const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px' });
$$('[data-reveal]').forEach(el => io.observe(el));
/* wipe images are clipped to nothing, so watch their parent instead */
const wipe = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { $$('[data-wipe]', en.target).forEach(el => el.classList.add('in')); wipe.unobserve(en.target); } }));
$$('[data-wipe]').forEach(el => wipe.observe(el.parentElement));
const layers = $$('[data-speed]');
function onScroll() {
  header.classList.toggle('solid', scrollY > 40);
  if (still) return;
  layers.forEach(el => { const r = el.getBoundingClientRect(); el.style.translate = `0 ${(r.top + r.height / 2 - innerHeight / 2) * el.dataset.speed}px`; });
}
addEventListener('scroll', onScroll, { passive: true });
onScroll();
})();

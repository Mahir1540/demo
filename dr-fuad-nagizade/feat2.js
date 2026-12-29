/* clips with captions, tabs, pain check, smile preview, brushing timer, questionnaire, questions */
const CAP = {
  implant: [[0, 'Dişin yeri boş qalıb', 'Зуба нет, место пустое'], [2, 'Titan implant yerinə qoyulur', 'Ставят титановый имплант'], [5, 'Sümüklə birləşir', 'Он срастается с костью'], [7.2, 'Üstünə dayaq bağlanır', 'Сверху крепят опору'], [9, 'Tac taxılır, diş hazırdır', 'Надевают коронку, зуб готов']],
  elayner: [[0, 'Dişlər əyridir', 'Зубы кривые'], [1.4, 'Hər qapaq bir az irəli aparır', 'Каждая капа немного сдвигает'], [6.5, 'Aralıqlar düzəlir', 'Промежутки выравниваются'], [10, 'Dişlər yerindədir', 'Зубы на своих местах']],
  kanal: [[0, 'Dişin içi iltihablanıb', 'Внутри зуба воспаление'], [2, 'Kanal təmizlənir', 'Канал очищают'], [6, 'Boşluq doldurulur', 'Полость заполняют'], [9, 'Tac dişi qoruyur', 'Коронка защищает зуб']],
  hazir: [[0, 'Dişlər skan olunur', 'Зубы сканируют'], [3.6, 'Model 3D printerdə çıxır', 'Модель печатают на 3D-принтере'], [7.6, 'Şəffaf qapaq hazırdır', 'Прозрачная капа готова']], steril: [[0, 'Alətlər ayrıca paketlənir', 'Инструменты упаковывают отдельно'], [3.6, 'Material hər pasiyentə yeni açılır', 'Материалы открывают новые'], [7.6, 'Həkim qoruyucu ekranla işləyir', 'Врач работает в защитном экране']], kabinet: [[0, 'Müalicə işığı', 'Лампа'], [3.2, 'Anesteziya və nəzarət monitoru', 'Анестезия и монитор'], [6.7, 'Təlim sertifikatları', 'Сертификаты'], [10.2, 'Qəhvə guşəsi', 'Кофейный уголок']]
};
document.addEventListener('DOMContentLoaded', () => {
  const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  $$('.clp').forEach(c => {
    const v = $('video', c), b = $('.pp2', c), k = c.dataset.clip; let held = calm;
    const cap = () => { const x = [...CAP[k]].reverse().find(z => v.currentTime >= z[0]) || CAP[k][0], s = L(x[1], x[2]), e = $('.cc', c); if (e.textContent !== s) e.textContent = s; $('.pg2 b', c).style.width = (v.duration ? v.currentTime / v.duration * 100 : 0) + '%' };
    v.ontimeupdate = cap; onLang.push(cap); cap();
    v.onplay = () => c.classList.add('on'); v.onpause = () => c.classList.remove('on');
    b.onclick = () => { if (v.paused) { held = false; v.play().catch(() => { }) } else { held = true; v.pause() } };
    new IntersectionObserver(e => { if (e[0].isIntersecting) { if (!held) v.play().catch(() => { }) } else v.pause() }, { threshold: .6 }).observe(v);
  });
  $$('.tbs').forEach(g => { const B = [...$('.ch', g).children], T = [...g.children].filter(x => x.classList.contains('tb')); B.forEach((b, i) => b.onclick = () => B.forEach((z, j) => { z.setAttribute('aria-pressed', i === j); T[j].hidden = i !== j })) });
});
/* ---- questions ---- */
P.suallar = () => {
  let c = ''; const q = $('#sq'), D = $$('#sl details'), n = s => s.toLocaleLowerCase('az').replace(/[əğıöüçş]/g, x => ({ 'ə': 'e', 'ğ': 'g', 'ı': 'i', 'ö': 'o', 'ü': 'u', 'ç': 'c', 'ş': 's' }[x])).replace(/i̇/g, 'i');
  const u = () => { const w = n(q.value).split(/\s+/).filter(x => x.length > 1); let k = 0; D.forEach(d => { const s = n(d.textContent + ' ' + $$('[data-ru]', d).map(e => (e.dataset.az || '') + ' ' + e.dataset.ru).join(' ')), ok = (!c || d.dataset.c === c) && w.every(x => s.includes(x.length > 5 ? x.slice(0, 5) : x)); d.hidden = !ok; if (ok) k++ }); $('#s0').hidden = !!k };
  q.oninput = u; $$('#sc button').forEach(b => b.onclick = () => { c = b.dataset.c; press($('#sc'), b); u() });
  $('#sw').onclick = () => openWa(L('Salam, Fuad həkim! Sualım var: ', 'Здравствуйте, доктор Фуад! Вопрос: ') + q.value);
};
/* ---- pain check ---- */
P.agri = () => {
  const Q = [
    ['Nə narahat edir?', 'Что беспокоит?', [['Diş ağrısı', 'Зубная боль', 2], ['Şişkinlik', 'Отёк', 3], ['Diş sınıb və ya zərbə alıb', 'Зуб сломан или удар', 3], ['Diş əti qanayır', 'Кровоточит десна', 1], ['Soyuq və şirindən sızıltı', 'Реакция на холодное и сладкое', 1]]],
    ['Ağrı nə qədər güclüdür?', 'Насколько сильная боль?', [['Yoxdur', 'Нет', 0], ['Zəif', 'Слабая', 1], ['Orta, işləməyə mane olur', 'Средняя, мешает работать', 2], ['Çox güclü, yatmağa qoymur', 'Очень сильная, не даёт спать', 4]]],
    ['Nə vaxtdan?', 'Как давно?', [['Bu gün başlayıb', 'Началось сегодня', 1], ['Bir neçə gün', 'Несколько дней', 2], ['Bir həftədən çox', 'Больше недели', 1], ['Gah olur, gah keçir', 'То есть, то нет', 1]]],
    ['Bunlardan biri var?', 'Есть что-то из этого?', [['Nəfəs almaq və ya udmaq çətindir', 'Трудно дышать или глотать', 99], ['Qan 30 dəqiqədən çox dayanmır', 'Кровь не останавливается более 30 минут', 99], ['Hərarət və ya üzdə şişkinlik', 'Температура или отёк лица', 9], ['Ağız çətin açılır', 'Трудно открыть рот', 9], ['Heç biri', 'Ничего', 0]]]];
  const RS = [
    ['red', 'Dərhal 103-ə zəng edin', 'Сразу звоните 103', 'Bu əlamətlər təcili yardım tələb edir. Saytda vaxt seçib gözləməyin.', 'Эти признаки требуют скорой помощи. Не ждите записи.', []],
    ['or', 'Bu gün həkimə görünün', 'Покажитесь врачу сегодня', 'Gözləmək iltihabı artıra bilər. Əvvəlcə zəng edin, vaxtı dəqiqləşdirin.', 'Ожидание может усилить воспаление. Сначала позвоните.', [['Üzünüzə kənardan soyuq qoyun, fasilə ilə', 'Холод снаружи, с перерывами'], ['Ağrıyan yerə isti qoymayın', 'Не грейте больное место'], ['Dişin üstünə həb qoymayın', 'Не кладите таблетку на зуб'], ['Özbaşına antibiotik başlamayın', 'Не начинайте антибиотик сами']]],
    ['ye', 'Bu həftə gəlin', 'Приходите на этой неделе', 'Təcili görünmür, amma səbəb öz-özünə keçmir.', 'Не выглядит срочным, но причина сама не пройдёт.', [['Digər tərəflə çeynəyin', 'Жуйте другой стороной'], ['Çox isti, soyuq və şirindən qaçın', 'Избегайте горячего, холодного и сладкого'], ['Yumşaq fırça ilə təmizləməyə davam edin', 'Продолжайте чистить мягкой щёткой']]],
    ['gr', 'Planlı müayinə kifayətdir', 'Достаточно планового осмотра', 'Rahat vaxtda yazılın. Ağrı artsa, yenidən yoxlayın.', 'Запишитесь на удобное время. Если станет хуже, проверьте снова.', [['Gündə 2 dəfə, 2 dəqiqə fırçalayın', 'Чистите 2 раза в день по 2 минуты'], ['Diş ipi işlədin', 'Используйте зубную нить']]]];
  let i = 0, A = [];
  const u = () => {
    const b = $('#agq'); $$('#agp i').forEach((e, j) => e.classList.toggle('on', j <= i));
    if (i < 4) {
      b.innerHTML = `<div class="st"><h2 style="font-size:27px" tabindex="-1">${L(Q[i][0], Q[i][1])}</h2><div class="agb">${Q[i][2].map((o, j) => `<button type="button" data-j="${j}">${L(o[0], o[1])}</button>`).join('')}</div>${i ? `<button type="button" class="lk" id="agk" style="justify-self:start;padding-left:0">${L('Geri', 'Назад')}</button>` : ''}</div>`;
      $$('.agb button', b).forEach(x => x.onclick = () => { A[i] = +x.dataset.j; i++; u() }); if ($('#agk')) $('#agk').onclick = () => { i--; u() }; return
    }
    const S = A.reduce((s, a, j) => s + Q[j][2][a][2], 0), r = RS[S >= 90 ? 0 : S >= 7 ? 1 : S >= 4 ? 2 : 3], red = r[0] === 'red';
    b.innerHTML = `<div class="agr ${r[0]}" role="status"><h2>${L(r[1], r[2])}</h2><p>${L(r[3], r[4])}</p></div>${r[5].length ? `<div class="box" style="margin-top:16px"><h3>${L('Həkimə qədər', 'До врача')}</h3><ul class="ul y one">${r[5].map(x => `<li>${L(x[0], x[1])}</li>`).join('')}</ul></div>` : ''}<div class="bs" style="margin-top:18px">${red ? `<a class="b" href="tel:103">${L('103-ə zəng et', 'Позвонить 103')}</a>` : `<a class="b" href="${r[0] === 'or' ? 'tel:+' + PHONE : R0 + 'qebul/?x=agri'}">${r[0] === 'or' ? L('Zəng et', 'Позвонить') : L('Qəbula yazıl', 'Записаться')}</a><button type="button" class="b l" id="agw">${L('Cavabları həkimə göndər', 'Отправить ответы врачу')}</button>`}<button type="button" class="b l" id="agn">${L('Yenidən', 'Заново')}</button></div>`;
    if ($('#agw')) $('#agw').onclick = () => openWa(L('Salam, Fuad həkim! Ağrı yoxlamasının cavabları:', 'Здравствуйте, доктор Фуад! Ответы проверки боли:') + '\n' + Q.map((q, j) => L(q[0], q[1]) + ' ' + L(q[2][A[j]][0], q[2][A[j]][1])).join('\n'));
    $('#agn').onclick = () => { i = 0; A = []; u() }
  };
  onLang.push(u); u();
};
/* ---- smile preview: runs on the phone, nothing is uploaded ---- */
P.gulus = () => {
  const cv = $('#gc'), x = cv.getContext('2d', { willReadFrequently: true }); let src, p = null, before = false;
  /* colour of the touched tooth: only similar pixels get lighter, lips and skin stay */
  const tone = () => { const c = x.getImageData(Math.max(0, p.x - 3 | 0), Math.max(0, p.y - 3 | 0), 7, 7).data, m = [0, 0, 0]; for (let i = 0; i < c.length; i += 4)for (let j = 0; j < 3; j++)m[j] += c[i + j] / 49; const M = Math.max(...m) || 1; return { l: m[0] * .3 + m[1] * .59 + m[2] * .11, r: (m[0] - m[1]) / M, s: (M - Math.min(...m)) / M } };
  const draw = () => {
    if (!src) return; x.putImageData(src, 0, 0); if (!p) { x.fillStyle = 'rgba(13,36,48,.55)'; x.fillRect(0, 0, cv.width, cv.height); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = '700 ' + cv.width / 16 + 'px Onest,sans-serif'; x.fillText(L('Dişlərə toxunun', 'Нажмите на зубы'), cv.width / 2, cv.height / 2); return }
    if (before) return;
    const rx = cv.width * $('#gs').value / 100, ry = rx * .34, k = $('#gw').value / 100, X = Math.max(0, p.x - rx | 0), Y = Math.max(0, p.y - ry | 0), W = Math.min(cv.width - X, 2 * rx | 0), H = Math.min(cv.height - Y, 2 * ry | 0); if (W < 4 || H < 4) return;
    const q = tone(), d = x.getImageData(X, Y, W, H), a = d.data, M = new Float32Array(W * H), S = [Math.min(H - 1, p.y - Y | 0) * W + Math.min(W - 1, p.x - X | 0)], seen = new Uint8Array(W * H);
    const fit = n => { const o = n * 4, r = a[o], g = a[o + 1], b = a[o + 2], mx = Math.max(r, g, b) || 1, e = Math.hypot((X + n % W - p.x) / rx, (Y + (n / W | 0) - p.y) / ry); return e < 1 && r * .3 + g * .59 + b * .11 > q.l * .6 && (r - g) / mx < q.r + .07 && (mx - Math.min(r, g, b)) / mx < q.s + .22 };
    while (S.length) { const n = S.pop(); if (seen[n]) continue; seen[n] = 1; if (!fit(n)) continue; M[n] = 1; const c = n % W; if (c) S.push(n - 1); if (c < W - 1) S.push(n + 1); if (n >= W) S.push(n - W); if (n < W * (H - 1)) S.push(n + W) }
    const R1 = Math.max(1, Math.round(cv.width / 600));
    for (let j = 0; j < H; j++)for (let i = 0; i < W; i++) {
      let m = 0, c = 0; for (let v = -R1; v <= R1; v++)for (let h = -R1; h <= R1; h++) { const Y1 = j + v, X1 = i + h; if (Y1 >= 0 && Y1 < H && X1 >= 0 && X1 < W) { m += M[Y1 * W + X1]; c++ } }
      const w = m / c * k; if (!w) continue; const o = (j * W + i) * 4, l = a[o] * .3 + a[o + 1] * .59 + a[o + 2] * .11, t = Math.min(248, l + (250 - l) * .42);
      a[o] += (t - a[o]) * w; a[o + 1] += (t * .99 - a[o + 1]) * w; a[o + 2] += (t * .955 - a[o + 2]) * w
    }
    x.putImageData(d, X, Y)
  };
  const load = f => { if (!f) return; const i = new Image(), url = URL.createObjectURL(f); i.onload = () => { const k = Math.min(1, 1000 / Math.max(i.width, i.height)); cv.width = i.width * k; cv.height = i.height * k; x.drawImage(i, 0, 0, cv.width, cv.height); src = x.getImageData(0, 0, cv.width, cv.height); p = null; $('#g0').hidden = true; $('#g1').hidden = false; $('#g2').classList.add('on'); draw(); URL.revokeObjectURL(url) }; i.onerror = () => toast(L('Bu fayl şəkil deyil', 'Это не изображение')); i.src = url };
  $('#gf').onchange = $('#gf2').onchange = e => load(e.target.files[0]);
  cv.onclick = e => { const r = cv.getBoundingClientRect(); p = { x: (e.clientX - r.left) / r.width * cv.width, y: (e.clientY - r.top) / r.height * cv.height }; x.putImageData(src, 0, 0); if (tone().r > .16) toast(L('Dişin üstünə toxunun', 'Нажмите точно на зуб')); draw() };
  $('#gs').oninput = $('#gw').oninput = draw;
  $('#gb').onclick = e => { before = !before; $('#gb').textContent = before ? L('Sonrakını göstər', 'Показать после') : L('Əvvəlkini göstər', 'Показать до'); draw() };
  $('#gw2').onclick = () => openWa(L('Salam, Fuad həkim! Saytda gülüş sınağı etdim, dişlərimin bu qədər açıq olmasını istəyirəm. Nə məsləhətdir? Şəklimi indi göndərirəm.', 'Здравствуйте, доктор Фуад! Сделал пробу улыбки на сайте, хочу более светлый тон. Что посоветуете? Сейчас пришлю фото.'));
  onLang.push(draw);
};
/* ---- brushing timer ---- */
P.firca = () => {
  const Z = [['Yuxarı sağ', 'Верх справа'], ['Yuxarı sol', 'Верх слева'], ['Aşağı sol', 'Низ слева'], ['Aşağı sağ', 'Низ справа']]; let s = 120, on = 0, end = 0;
  const day = iso(new Date()), log = () => DB.get().br || {}, u = () => {
    const z = Math.min(3, Math.floor((120 - s) / 30)), done = s <= 0; $('#ft').textContent = Math.floor(s / 60) + ':' + String(Math.ceil(s) % 60).padStart(2, '0'); $('#fz').textContent = done ? L('Əla!', 'Отлично!') : L(...Z[z]); $('#fr').setAttribute('stroke-dasharray', (120 - s) / 1.2 + ' 100');
    $('#fl').innerHTML = Z.map((a, i) => `<li class="${i < z || done ? 'dn' : i === z && on ? 'on' : ''}">${L(...a)}</li>`).join(''); $('#fb').textContent = done ? L('Yenidən', 'Ещё раз') : on ? L('Dayandır', 'Пауза') : s < 120 ? L('Davam et', 'Продолжить') : L('Başla', 'Начать');
    const l = log(); let k = 0; for (let i = l[day] ? 0 : 1; l[addD(day, -i)]; i++)k++; $('#f1').textContent = (l[day] || 0) + ' / 2'; $('#f2').textContent = k
  };
  const T = () => { if (!on) return; const o = Math.floor((120 - s) / 30); s = Math.max(0, Math.round((end - Date.now()) / 1000)); if (Math.floor((120 - s) / 30) !== o && navigator.vibrate) navigator.vibrate(200); if (s <= 0) { clearInterval(on); on = 0; const l = log(); DB.set({ br: { ...l, [day]: (l[day] || 0) + 1 } }) } u() };
  $('#fb').onclick = () => { if (on) { clearInterval(on); on = 0 } else { if (s <= 0) s = 120; end = Date.now() + s * 1000; on = setInterval(T, 250) } u() };
  $('#f6').onclick = () => icsOut([{ d: addD(day, 182), h: 11, t: L('Diş yoxlaması, Dr. Fuad Nağızadə', 'Осмотр зубов, доктор Фуад Нагизаде'), n: '+994705088402' }], 'yoxlama.ics'); onLang.push(u); u();
};
/* ---- questionnaire ---- */
P.anket = () => {
  $$('#af [data-k]').forEach(q => { const B = $$('button', q), one = q.dataset.k === 'qor'; B.forEach((b, i) => b.onclick = () => { const v = b.getAttribute('aria-pressed') !== 'true'; if (one || i === 0) B.forEach(z => z.setAttribute('aria-pressed', false)); else B[0].setAttribute('aria-pressed', false); b.setAttribute('aria-pressed', v); u() }) });
  const rows = () => $$('#af [data-k]').map(q => [$('b', q).textContent, $$('button[aria-pressed=true]', q).map(b => L(b.dataset.a, b.dataset.r)).join(', ')]).filter(r => r[1]);
  const u = () => { const r = rows(); $('#as').hidden = !r.length; $('#as').innerHTML = '<h3>' + L('Həkim bunu görəcək', 'Врач увидит это') + '</h3><div class="sumr" style="margin-top:12px">' + r.map(x => `<div><span>${esc(x[0])}</span><b>${esc(x[1])}</b></div>`).join('') + '</div>' };
  $('#af').onsubmit = e => { e.preventDefault(); const r = rows(), n = $('#an').value.trim(); if (!r.length && !n) return toast(L('Ən azı bir cavab seçin', 'Выберите хотя бы один ответ')); openWa(L('Salam, Fuad həkim! İlk gəliş anketim:', 'Здравствуйте, доктор Фуад! Моя анкета:') + '\n' + r.map(x => x[0] + ': ' + x[1]).join('\n') + (n ? '\n' + L('Şikayət: ', 'Жалоба: ') + n : '')) }; onLang.push(u);
};

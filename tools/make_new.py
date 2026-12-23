# Будує new.html (новий вигляд) з index.html. Логіка розрахунку, шифрування,
# паролі й збереження не змінюються: міняються лише стилі, шапка й додається
# розрахунковий листок для працівника. Запуск: python3 tools/make_new.py
import pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'index.html').read_text(encoding='utf-8')
h = src

def rep(a, b, count=1):
    global h
    n = h.count(a)
    if n != count:
        sys.exit(f'Не знайдено рівно {count} разів ({n}): {a[:80]!r}')
    h = h.replace(a, b)

# 1. Шрифти + тема поверх старих стилів
THEME = r"""<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Manrope:wght@700;800&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
<style>
:root{--bg:#FAF6EF;--sf:#fff;--sf2:#F8F2E8;--bd:#EDE5D8;--bd2:#D9C9B2;--tx:#2B1A10;--tx2:#5E4C3C;--tx3:#8A7563;--ac:#4C1A02;--acb:#F5E6C8;--act:#3A1400;--gn:#1E6B3A;--gnb:#E6F2EA;--rd:#A52A1A;--rdb:#FDECEA;--or:#B85C00;--orb:#FFF4D6;--bl:#1D4E89;--blb:#E8F0FA;--yl:#F5C400;--r:12px;--rs:8px}
body{font-family:Inter,-apple-system,'Helvetica Neue',Arial,sans-serif;background:var(--bg)}
.hdr{background:var(--ac);padding:10px 24px;gap:14px}
.hdr .brand{display:flex;align-items:center;gap:12px;flex:1;min-width:200px}
.hdr .brand img{width:46px;height:46px;object-fit:contain}
.hdr .brand b{display:block;font-family:Manrope,Inter,sans-serif;font-weight:800;font-size:19px;color:#FFF7E6;line-height:1.1}
.hdr .brand small{display:block;font-size:12px;color:#E9D3B4}
.month-sel{height:38px;border-radius:var(--rs);background:#5E2508;color:#FFF7E6;border:1px solid rgba(255,255,255,.2);font:500 14px Inter,sans-serif}
.upload-btn{height:38px;border-radius:var(--rs);font:500 14px Inter,sans-serif;border:1px solid rgba(255,255,255,.3);background:transparent;color:#FFF7E6}
.upload-btn:hover{background:rgba(255,255,255,.12)}
.upload-btn.save{background:var(--yl);color:var(--act);border:none;font-weight:700}
.upload-btn.save:hover{background:#FFD21F}
.sbar{padding:10px 24px;box-shadow:none}
.sw input,.dsel,.tab-btn{border-radius:var(--rs);border:1px solid var(--bd2);background:#fff;font-family:Inter,sans-serif}
.tab-btn.active{background:var(--ac);border-color:var(--ac)}
.main{max-width:1320px;padding:20px 24px}
.card,.zv-card{border-radius:14px;border-color:var(--bd)}
.ctop,.zv-header{background:var(--ac)}
.ctop h2,.zv-header h2,.modal h2,.dept-title-row h2{font-family:Manrope,Inter,sans-serif;font-weight:800}
.dept-title-row h2{font-size:24px}
.dt-chip{background:#fff;border-radius:10px;padding:.6rem 1rem}
.dtv{font-size:18px}
.dept-wrap{background:#fff;border:1px solid var(--bd);border-radius:12px}
.dept-table{font-size:13px}
.dept-table thead th{background:#F6EFE3;color:#6B5A4A;padding:10px;border-bottom:1px solid var(--bd)}
.dept-table tbody td{padding:9px 10px}
.dept-table tbody tr{border-bottom:1px solid #F0E8DC}
.dept-table tbody tr:hover{background:#FFFBF2}
.dept-table tfoot tr{background:#FBF4E6;border-top:1px solid var(--bd2)}
.zv-table tr:hover td{background:#FFFBF2}
.gotivka-box{background:var(--orb);border-color:#F0D48A}
.gotivka-box .gb-label,.gotivka-box .gb-val,.gotivka-box .gb-sub{color:var(--act)}
.btn-import,.btn-approve{background:var(--ac)}
.btn-import:hover,.btn-approve:hover{background:#2E1001}
.toast{border-radius:var(--rs)}
button.back{height:38px;padding:0 14px;border-radius:var(--rs);border:1px solid var(--bd2);background:#fff;color:var(--ac);font:600 14px Inter,sans-serif;cursor:pointer;margin:0 8px 12px 0}
.ps-bg{position:fixed;inset:0;background:rgba(30,12,2,.55);z-index:500;display:flex;align-items:flex-start;justify-content:center;overflow-y:auto;padding:24px 12px}
.ps-wrap{width:100%;max-width:560px;display:flex;flex-direction:column;gap:12px}
.ps-bar{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
.ps-bar button{height:40px;padding:0 14px;border-radius:var(--rs);font:600 14px Inter,sans-serif;cursor:pointer;border:1px solid var(--bd2);background:#fff;color:var(--ac)}
.ps-bar button.pri{background:var(--yl);border:none;color:var(--act)}
.ps{background:#fff;border-radius:16px;overflow:hidden;font-family:Inter,sans-serif;color:#2B1A10}
.ps-top{background:#4C1A02;color:#FFF7E6;padding:18px 22px;display:flex;gap:14px;align-items:center}
.ps-top img{width:52px;height:52px;object-fit:contain}
.ps-top small{display:block;font-size:13px;color:#E9D3B4}
.ps-top b{display:block;font-family:Manrope,Inter,sans-serif;font-size:21px;font-weight:800}
.ps-hero{background:#FFF4D6;padding:16px 22px;display:flex;justify-content:space-between;align-items:flex-end;gap:12px;flex-wrap:wrap}
.ps-hero .big{font-family:Manrope,Inter,sans-serif;font-size:32px;font-weight:800;color:#3A1400;font-variant-numeric:tabular-nums}
.ps-hero .side{font-size:14px;color:#5A3B00;text-align:right;line-height:1.5}
.ps-body{padding:6px 22px 20px}
.ps-h{margin:16px 0 4px;font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#8A7563}
.ps-row{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid #EFE6D8;font-size:15px;font-variant-numeric:tabular-nums}
.ps-row:last-child{border-bottom:none}
.ps-tot{display:flex;justify-content:space-between;padding:11px 0 4px;border-top:2px solid #2B1A10;font-weight:700;font-size:15px;font-variant-numeric:tabular-nums}
.ps-note{margin-top:14px;font-size:13px;color:#6B5A4A}
@media print{body>*:not(.ps-bg){display:none!important}.ps-bg{position:static;background:none;padding:0}.ps-bar{display:none}}
</style>
</head>"""
rep('</style>\n</head>', '</style>\n' + THEME)

# 2. Шапка з логотипом
rep('<h1>ЗП Калькулятор <span style="font-size:13px;opacity:.7;font-family:sans-serif;">ТзОВ ТВК ВОЛДІ</span></h1>',
    '<div class="brand"><img src="logo.png" alt="CHOCO BOOM"><div><b>ЗП Волді</b><small>ТзОВ «ТВК «ВОЛДІ»»</small></div></div>')
rep('<title>ЗП Калькулятор — ТзОВ ТВК ВОЛДІ</title>', '<title>ЗП Волді — ТзОВ «ТВК «ВОЛДІ»»</title>\n<link rel="icon" href="logo.png">')
rep('<button class="upload-btn" onclick="saveToGithub()" style="background:rgba(255,255,255,.25)">',
    '<button class="upload-btn save" onclick="saveToGithub()">')
rep('style="height:28px;padding:0 12px;font-size:12px;border:none;border-radius:4px;cursor:pointer;background:#fff;color:var(--ac);font-weight:700">Колки',
    'style="height:34px;padding:0 14px;font-size:14px;border:none;border-radius:6px;cursor:pointer;background:var(--yl);color:var(--act);font-weight:700">Колки')
for city in ('Львів', 'Луцьк'):
    rep(f'style="height:28px;padding:0 12px;font-size:12px;border:none;border-radius:4px;cursor:pointer;background:transparent;color:rgba(255,255,255,.8)">{city}',
        f'style="height:34px;padding:0 14px;font-size:14px;border:none;border-radius:6px;cursor:pointer;background:transparent;color:rgba(255,255,255,.8)">{city}')
# активна локація — жовта
rep("b.style.background = loc===l ? '#fff' : 'transparent';", "b.style.background = loc===l ? 'var(--yl)' : 'transparent';")
rep("b.style.color = loc===l ? 'var(--ac)' : 'rgba(255,255,255,.8)';", "b.style.color = loc===l ? 'var(--act)' : 'rgba(255,255,255,.8)';")

# 3. Кнопка розрахункового листка на картці
rep("function doShowCard(e) {\n  hideDrop();", "function doShowCard(e) {\n  window._cardEmp = e;\n  hideDrop();")
rep("""'<button class="back" onclick="goBack()">← Назад</button>""",
    """'<button class="back" onclick="goBack()">← Назад</button><button class="back" onclick="showPayslip(window._cardEmp)">Розрахунковий листок</button>""")

# 4. Розрахунковий листок (лише показ, нічого не змінює в даних)
PAYSLIP = r"""
// ===== РОЗРАХУНКОВИЙ ЛИСТОК (для працівника, без джерел цифр) =====
function showPayslip(e) {
  if (!e) return;
  const r2 = n => Math.round((n || 0) * 100) / 100;
  const money = n => Math.round(n).toLocaleString('uk-UA') + ' ₴';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const label = (HISTORY[currentMonth] || {}).label || '';
  // Нараховано: відомі складові; усе, що не розкладено, — «Інші доплати», щоб сума завжди збігалась
  const nar = [];
  const add = (t, v) => { if (Math.abs(v || 0) >= 0.5) nar.push([t, r2(v)]); };
  add('Оплата за відпрацьований час', e.stavka);
  add('Премія за понаднормові години' + (e.hod > e.norma && e.prem_norma ? ' (' + r2(e.hod - e.norma) + ' год)' : ''), e.dept === 'Охорона' ? 0 : e.prem_norma);
  if (e.dept === 'Охорона') add('Премія', (e.prem_norma || 0) + (e.prem_vyyavl || 0));
  add('Премія за тонаж', e.prem_tonazh);
  add('Премія за план', e.prem_plan);
  add('Надбавка за стаж' + (e.stazh_years ? ' (' + e.stazh_years + ' р.)' : ''), e.stazh_prem);
  add('Відпускні', e.vidpusk);
  add('Лікарняні', e.likar_fss);
  add('Мобільний зв’язок', e.mob);
  add('Доплата за суміщення', e.sumish);
  add('Відсоток від продажів', e.lviv_sales);
  (e.dopList || []).filter(d => !/моб|суміщ|сумісн/i.test(d.desc || '')).forEach(d => add(d.desc ? d.desc.charAt(0).toUpperCase() + d.desc.slice(1) : 'Доплата', d.amt));
  add('Пакети документів на експорт', e.pakDocDopl);
  const known = nar.reduce((s, x) => s + x[1], 0);
  add('Інші доплати', r2((e.nar_zp || 0) - known));
  const total = r2(e.nar_zp || 0);
  const kartu = r2(e.kartu || 0), avans = r2(e.avans || 0);
  const cash = r2(e.do_vypl !== undefined ? e.do_vypl : (e.f2 || 0) - avans);
  const hands = r2(kartu + avans + cash);
  const tax = r2(total - hands);
  const row = (t, v, neg) => '<div class="ps-row"><span>' + esc(t) + '</span><span>' + (neg ? '−' : '') + money(Math.abs(v)) + '</span></div>';
  const cashRow = cash < 0 ? row('Повернути готівкою', cash, true) : row('Готівкою', cash);
  const html = '<div class="ps-bg" id="psBg" onclick="if(event.target===this)closePayslip()"><div class="ps-wrap">'
    + '<div class="ps-bar"><button onclick="closePayslip()">Закрити</button><button onclick="window.print()">Друк / PDF</button><button class="pri" onclick="savePayslipPng()">Зберегти картинкою</button></div>'
    + '<div class="ps" id="psCard">'
    + '<div class="ps-top"><img src="logo.png" alt="CHOCO BOOM"><div><small>Розрахунковий листок · ' + esc(label) + '</small><b>' + esc(e.name) + '</b><small>' + esc(e.posada || '') + (e.dept ? ' · ' + esc(e.dept) : '') + '</small></div></div>'
    + '<div class="ps-hero"><div><div style="font-size:13px;color:#5A3B00">До отримання за місяць</div><div class="big">' + money(hands) + '</div></div>'
    + '<div class="side">' + (kartu ? '<div>на картку <b>' + money(kartu) + '</b></div>' : '') + (avans ? '<div>аванс <b>' + money(avans) + '</b></div>' : '') + '<div>' + (cash < 0 ? 'повернути ' : 'готівкою ') + '<b>' + money(Math.abs(cash)) + '</b></div></div></div>'
    + '<div class="ps-body">'
    + (e.hod ? '<div class="ps-h">Відпрацьовано</div><div style="font-size:15px">' + r2(e.hod) + ' год' + (e.norma ? ' при нормі ' + e.norma + ' год' : '') + '</div>' : '')
    + '<div class="ps-h">Нараховано</div>' + nar.map(x => row(x[0], x[1], x[1] < 0)).join('')
    + '<div class="ps-tot"><span>Разом нараховано</span><span>' + money(total) + '</span></div>'
    + (tax >= 0.5 ? '<div class="ps-h">Утримано</div>' + row('Податки', tax, true) : tax <= -0.5 ? '<div class="ps-h">Додатково</div>' + row('Компенсація', -tax) : '')
    + '<div class="ps-h">Виплачено</div>' + (kartu ? row('На картку', kartu) : '') + (avans ? row('Аванс', avans) : '') + cashRow
    + '<div class="ps-tot"><span>Разом на руки</span><span>' + money(hands) + '</span></div>'
    + '<div class="ps-note">Питання щодо розрахунку — до бухгалтерії ТзОВ «ТВК «ВОЛДІ»».</div>'
    + '</div></div></div></div>';
  closePayslip();
  document.body.insertAdjacentHTML('beforeend', html);
}
function closePayslip() { const b = document.getElementById('psBg'); if (b) b.remove(); }
async function savePayslipPng() {
  const el = document.getElementById('psCard');
  if (!el || typeof html2canvas !== 'function') { showToast('Не вдалося зберегти — скористайтесь «Друк / PDF»', 'err'); return; }
  const canvas = await html2canvas(el, {scale: 2, backgroundColor: '#ffffff', useCORS: true});
  const a = document.createElement('a');
  const nm = (window._cardEmp && window._cardEmp.name || 'листок').split(' ').slice(0, 2).join('_');
  a.download = 'Листок_' + nm + '_' + currentMonth + '.png';
  a.href = canvas.toDataURL('image/png');
  a.click();
}
"""
rep('function goBack() {', PAYSLIP + '\nfunction goBack() {')

out = root / 'new.html'
out.write_text(h, encoding='utf-8')
print('new.html готовий,', len(h), 'символів')

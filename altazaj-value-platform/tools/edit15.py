"""Option 1 becomes: sandwich at today's price + fixed upgrade (fries + drink). Edits index.html and body-v3.html."""
import re, pathlib, sys
d = pathlib.Path(sys.argv[1])
idx = (d / 'index.html').read_text(encoding='utf-8')
SVG = re.search(r'<svg class="sar".*?</svg>', idx, flags=re.S).group(0)
S = '[[SAR]]'
items = [("محمص صاج", "مشوي", 11, "u_saj"), ("ساندوتش كباب", "مشوي", 11, "u_kebab"), ("ساندوتش دجاج", "مشوي", 11, "u_chicken"),
         ("برجر عربي", "مشوي", 16, "u_arabi"), ("كرسبي برجر", "مقلي", 12, "u_crispy"), ("دوووجاج رول", "مقلي", 12, "u_doojaj"), ("تازا برجر", "مقلي", 14, "u_taza")]
rows = '\n'.join(f'        <tr><td class="k">{n}</td><td>{t}</td><td class="was">{p} {S}</td><td class="price">{p+5} {S}</td><td class="price">{p+7} {S}</td><td class="price">{p+8} {S}</td></tr>' for n, t, p, _ in items)
cards = ''.join(f'<div class="mcard"><img src="assets/menu-ai/{im}.jpg" alt="وجبة {n}" loading="eager"><div class="mname">وجبة {n}</div><div class="mprice">من {p+5} {S}</div></div>' for n, t, p, im in items)
T1 = f'''  <div class="header">
    <div class="crumb">الخيار 1 | ترقية ثابتة</div>
    <div class="title">الخيار 1 يبقي سعر الساندوتش كما هو، ويثبّت ترقية البطاطس والمشروب عند 5 و7 و8</div>
  </div>
  <div class="upg">
    <div class="u"><span class="n">ترقية صغيرة</span><span class="p">+5 {S}</span><span class="s">بطاطس صغير + مشروب صغير (حجم جديد)</span></div>
    <div class="u"><span class="n">ترقية وسط</span><span class="p">+7 {S}</span><span class="s">بطاطس وسط + مشروب وسط</span></div>
    <div class="u"><span class="n">ترقية كبيرة</span><span class="p">+8 {S}</span><span class="s">بطاطس كبير + مشروب كبير</span></div>
  </div>
  <div class="body" style="top:318px">
    <table class="tmd sm tight">
      <thead><tr><th>الساندوتش</th><th>النوع</th><th>سعره اليوم</th><th>مع الترقية الصغيرة</th><th>مع الترقية الوسط</th><th>مع الترقية الكبيرة</th></tr></thead>
      <tbody>
{rows}
      </tbody>
    </table>
  </div>
  <div class="footnote">أسعار الساندوتشات من منيو الكاونتر سبتمبر 2026. للمقارنة: وجبة محمص الصاج اليوم 20 ووجبة الكرسبي برجر 20. أسعار الترقية مقترحة، وبديلها 4 و6 و7 حسب التكلفة.</div>
'''
P1 = f'''  <div class="header">
    <div class="crumb">الخيار 1 | بالصور</div>
    <div class="title">الخيار 1: الساندوتش بسعره، والوجبة الكاملة تبدأ من 16 بدل 20</div>
  </div>
  <div class="mgrid g43">
    {cards}
  </div>
  <div class="footnote">السعر مع الترقية الصغيرة (بطاطس صغير ومشروب صغير). صور توضيحية، والتصوير النهائي من مطبخ الطازج بعد الاعتماد.</div>
'''
R = [
 ('<h4>التجميع</h4><p>صنفان موجودان يُباعان معًا بسعر أقل 10% من مجموعهما.</p><dl><dt>مثال</dt><dd>محمص صاج 11 + بطاطس 6 = 17، يصير 15 [[SAR]]</dd><dt>السعر الأقل يأتي من</dt><dd>الخصم</dd><dt>التغيير في المطبخ</dt><dd>لا شيء</dd>',
  '<h4>ترقية ثابتة</h4><p>الساندوتش بسعره الحالي، وترقية البطاطس والمشروب بسعر ثابت لكل حجم.</p><dl><dt>مثال</dt><dd>محمص صاج 11 + ترقية صغيرة 5 = 16 [[SAR]] بدل 20</dd><dt>السعر الأقل يأتي من</dt><dd>حجم صغير جديد وترقية ثابتة</dd><dt>التغيير في المطبخ</dt><dd>حجم صغير للبطاطس والمشروب</dd>'),
 ('الخيارات الثلاثة تخفض السعر بخصم أو بحصة أصغر أو بسعر ثابت', 'الخيارات الثلاثة تخفض السعر بترقية ثابتة أو بحصة أصغر أو بسعر ثابت للاختيار'),
 ('<th>1: التجميع</th>', '<th>1: ترقية ثابتة</th>'),
 ('<tr><td class="k">سرعة التنفيذ</td><td>فوري</td>', '<tr><td class="k">سرعة التنفيذ</td><td>سريع: يحتاج حجمًا صغيرًا للبطاطس والمشروب</td>'),
 ('<tr><td class="k">أقل سعر</td><td>15 ريال</td>', '<tr><td class="k">أقل سعر</td><td>16 ريال لوجبة كاملة</td>'),
 ('<td>أعلى: العميل يقارن بالسعر الأصلي</td>', '<td>أعلى: يخفض سعر الوجبة الحالية نفسها</td>'),
 ('<td>ينقص 10% على كل تركيبة</td>', '<td>ينقص 1 إلى 2 ريال في الوجبة الوسط</td>'),
 ('<td>عرض على أصناف يعرفها</td>', '<td>سعر وجبة أوضح وحجم صغير جديد</td>'),
 ('10% على التركيبات، وحتى 14% في "مكسّ ووفر"', 'ترقية ثابتة بـ 5 و7 و8 في الخيار 1، وحتى 14% في "مكسّ ووفر"'),
 ('فصل المشروب عن الأكل يعالج القفزة مباشرة، دون المساس بسعر أي صنف.', 'ترقية بسعر ثابت تعالج القفزة مباشرة، دون المساس بسعر أي ساندوتش.'),
 ('<td>السعر بدون مشروب، و"زِدها بيبسي" بـ 4 أو 5 أو 6</td><td>من يضيف المشروب يدفع مثل الوجبة الحالية أو أكثر</td>', '<td>السعر بدون مشروب، والترقية بسعر ثابت معلن</td><td>العميل يعرف سعر الترقية مسبقًا، ومن يضيفها يرفع الفاتورة</td>'),
 ('الخياران 1 و3 متاحان للتنفيذ الفوري.', 'الخياران 1 و3 متاحان للتنفيذ السريع.'),
 ('<div class="title">ترقية المشروب تعيد الفاتورة إلى مستوى الوجبة الحالية أو أعلى</div>', '<div class="title">في الخيارين 2 و3، ترقية المشروب ترفع الفاتورة 4 إلى 6 ريال</div>'),
 ('<span>صاج وبطاطس <b>15 [[SAR]]</b></span>', '<span>بروست ورز <b>15 [[SAR]]</b></span>'),
 ('<span><b>20 [[SAR]]</b>، نفس سعر وجبة محمص الصاج اليوم</span>', '<span><b>20 [[SAR]]</b></span>'),
 ('<span>أكبر خصم على الأكل 2 [[SAR]]، وأقل ترقية 4 [[SAR]]. المنصة لا تخفض الفاتورة إلا لمن يرفض المشروب.</span>', '<span>أصناف الخيارين 2 و3 تُباع بلا مشروب، وأقل ترقية 4 [[SAR]].</span>'),
]
CSS = '''
/* final: option 1 fixed upgrade */
.upg { position: absolute; top: 176px; left: 64px; right: 64px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; direction: rtl; }
.upg .u { background: #f0f2f9; border-right: 4px solid #fcbf2c; padding: 12px 18px; display: grid; grid-template-columns: 1fr auto; align-items: center; column-gap: 12px; text-align: right; }
.upg .u .n { font-size: 20px; font-weight: 700; color: #0C0E1D; }
.upg .u .p { font-size: 34px; font-weight: 700; color: #29366C; grid-row: span 2; direction: ltr; }
.upg .u .s { font-size: 14px; color: #2f3e75; }
.mgrid.g43 { grid-template-columns: repeat(8, 1fr); gap: 14px; }
.mgrid.g43 .mcard { grid-column: span 2; }
.mgrid.g43 .mcard:nth-child(5) { grid-column: 2 / span 2; }
.mgrid.g43 .mcard img { height: 160px; }
'''
def swap(s, key, new):
    i = s.index(f'<!-- {key} -->'); h = s.index('  <div class="header">', i); e = s.index('</section>', h)
    return s[:h] + new + s[e:]
def apply(s):
    s = swap(s, 'OPT1 TABLE', T1); s = swap(s, 'OPT1 PHOTOS', P1)
    for a, c in R:
        assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, c)
    return s
b = d / 'body-v3.html'; b.write_text(apply(b.read_text(encoding='utf-8')), encoding='utf-8')
n = apply(idx.replace(SVG, S))
assert 'g43' not in idx; n = n.replace('</style>', CSS + '</style>', 1)
(d / 'src.html').write_text(n, encoding='utf-8')
(d / 'index.html').write_text(n.replace(S, SVG), encoding='utf-8')
c = d / 'v3-extra.css'; c.write_text(c.read_text(encoding='utf-8') + CSS, encoding='utf-8')
print('ok')

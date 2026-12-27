"""Upgrade belongs to option 1 only: drop the drink-upgrade slide and its references, renumber pages."""
import re, pathlib, sys
d = pathlib.Path(sys.argv[1])
idx = (d / 'index.html').read_text(encoding='utf-8')
SVG = re.search(r'<svg class="sar".*?</svg>', idx, flags=re.S).group(0); S = '[[SAR]]'
R = [
 ('ترقية المشروب تعيد الفاتورة إلى مستوى الوجبة الحالية. يُقاس الأثر بعدد المعاملات ونسبة ترقية المشروب ومتوسط فاتورة الفرع.', 'يُقاس الأثر بعدد المعاملات ومتوسط فاتورة الفرع ومبيعات الوجبات الحالية.'),
 ('4 قواعد تحمي الوجبات الحالية', '3 قواعد تحمي الوجبات الحالية'),
 ('        <tr><td class="k">3. المشروب إضافة</td><td>السعر بدون مشروب، والترقية بسعر ثابت معلن</td><td>العميل يعرف سعر الترقية مسبقًا، ومن يضيفها يرفع الفاتورة</td></tr>\n', ''),
 ('<td class="k">4. الأصل أوفر</td>', '<td class="k">3. الأصل أوفر</td>'),
 ('<td>نسبة من يضيف المشروب، ومتوسط الفاتورة</td>', '<td>متوسط الفاتورة، ونسبة الترقية في الخيار 1</td>'),
]
def apply(s, renum):
    for a, c in R:
        assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, c)
    i = s.index('<!-- 11 DRINK -->'); j = s.index('<!--', i + 10); s = s[:i] + s[j:]
    if renum:
        k = [0]
        def f(m):
            k[0] += 1; n = k[0] + 1
            return m.group(1) + (str(n) if len(m.group(2)) < 2 or m.group(3) else f'{n:02d}') + '</div>' + (m.group(3) or '')
        body = s.index('<!-- 1 COVER -->')
        s = s[:body] + re.sub(r'(<div class="page-num">)(\d+)</div>(<div class="bignum">)?', f, s[body:])
    return s
b = d / 'body-v3.html'; b.write_text(apply(b.read_text(encoding='utf-8'), False), encoding='utf-8')
n = apply(idx.replace(SVG, S), True)
(d / 'src.html').write_text(n, encoding='utf-8'); (d / 'index.html').write_text(n.replace(S, SVG), encoding='utf-8')
print(re.findall(r'page-num">(\d+)', n))

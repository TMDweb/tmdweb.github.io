"""usage: merge.py main.pdf creative.pdf overlay.pdf out.pdf  (creative pages 2..11 go before the closing slide)"""
import sys
from pypdf import PdfReader, PdfWriter
m, c, o = (PdfReader(p) for p in sys.argv[1:4]); w = PdfWriter(); n = len(m.pages)
for p in m.pages[:n - 1]: w.add_page(p)
for i in range(1, 11):
    p = c.pages[i]; p.merge_page(o.pages[i - 1]); w.add_page(p)
w.add_page(m.pages[n - 1]); w.write(sys.argv[4]); print(n, len(w.pages))

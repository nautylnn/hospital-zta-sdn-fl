"""Assemble just the cited plates using the latest main.lof and input order."""
from pathlib import Path
import re, os
from pypdf import PdfWriter, PdfReader
os.chdir(Path(__file__).resolve().parent.parent)
def expand(f):
    s=Path(f).read_text(encoding='utf-8-sig')
    return re.sub(r'\\input\{([^}]+)\}',lambda m: expand(m[1]+'.tex'),s)
plates=re.findall(r'\\includegraphics\[width=\\linewidth\]\{graphics/([^}]+)\.pdf\}',expand('main.tex'))
nums=re.findall(r'\\numberline \{([\d.A-Z]+)\}',Path('main.lof').read_text(encoding='utf8'))
assert len(plates)==len(nums),(plates,nums)
a=PdfWriter()
a.add_metadata({'/Title':'Graduation Project | Phase 1 | Figures'})
for j,(n,k) in enumerate(zip(nums,plates)):
    d=PdfReader('graphics/'+k+'.pdf')
    assert len(d.pages)==1
    a.add_page(d.pages[0])
    a.add_outline_item(n+'   '+d.metadata.title,j)
    print(n,k)
a.write('figure-atlas.pdf')

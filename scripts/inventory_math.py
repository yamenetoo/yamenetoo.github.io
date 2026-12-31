from pathlib import Path
from bs4 import BeautifulSoup
import collections,re,json
blocks=collections.Counter();pres=collections.Counter()
for p in Path('.').glob('**/projects/**/index.html'):
    if p.parts[0] not in ('projects','ar','fa','ru'):continue
    s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
    for t in s.select('main .formula, main [role=math]'):
        blocks[t.get_text(' ',strip=True)]+=1
    for t in s.select('main pre'):
        if t.find_parent(id='tutorial-derivation') or t.find_parent(id='tutorial-lab'):continue
        text=t.get_text().strip()
        if len(text)<1200 and not re.search(r'(?m)^\s*(?:from |import |pip |git |python |library\(|install\.packages|#|def |class \w+\s*\(|print\(|if __name__|\$ |cd |Rscript|cmake |g\+\+|curl |sudo |npm |conda |docker )',text):
            if re.search(r'[α-ωΑ-Ω∑Σ∫√≤≥≠≈ᵀ₀-₉⁻¹²³]|(?:^|\n)[A-Za-z_][\w() ]* ?=',text):pres[text]+=1
print('FORMULAS',len(blocks))
for s,c in blocks.most_common():print(c,json.dumps(s,ensure_ascii=False))
print('PRE CANDIDATES',len(pres))
for s,c in pres.most_common():print(c,json.dumps(s,ensure_ascii=False))

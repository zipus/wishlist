import csv, html
from pathlib import Path
from collections import defaultdict
E=html.escape
groups=defaultdict(list)
icons={'Libros':'01','Juegos y retos':'02','Tecnología':'03','Para trastear':'04','Experiencias':'05'}
ids=dict(zip(icons, ['libros','juegos','tecnologia','maker','experiencias']))
for row in csv.reader(Path('regalos.tsv').open(),delimiter='|'):
    c,n,d,lo,hi,url,*badge=row
    b=badge[0] if badge else ''
    price=f'{lo}–{hi} €' if lo else ('Por confirmar' if b=='check' else 'Según el juego')
    link=f'<a href="{E(url,quote=True)}" rel="noopener noreferrer">{("Ver referencia" if b=="check" else "Ver edición" if c=="Libros" else "Ver opción")} <span aria-hidden="true">↗</span></a>' if url else ''
    tag={'true':'<span class="tag easy">Fácil de elegir</span>','check':'<span class="tag check">Consultar antes</span>'}.get(b,'')
    groups[c].append(f'<article data-min="{lo}" data-max="{hi}"><div class="topline"><span class="price">{price}</span>{tag}</div><h3>{E(n)}</h3><p>{E(d)}</p>{link}</article>')
nav=''.join(f'<a href="#{ids[c]}">{c}</a>' for c in groups)
sections=''.join(f'<section id="{ids[c]}"><header class="section"><span>{icons[c]} /</span><h2>{c}</h2></header><div class="grid">{"".join(a)}</div></section>' for c,a in groups.items())
page=Path('template.html').read_text().replace('%%NAV%%',nav).replace('%%CARDS%%',sections)
Path('index.html').write_text(page)

import csv
from collections import defaultdict
from html import escape as E
from pathlib import Path
from urllib.parse import urlparse
groups=defaultdict(list)
ids={'Libros':'libros','Supervivencia y cómo se hacen las cosas':'supervivencia','Juegos y retos':'juegos','Selección Mensa':'mensa','Tecnología':'tecnologia','Para trastear':'maker','Papelería':'papeleria','Experiencias':'experiencias','Ya tengo':'ya-tengo'}
shops={'aliexpress.com':'AliExpress · buscar kits','gibsonsgames.co.uk':'Gibsons','pixmania.com':'Pixmania','planetongames.com':'Planeton Games','chafaris.es':'Chafarís', 'generacionx.es':'Generación X','bertrand.pt':'Bertrand','triarchypress.net':'Triarchy Press','pasajeslibros.com':'Pasajes','agapea.com':'Agapea','abebooks.com':'AbeBooks','eu.xteink.com':'XTEINK EU','casadellibro.com':'Casa del Libro','fnac.es':'Fnac','marcialpons.es':'Marcial Pons','librospremisa.com':'Libros Premisa','penguinlibros.com':'Penguin Libros','press.princeton.edu':'Princeton University Press','thecynefin.co':'The Cynefin Co','arpaeditores.com':'Arpa','capitanswing.com':'Capitán Swing','editorialtenos.com':'Tenos','profiteditorial.com':'Profit Editorial','iberlibro.com':'IberLibro','link.springer.com':'Springer','ivorypress.com':'Ivorypress','elcorteingles.es':'El Corte Inglés','wwnorton.co.uk':'W. W. Norton','libreriale.es':'Librería Lé','wiley.com':'Wiley','libreriadesnivel.com':'Desnivel','zacatrus.es':'Zacatrus','numenora.com':'Numenora','miceliongames.com':'Micelion','dungeonmarvels.com':'Dungeon Marvels','arte9.com':'Arte9','planetongames.com':'Planeton Games','lacuevaroja.com':'La Cueva Roja','malditogames.com':'Maldito Games','emocionday.com':'Emocionday','abacus.coop':'Abacus','tienda.bricogeek.com':'BricoGeek'}
shops.update({"ifixit.com":"iFixit","leroymerlin.es":"Leroy Merlin","es.shein.com":"SHEIN","es.aliexpress.com":"AliExpress","dideco.es":"Dideco","ecta-3.com":"ecta·3","post-it.3m.com.es":"3M · referencia de 43,2 mm","rocafort.com":"Rocafort"})
shops['pccomponentes.com']='PcComponentes'
mensa26='https://mensa.es/seleccion-mensa-ingenio/'
mensa25=mensa26+'seleccion-mensa-ingenio-2025/'
def safe(u):
    return u.startswith('https://') and bool(urlparse(u).hostname)
def link(u,label):
    assert safe(u),u
    return f'<a href="{E(u)}" rel="noopener noreferrer">{E(label)} <span aria-hidden="true">↗</span></a>'
def shopname(url):
    host=urlparse(url).hostname or ''
    host=host.removeprefix('www.')
    return shops.get(host,shops.get('.'.join(host.split('.')[-2:]),'Ver opción'))
meta={row[0]:row[1:] for row in csv.reader(Path('metadata.tsv').open(),delimiter='|')}
for row in csv.reader(Path('regalos.tsv').open(),delimiter='|'):
    if not row: continue
    c,n,d,lo,hi,url,b,isbn,extra=(row+['']*9)[:9]
    isbn2,extra2,cover,caption=(meta.get(n,[])+['']*4)[:4]
    isbn=isbn or isbn2
    extra=extra or extra2
    assert c in ids and (not lo and not hi or 0<int(lo)<=int(hi)),row
    owned=c=='Ya tengo'
    if lo: price=f'{lo} €' if lo==hi else f'{lo}–{hi} €'
    else: price='Ya lo tengo' if owned else 'Precio por confirmar'
    tag={'true':'<span class="tag easy">Fácil de elegir</span>','check':'<span class="tag check">Consultar antes</span>'}.get(b,'')
    links=[link(url,shopname(url) if not b=='check' or extra else 'Ver referencia')] if url and not owned else []
    if extra:
        for alt in extra.split(';'):
            label,u=alt.split('~',1)
            links.append(link(u,label))
    source=''
    if c=='Selección Mensa':
        y='2025' if '2025' in d else '2026'
        source='<p class="award">'+link(mensa25 if y=='2025' else mensa26,'Ficha oficial de Mensa '+y)+'</p>'
    if not cover and isbn:
        cover=f'https://imagessl{isbn[-1]}.casadellibro.com/a/l/s5/{isbn[-2:]}/{isbn}.webp'
    img=''
    if cover:
        assert safe(cover)
        img=f'<img class="cover" src="{E(cover)}" alt="" width="90" height="126" decoding="async" loading="lazy" referrerpolicy="no-referrer">'
    isbook=c in ('Libros','Supervivencia y cómo se hacen las cosas','Ya tengo')
    if img and not isbook:
        figcaption=f'<figcaption>{E(caption)}</figcaption>' if caption else ''
        img=f'<figure class="gift-photo">{img}{figcaption}</figure>'
    if not img and n.startswith('Mind Menders'):
        img='<div class="photo-pending">Foto pendiente de confirmar</div>'
    detail=f'<p class="isbn">ISBN {E(isbn)}{(" · portada de referencia" if owned else "")}</p>' if isbn else ''
    kind=' book-card' if isbook else ' product-card'
    groups[c].append(f'<article class="{kind.strip()}" data-min="{lo}" data-max="{hi}"><div class="topline"><span class="price">{price}</span>{tag}</div><div class="cardbody">{img}<div><h3>{E(n)}</h3><p>{E(d)}</p>{detail}{source}</div></div>'+('<div class="shops">'+''.join(links)+'</div>' if links else '')+'</article>')
nav=''.join(f'<a href="#{ids[c]}">{c if c!="Supervivencia y cómo se hacen las cosas" else "Supervivencia y tecnología cotidiana"}</a>' for c in ids if c in groups)
sections=[]
for i,(c,k) in enumerate(ids.items(),1):
    if c not in groups: continue
    intro=''
    if k=='mensa': intro='<p class="sectionnote">Ganadores y finalistas de la '+link(mensa26,'Selección Mensa Ingenio 2026')+' y '+link(mensa25,'2025')+'. Cada juego tiene su propia ficha y enlace.</p>'
    if k=='ya-tengo': intro='<p class="sectionnote">Para que nadie se gaste dinero en algo que ya tengo.</p>'
    p=' data-owned="true"' if k=='ya-tengo' else ''
    sections.append(f'<section id="{k}"{p}><header class="section"><span>{i:02} /</span><h2>{c}</h2></header>{intro}<div class="grid">{"".join(groups[c])}</div></section>')
page=Path('template.html').read_text().replace('%%NAV%%',nav).replace('%%CARDS%%',''.join(sections))
Path('index.html').write_text(page)

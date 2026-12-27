"""Reads the properties managed from the panel (content/properties/*.json)."""
import json, glob, os, re, unicodedata
HERE=os.path.dirname(os.path.abspath(__file__))
REPO=os.path.dirname(HERE)
PHONE='+34 697 698 609'; TEL='+34697698609'; MAIL='mafe@theaddressibiza.com'
WA_SVG='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>'

OPS={'sale':'For sale','long-term':'Long-term rental','rent':'For rent','holiday':'Holiday rental'}
CATS={'finca':'Fincas','villa':'Villas','apartment':'Apartments','plot':'Plots','commercial':'Commercial'}
# Zone -> (label, map x %, map y %, coordinates)
ZONES={
 'ibiza-town':('Ibiza Town',51,72,'38.908° N · 1.432° E'),
 'marina-botafoch':('Marina Botafoch',52,75,'38.914° N · 1.446° E'),
 'talamanca':('Talamanca',59,68,'38.917° N · 1.457° E'),
 'jesus':('Jesús',57,63,'38.928° N · 1.459° E'),
 'santa-eulalia':('Santa Eulalia',72,50,'38.985° N · 1.534° E'),
 'es-canar':('Es Canar',80,40,'39.000° N · 1.580° E'),
 'san-carlos':('San Carlos',82,29,'39.030° N · 1.555° E'),
 'san-juan':('San Juan',70,15,'39.077° N · 1.512° E'),
 'portinatx':('Portinatx',74,6,'39.110° N · 1.516° E'),
 'san-miguel':('San Miguel',55,15,'39.083° N · 1.443° E'),
 'santa-gertrudis':('Santa Gertrudis',50,45,'38.995° N · 1.430° E'),
 'san-rafael':('San Rafael',39,57,'38.958° N · 1.402° E'),
 'san-antonio':('San Antonio',20,50,'38.980° N · 1.303° E'),
 'cala-conta':('Cala Conta',8,57,'38.964° N · 1.222° E'),
 'cala-carbo':('Cala Carbó',16,74,'38.875° N · 1.233° E'),
 'cala-tarida':('Cala Tarida',12,64,'38.940° N · 1.236° E'),
 'sant-josep':('Sant Josep',25,71,'38.921° N · 1.296° E'),
 'es-cubells':('Es Cubells',30,87,'38.866° N · 1.287° E'),
 'cala-jondal':('Cala Jondal',37,90,'38.866° N · 1.320° E'),
 'playa-den-bossa':('Playa d’en Bossa',50,82,'38.884° N · 1.408° E'),
}

def media(p):
    p=(p or '').strip()
    from urllib.parse import quote
    return quote(p.lstrip('/'))

def load():
    out=[]
    for f in glob.glob(os.path.join(REPO,'content','properties','*.json')):
        d=json.load(open(f,encoding='utf-8'))
        if not d.get('published',True) or not d.get('name'): continue
        slug=os.path.splitext(os.path.basename(f))[0]
        slug=unicodedata.normalize('NFKD',slug).encode('ascii','ignore').decode().lower()
        slug=re.sub(r'[^a-z0-9]+','-',slug).strip('-') or 'property'
        z=ZONES.get(d.get('zone'),(d.get('zone') or 'Ibiza',50,55,''))
        gal=[media(g if isinstance(g,str) else g.get('image','')) for g in (d.get('gallery') or [])]
        gal=[g for g in gal if g]
        hero=media(d.get('hero')) or (gal[0] if gal else '')
        text=[t.strip() for t in (d.get('description') or '').split('\n\n') if t.strip()]
        out.append(dict(slug=slug,order=d.get('order') or 99,name=d['name'],kind=d.get('kind') or 'Property',
            category=d.get('category') or 'villa',op=d.get('operation') or 'sale',opl=OPS.get(d.get('operation'),'For sale'),
            price=d.get('price') or '',note=d.get('price_note') or '',zone=z[0],x=z[1],y=z[2],coords=z[3],
            area=d.get('area') or f"{d.get('kind') or 'Property'} · {z[0]}, Ibiza",
            title=d.get('title') or d['name'],lead=d.get('lead') or '',text=text,
            facts=[(x.get('value',''),x.get('label','')) for x in d.get('facts') or []],
            specs=[(x.get('label',''),x.get('value','')) for x in d.get('features') or []],
            loc=d.get('location') or '',hero_src=hero,gallery=gal,video=media(d.get('video')),
            short=d.get('short') or d.get('lead') or ''))
    out.sort(key=lambda p:(p['order'],p['name']))
    return out

# Bölüm 2, Bölüm 3 ve ek paketlerin sayfa bölümleri: defterlerdeki grafikler, tablolar ve yorumlar.
# Kaynak: bölüm ortak defterde tamamlanmışsa ortak defter, değilse sahibinin kendi defteri.
import nbformat as nbf, pathlib, re, html, base64, struct, io
import pandas as pd
import kritik

BURA = pathlib.Path(__file__).resolve().parent
P2 = BURA.parent
GRAFIK = BURA / "grafik"
REPO = "https://github.com/efulii/datamining/blob/main/proje2/"
COLAB = "https://colab.research.google.com/github/efulii/datamining/blob/main/proje2/"
e = lambda s: html.escape(str(s), quote=True)

def satir_ici(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return re.sub(r'(?<![\w*])\*(?!\s)(.+?)\*(?!\w)', r'<i>\1</i>', s)

def md(s):
    """Basit markdown: paragraf, madde (- / 1.) listeleri, kalın, italik, kod."""
    out, liste, tur = [], [], None
    def bosalt():
        nonlocal liste, tur
        if liste: out.append(f'<{tur}>' + ''.join(f'<li>{x}</li>' for x in liste) + f'</{tur}>')
        liste, tur = [], None
    for blok in re.split(r'\n\s*\n', s.strip()):
        para = []
        satirlar = blok.split('\n'); tb = [l for l in satirlar if l.strip().startswith('|')]
        if tb and len(tb) >= 2:
            once = [l for l in satirlar[:satirlar.index(tb[0])]]
            if once: out.append('<p>' + ' '.join(satir_ici(x.strip()) for x in once) + '</p>')
            hucre = lambda l: [satir_ici(x.strip()) for x in l.strip().strip('|').split('|')]
            govde = [hucre(l) for l in tb[1:] if not re.match(r'^\s*\|[\s:|-]+\|?\s*$', l)]
            out.append('<div class="scroll"><table><tr>' + ''.join(f'<th>{x}</th>' for x in hucre(tb[0])) + '</tr>' +
                       ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in govde) + '</table></div>')
            satirlar = satirlar[satirlar.index(tb[-1]) + 1:]
        for l in satirlar:
            hb = re.match(r'\s*#{2,6}\s+(.*)', l)
            if hb:
                if para: out.append('<p>' + ' '.join(para) + '</p>'); para = []
                bosalt(); out.append(f'<h4 class="ara">{satir_ici(hb.group(1))}</h4>'); continue
            m = re.match(r'\s*(?:(\d+)\.|[-*])\s+(.*)', l)
            if m:
                if para: out.append('<p>' + ' '.join(para) + '</p>'); para = []
                t = 'ol' if m.group(1) else 'ul'
                if tur and tur != t: bosalt()
                tur = t; liste.append(satir_ici(m.group(2)))
            else:
                bosalt(); para.append(satir_ici(l.strip()))
        bosalt()
        if para: out.append('<p>' + ' '.join(para) + '</p>')
    return '\n'.join(out)

def png_boyut(b):
    w, h = struct.unpack('>II', b[16:24]); return w, h

def tablo(o):
    d = o.get('data', {})
    if 'text/html' in d:
        try:
            dfs = pd.read_html(io.StringIO(d['text/html']))
            parca = []
            for df in dfs:
                df.columns = [' · '.join(str(x) for x in c if not str(x).startswith('Unnamed')) if isinstance(c, tuple) else ('' if str(c).startswith('Unnamed') else c) for c in df.columns]
                parca.append(df.to_html(index=False, na_rep='', border=0, escape=True, float_format=lambda x: f'{x:.4g}'))
            return '<div class="scroll">' + ''.join(parca) + '</div>'
        except Exception:
            pass
    if 'text/plain' in d: return f'<pre>{e(d["text/plain"])}</pre>'
    return ''

def bos(s): return s.strip().endswith('…')

def kaynak_sec(ortak_aralik, kendi_desen):
    """Bölüm ortak defterde tamamsa ortak defteri, değilse kendi defterini döndürür."""
    ortak = nbf.read(P2 / 'BIL545_Proje2.ipynb', 4).cells
    i = next((k for k, c in enumerate(ortak) if c.cell_type == 'markdown' and c.source.startswith(ortak_aralik[0])), None)
    j = next((k for k, c in enumerate(ortak) if c.cell_type == 'markdown' and c.source.startswith(ortak_aralik[1])), len(ortak))
    hucre = ortak[i:j] if i is not None else []
    yorum = [c for c in hucre if c.cell_type == 'markdown' and c.source.startswith('**Yorum**')]
    if yorum and all(not bos(c.source) for c in yorum): return hucre, 'BIL545_Proje2.ipynb', 'ortak defter'
    d = sorted(P2.glob(kendi_desen))
    if d: return nbf.read(d[0], 4).cells, d[0].name, 'kendi defteri'
    return None, None, None

def adimlar(hucre, sablon_basliklar, onek):
    """'### ' başlığı yeni adım açar. Bir adımda birden fazla kod + yorum parçası olabilir.
    Defterde hiç başlık yoksa adımlar yorumlara göre bölünür ve adları şablondan gelir."""
    baslikli = any(c.cell_type == 'markdown' and c.source.startswith('### ') for c in hucre)
    ad, cur, n = [], None, 0
    yeni_parca = lambda: dict(gorsel=[], tablo=[], cikti=[], yorum=None)
    for c in hucre:
        s = c.source
        if c.cell_type == 'markdown' and s.startswith('### '):
            satir = s.split('\n', 1); cur = dict(baslik=satir[0][4:].strip(), alt=satir[1].strip() if len(satir) > 1 else '', parca=[]); ad.append(cur); continue
        if c.cell_type == 'markdown' and s.startswith('#### ') and cur is not None:
            satir = s.split('\n', 1); p = yeni_parca(); p['ara'] = satir[0][5:].strip(); p['not'] = satir[1].strip() if len(satir) > 1 else ''
            cur['parca'].append(p); continue
        if c.cell_type == 'code':
            if cur is None:
                if baslikli: continue                      # ilk başlıktan önceki hazırlık hücresi
                b = sablon_basliklar[len(ad)] if len(ad) < len(sablon_basliklar) else (f'Adım {len(ad)+1}', '')
                cur = dict(baslik=b[0], alt=b[1], parca=[]); ad.append(cur)
            elif not baslikli and cur['parca'] and cur['parca'][-1]['yorum'] is not None:
                b = sablon_basliklar[len(ad)] if len(ad) < len(sablon_basliklar) else (f'Adım {len(ad)+1}', '')
                cur = dict(baslik=b[0], alt=b[1], parca=[]); ad.append(cur)
            if not cur['parca'] or cur['parca'][-1]['yorum'] is not None: cur['parca'].append(yeni_parca())
            p = cur['parca'][-1]; son_gorsel = None
            for o in c.outputs:
                if o.output_type == 'stream':
                    t = o.text.strip()
                    if son_gorsel is not None and t.startswith('Grafik'): son_gorsel['alt'] = t; son_gorsel = None
                    elif t: p['cikti'].append(t)
                elif 'image/png' in o.get('data', {}):
                    n += 1; b = base64.b64decode(o['data']['image/png']); ad_ = f'{onek}_{n:02d}.png'
                    (GRAFIK / ad_).write_bytes(b); son_gorsel = dict(dosya=ad_, boyut=png_boyut(b), alt=''); p['gorsel'].append(son_gorsel)
                elif o.get('data'):
                    t = tablo(o); son_gorsel = None
                    if t: p['tablo'].append(t)
        if c.cell_type == 'markdown' and s.startswith('**Yorum**') and cur is not None:
            if not cur['parca']: cur['parca'].append(yeni_parca())
            cur['parca'][-1]['yorum'] = '' if bos(s) else s.replace('**Yorum**', '', 1).replace('*(bu hücreyi silmeyin; ne bulduğunuzu ve bunun ne anlama geldiğini yazın)*', '').strip()
    return ad

def sablon_adimlari(bas, son):
    ortak = nbf.read(P2 / 'BIL545_Proje2.ipynb', 4).cells
    i = next(k for k, c in enumerate(ortak) if c.cell_type == 'markdown' and c.source.startswith(bas))
    j = next((k for k, c in enumerate(ortak) if c.cell_type == 'markdown' and c.source.startswith(son)), len(ortak))
    out = []
    for c in ortak[i:j]:
        if c.cell_type == 'markdown' and c.source.startswith('### '):
            s = c.source.split('\n', 1); out.append((s[0][4:].strip(), s[1].strip() if len(s) > 1 else ''))
    return out, ortak[i].source

BOLUMLER = [
    dict(id='b2', no='Bölüm 2', ad='Aykırı gözlem', kim='Kübra Girit Kopuz', aralik=('# Bölüm 2', '# Bölüm 3'), desen='*Bolum2*'),
    dict(id='b3', no='Bölüm 3', ad='Alt grup analizi ve adillik', kim='Elif Öztürk', aralik=('# Bölüm 3', '# Ek paket 1'), desen='*Bolum3*'),
    dict(id='ek1', no='Ek paket 1', ad='Kümeler ve sınıflandırma', kim='Nurseda Akgül', aralik=('# Ek paket 1', '# Ek paket 2'), desen='*Ek*1_*'),
    dict(id='ek2', no='Ek paket 2', ad='Popüler konular', kim='Alicem Elverdi', aralik=('# Ek paket 2', '## Sonuç'), desen='*Ek*2_*'),
]

def bolum_html(B):
    hucre, dosya, nereden = kaynak_sec(B['aralik'], B['desen'])
    sab, sab_bas = sablon_adimlari(*B['aralik'])
    makale = re.search(r'\*\*Makale:\*\*\s*(.+)', sab_bas)
    h = [f'<section class="band bolum" id="{B["id"]}"><div class="wrap">',
         f'<div class="bbas"><p class="kim">{e(B["no"])} · {e(B["kim"])}</p><h2>{e(B["ad"])}</h2>']
    if hucre is None:
        h.append('<p class="st">Henüz yüklenmedi. Plan (ortak defterdeki şablon):</p></div><div class="box"><ol class="plan">' +
                 ''.join(f'<li><b>{e(t)}</b> {satir_ici(a)}</li>' for t, a in sab) + '</ol></div></div></section>')
        return '\n'.join(h)
    bas = next((c.source for c in hucre if c.cell_type == 'markdown' and c.source.startswith('# ')), sab_bas)
    m = re.search(r'\*\*Makale:\*\*\s*(.+)', bas) or makale
    if m: h.append(f'<p class="st">Makale: {satir_ici(m.group(1).strip())}</p>')
    h.append(f'<div class="links"><a href="{REPO}{e(dosya)}" target="_blank" rel="noopener">Defter · {e(nereden)} ↗</a>'
             f'<a href="{COLAB}{e(dosya)}" target="_blank" rel="noopener">Colab\'da aç ↗</a></div></div>')
    ok = re.search(r'\*\*Okuma notu[^*]*\*\*:?\s*(.+)', bas, re.S)
    if ok and not bos(ok.group(1)): h.append(f'<details class="okuma box"><summary>Okuma notu</summary>{md(ok.group(1))}</details>')
    A = adimlar(hucre, sab, B['id'])
    h.append('<nav class="alt" aria-label="' + e(B['no']) + ' adımları">' + ''.join(f'<a href="#{B["id"]}-{i+1}">{e(re.sub(r"[*]", "", a["baslik"]))}</a>' for i, a in enumerate(A)) + '</nav>')
    for i, a in enumerate(A):
        h.append(f'<article class="adim" id="{B["id"]}-{i+1}"><h3 class="ab">{satir_ici(a["baslik"])}</h3>')
        if a['alt']: h.append(f'<div class="st alt">{md(a["alt"])}</div>')
        h.append(KR.get((B['id'], i + 1), ''))
        for p in a['parca']:
            if p.get('ara'): h.append(f'<h4 class="ara">{satir_ici(p["ara"])}</h4>')
            if p.get('not'): h.append(f'<div class="st alt">{md(p["not"])}</div>')
            for g in p['gorsel']:
                w, hh = g['boyut']
                h.append(f'<figure class="gr"><img src="grafik/{g["dosya"]}" width="{w}" height="{hh}" loading="lazy" alt="{e(a["baslik"])} grafiği">'
                         + (f'<figcaption>{e(g["alt"])}</figcaption>' if g['alt'] else '') + '</figure>')
            if p['tablo'] or p['cikti']:
                acik = '' if p['gorsel'] else ' open'
                h.append(f'<details class="tb"{acik}><summary>Tablolar ve çıktılar ({len(p["tablo"]) + len(p["cikti"])})</summary>'
                         + ''.join(p['tablo']) + ''.join(f'<pre>{e(t)}</pre>' for t in p['cikti']) + '</details>')
            if p['yorum'] is not None:
                h.append(f'<div class="box yorum"><h3>Yorum <small>{e(B["kim"].split()[0])} · defterden</small></h3>{md(p["yorum"]) if p["yorum"] else "<p class=st>Henüz yazılmadı.</p>"}</div>')
        h.append('</article>')
    v = next((c.source for c in hucre if c.cell_type == 'markdown' and c.source.startswith('## Varsayım defteri')), None)
    if v: h.append(f'<details class="box"><summary>Varsayım defteri · {e(B["no"])} satırları</summary>{md(v.split(chr(10), 1)[1])}</details>')
    h.append('</div></section>')
    return '\n'.join(h)

def uret():
    global KR
    KR = kritik.kutular()
    GRAFIK.mkdir(exist_ok=True)
    for f in GRAFIK.glob('*.png'): f.unlink()
    return '\n'.join(bolum_html(B) for B in BOLUMLER) + ortak_html()

ORTAK = [("## Proje 1'den devralınanlar", "Proje 1'den devralınanlar ve düzeltmeler", "Kübra Girit Kopuz"),
         ("## Sonuç ve sınırlılıklar", "Sonuç ve sınırlılıklar", "Barış Refik Aykent"),
         ("## Tez ve araştırma yönleri", "Tez ve araştırma yönleri", "Elif Öztürk"),
         ("## Model kartı", "Model kartı", "Alicem Elverdi"),
         ("## Katkı beyanı", "Katkı beyanı", "herkes"),
         ("## Yapay zekâ beyanı", "Yapay zekâ beyanı", "herkes")]

def ortak_html():
    C = nbf.read(P2 / 'BIL545_Proje2.ipynb', 4).cells
    h = ['<section class="band bolum" id="ortak"><div class="wrap"><div class="bbas"><p class="kim">Ortak bölümler · ekip</p><h2>Devralınanlar, sonuç, tez yönleri, model kartı, beyanlar</h2>',
         '<p class="st">Ortak defterin sonundaki bölümler, defterden olduğu gibi. Taslak olanlar sahibinin onayını bekliyor.</p>',
         f'<div class="links"><a href="{REPO}BIL545_Proje2.ipynb" target="_blank" rel="noopener">Ortak defter ↗</a></div></div>',
         '<nav class="alt" aria-label="Ortak bölümler">' + ''.join(f'<a href="#ortak-{i+1}">{e(ad)}</a>' for i, (_, ad, _) in enumerate(ORTAK)) + '</nav>']
    for i, (bas, ad, kim) in enumerate(ORTAK):
        c = next((c for c in C if c.cell_type == 'markdown' and c.source.startswith(bas)), None)
        if c is None: continue
        govde = c.source.split('\n', 1)[1] if '\n' in c.source else ''
        taslak = 'onayı bekleniyor' in govde
        govde = re.sub(r'\n\*\(Taslak:[^\n]*\)\*\s*$', '', govde.strip())
        rz = '<span class="rz yarim">taslak · onay bekliyor</span>' if taslak else ('<span class="rz yok">boş</span>' if bos(govde) else '<span class="rz ok">tamam</span>')
        h.append(f'<article class="adim" id="ortak-{i+1}"><h3 class="ab">{e(ad)}</h3><p class="st">Sorumlu: {e(kim)} · {rz}</p><div class="box">{md(govde)}</div></article>')
    h.append('</div></section>')
    return '\n'.join(h)

if __name__ == '__main__':
    s = uret(); print(len(s) // 1024, 'KB', sorted(p.name for p in GRAFIK.glob('*.png')))

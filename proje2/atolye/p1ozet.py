# "Proje 1'in sonucu" sayfası için veri: Proje 1 birleşik defterinin çıktılarından + kat dışı tahminler.
# Çıktı: p1.json (sayfa fetch ile okur). Sayılar defterden okunur, elle yazılmaz.
import nbformat as nbf, pathlib, json, re, io
import pandas as pd, numpy as np

BURA = pathlib.Path(__file__).resolve().parent
KOK = BURA.parents[1]
nb = nbf.read(KOK / 'proje1' / 'BIL545_Proje1_Birlesik.ipynb', 4).cells

def cikti(baslangic):
    """Başlığı verilen markdown'dan sonraki ilk kod hücresinin bütün metin/tablo çıktıları."""
    i = next(k for k, c in enumerate(nb) if c.cell_type == 'markdown' and c.source.startswith(baslangic))
    for c in nb[i + 1:]:
        if c.cell_type == 'code': return c.outputs
    return []

# 2.1 model karşılaştırması: "ad  makro F1 = x ± s" satırları + eğitim F1 tablosu
o = cikti('### 2.1 Model karşılaştırması')
metin = '\n'.join(x.get('text', '') for x in o if x.output_type == 'stream')
modeller = [dict(ad=m[0].strip(), f1=float(m[1]), std=float(m[2])) for m in re.findall(r'^(.+?)\s+makro F1 = ([\d.]+) ± ([\d.]+)', metin, re.M)]
tab = next(x for x in o if x.output_type in ('display_data', 'execute_result') and 'egitim_makro_F1' in x.get('data', {}).get('text/plain', ''))
egitim = {l.split('  ')[0].strip(): float(l.split()[-3]) for l in tab['data']['text/plain'].splitlines()[2:] if l.strip()}
for m in modeller: m['egitim'] = egitim.get(m['ad'])

# 1.5 sızıntı deneyi: satıra göre / ev sahibine göre (Pipeline içinde)
o = cikti('### 1.5 Sızıntı deneyi')
metin = '\n'.join(x.get('text', '') for x in o if x.output_type == 'stream')
sizinti = {}
for ad, bolme, f in re.findall(r'^(Lojistik regresyon|Karar ağacı) · ön işleme Pipeline içinde · (satıra|ev sahibine) göre\s+f1_macro = ([\d.]+)', metin, re.M):
    sizinti.setdefault(ad, {})[bolme] = float(f)

# 2.3 iyimser yanlılık tablosu
o = cikti('### 2.3 Optimist yanlılık')
t = next(x for x in o if 'text/plain' in x.get('data', {}))['data']['text/plain']
yanlilik = [dict(ad=re.sub(r'\s{2,}.*', '', l).strip(), rapor=float(l.split()[-3]), gercek=float(l.split()[-2]))
            for l in t.splitlines()[2:] if re.search(r'\d\.\d{3}\s+\d\.\d{3}\s+-?\d\.\d{3}\s*$', l)]

# E1.3 öznitelik önemi (Gini ve testte permütasyon)
o = cikti('### E1.3 Öznitelik önemi')
h = next(x for x in o if 'text/html' in x.get('data', {}) and 'perm_test' in x['data']['text/html'])
df_on = pd.read_html(io.StringIO(h['data']['text/html']), index_col=0)[0]
onem = [dict(ad=i, gini=round(float(r['gini']), 4), perm=round(float(r['perm_test']), 4), std=round(float(r['perm_test_std']), 4))
        for i, r in df_on.iterrows()]

# 1.1 künye ve kat dışı tahminler
ham = next(x.get('text', '') for c in nb for x in getattr(c, 'outputs', []) if 'Satır × sütun' in x.get('text', ''))
HAM = int(re.search(r'Satır × sütun: ([\d,]+)', ham).group(1).replace(',', ''))
# Veri depoda değil: ortak defterin "Proje 1'den devralınanlar" hücresinin ürettiği dosya buraya kopyalanır (git'e girmez)
veri = pd.read_csv(BURA / '.yerel' / 'p1_temiz_veri.csv')
cikti_p1 = dict(modeller=modeller, sizinti=sizinti, yanlilik=yanlilik, onem=onem,
                oof=veri['p1_oof_tahmin'].astype(int).tolist(), min_gece=veri['minimum_nights'].astype(int).tolist(),
                kunye=dict(ham_ilan=HAM, ilan=len(veri), ev_sahibi=int(veri['host_id'].nunique()), ilce=int(veri['ilce_ham'].nunique()),
                           medyan=float(veri['fiyat'].median()), en_yuksek=float(veri['fiyat'].max()), sinirlar=[2750, 5100]))
json.dump(cikti_p1, open(BURA / 'p1.json', 'w'), ensure_ascii=False, separators=(',', ':'))

if __name__ == '__main__':
    print(len(modeller), modeller[-2:], sizinti, yanlilik, onem[:3], cikti_p1['kunye'])

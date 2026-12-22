# Proje 2 teslim durumu: depodaki defterlere bakıp yönergedeki zorunlu parçaları kontrol eder.
# Çıktı: atölye sayfasındaki "Teslim durumu" sekmesinin HTML'i (yap.py bunu sayfaya yerleştirir).
import nbformat as nbf, subprocess, re, html, datetime, pathlib

KOK = pathlib.Path(__file__).resolve().parents[2]          # depo kökü
P2 = KOK / "proje2"
git = lambda *a: subprocess.check_output(["git", "-C", str(KOK), *a]).decode().strip()

def son_degisiklik(yol):
    s = git("log", "-1", "--format=%ad|%an", "--date=format:%d.%m.%Y %H:%M", "--", str(yol))
    return s.split("|") if s else ["–", "–"]

ortak = nbf.read(P2 / "BIL545_Proje2.ipynb", 4)
C = ortak.cells
bos = lambda s: s.strip().endswith("…") or s.strip() == ""
def bul(baslik):                                            # başlıkla başlayan hücrenin sırası
    for i, c in enumerate(C):
        if c.cell_type == "markdown" and c.source.lstrip().startswith(baslik): return i
    return None
def aralik(bas, son):                                       # iki başlık arasındaki hücreler
    i, j = bul(bas), (bul(son) if son else len(C))
    return C[i:j] if i is not None else []

def bolum_durumu(hucreler):
    """Yorum hücresi dolu mu, kod çalışmış mı, hata var mı."""
    yorum = [c for c in hucreler if c.cell_type == "markdown" and c.source.startswith("**Yorum**")]
    kod = [c for c in hucreler if c.cell_type == "code"]
    dolu = sum(not bos(c.source) for c in yorum)
    calisti = sum(bool(c.outputs) or c.get("execution_count") is not None for c in kod if c.source.strip() not in ("# Kodunuz", ""))
    gercek = sum(c.source.strip() not in ("# Kodunuz", "") for c in kod)
    hata = sum(any(o.output_type == "error" for o in c.outputs) for c in kod)
    okuma = next((c.source for c in hucreler if "Okuma notu" in c.source), None)
    return dict(yorum=(dolu, len(yorum)), kod=(calisti, gercek, len(kod)), hata=hata,
                okuma=None if okuma is None else not okuma.strip().endswith("…"))

def kendi_defteri(desen):
    d = sorted(P2.glob(desen))
    if not d: return None
    nb = nbf.read(d[0], 4)
    yorum = [c for c in nb.cells if c.cell_type == "markdown" and c.source.startswith("**Yorum**")]
    hata = sum(any(o.output_type == "error" for o in c.outputs) for c in nb.cells if c.cell_type == "code")
    tarih, kim = son_degisiklik(d[0])
    return dict(ad=d[0].name, yorum=sum(not bos(c.source) for c in yorum), yorum_n=len(yorum), hata=hata, tarih=tarih,
                varsayim=any(c.source.startswith("## Varsayım defteri") for c in nb.cells))

metin = lambda bas: (C[bul(bas)].source if bul(bas) is not None else "")
katki, ai, kaynak, varsayim = metin("## Katkı beyanı"), metin("## Yapay zekâ beyanı"), metin("## Kaynaklar"), metin("## Varsayım defteri")
grup = metin("## Grup bilgisi")
UYE = {"Barış": "Barış", "Kübra": "Kübra", "Elif": "Elif", "Nurseda": "Nurseda", "Alicem": "Alicem"}
def isim_var(metin_, ad): return ad in metin_ or (ad == "Alicem" and "Cem" in metin_)

# Parçalar: (ad, sorumlu, ortak defterdeki aralık, kendi defteri deseni, makale yazarı)
PARCALAR = [
    ("Bölüm 1 · Kümeleme", "Barış", ("# Bölüm 1", "# Bölüm 2"), "*Bolum1*", "Ben-Hur"),
    ("Bölüm 2 · Aykırı gözlem", "Kübra", ("# Bölüm 2", "# Bölüm 3"), "*Bolum2*", "Liu"),
    ("Bölüm 3 · Alt grup ve adillik", "Elif", ("# Bölüm 3", "# Ek paket 1"), "*Bolum3*", "Mehrabi"),
    ("Ek paket 1 · Kümeler ve sınıflandırma", "Nurseda", ("# Ek paket 1", "# Ek paket 2"), "*Ek*1_*", None),
    ("Ek paket 2 · Popüler konular", "Alicem", ("# Ek paket 2", "## Sonuç"), "*Ek*2_*", None),
]
satirlar = []
for ad, kim, (b, s), desen, yazar in PARCALAR:
    o, k = bolum_durumu(aralik(b, s)), kendi_defteri(desen)
    tamam_ortak = o["yorum"][1] and o["yorum"][0] == o["yorum"][1] and o["kod"][0] == o["kod"][2] and not o["hata"]
    if tamam_ortak: d, sinif = "Ortak defterde", "ok"
    elif k and k["yorum"] == k["yorum_n"] and k["yorum_n"]: d, sinif = "Kendi defterinde hazır, ortak deftere taşınmadı", "yarim"
    elif k: d, sinif = "Kendi defterinde sürüyor", "yarim"
    else: d, sinif = "Başlanmadı / yüklenmedi", "yok"
    satirlar.append(dict(ad=ad, kim=kim, durum=d, sinif=sinif, o=o, k=k,
                         katki=isim_var(katki, kim), ai=isim_var(ai, kim),
                         kaynak=(yazar in kaynak) if yazar else None,
                         varsayim=(ad.split(" ·")[0] + ":" in varsayim) or (ad.split(" ·")[0] + " satır" in varsayim)))

ORTAK = [  # (parça, sorumlu, dolu mu)
    ("Grup bilgisi", "Barış (birleştirme)", "Üye 1 | |" not in grup.replace("| Üye 1 |", "Üye 1 |")),
    ("Proje 1'den devralınanlar ve düzeltmeler (%10)", "Kübra", not bos(metin("## Proje 1'den devralınanlar"))),
    ("Sonuç ve sınırlılıklar", "Barış (birleştirme)", not bos(metin("## Sonuç ve sınırlılıklar"))),
    ("Model kartı", "Alicem", not re.search(r"\| Amaç \| \|", metin("## Model kartı"))),
    ("Tez ve araştırma yönleri (%5)", "Elif", not bos(metin("## Tez ve araştırma"))),
]
TASLAK = {"Proje 1'den devralınanlar ve düzeltmeler (%10)": metin("## Proje 1'den devralınanlar"), "Tez ve araştırma yönleri (%5)": metin("## Tez ve araştırma"), "Sonuç ve sınırlılıklar": metin("## Sonuç ve sınırlılıklar")}
kodlar = [c for c in C if c.cell_type == "code" and c.source.strip() not in ("# Kodunuz", "")]
sirali = [c.execution_count for c in kodlar]
tumu = all(c.get("execution_count") is not None for c in kodlar) and not any(any(o.output_type == "error" for o in c.outputs) for c in kodlar)
ardisik = all(isinstance(x, int) for x in sirali) and sirali == sorted(sirali)
veri_depoda = any((P2 / "veri").glob("*.csv"))

def rozet(v, ok="var", yok="eksik", na="–"):
    if v is None: return f'<span class="rz na">{na}</span>'
    return f'<span class="rz {"ok" if v else "yok"}">{ok if v else yok}</span>'

def uret():
    e = html.escape
    tamam = sum(r["sinif"] == "ok" for r in satirlar) + sum(x[2] and "onayı bekleniyor" not in TASLAK.get(x[0], "") for x in ORTAK)
    toplam = len(satirlar) + len(ORTAK)
    son = git("log", "-1", "--format=%h · %ad · %an", "--date=format:%d.%m.%Y %H:%M", "--", "proje2")
    h = [f'<div class="figs"><div class="f1 k"><small>Tamamlanan parça</small><b>{tamam} / {toplam}</b><i>ortak defterde</i></div>'
         f'<div class="f1"><small>Ortak defter baştan sona</small><b>{"çalışıyor" if tumu and ardisik else "çalışmadı"}</b><i>Tümünü çalıştır kuralı</i></div>'
         f'<div class="f1"><small>Son yükleme (proje2)</small><b style="font-size:18px">{e(son.split(" · ")[1])}</b><i>{e(son.split(" · ")[2])} · {e(son.split(" · ")[0])}</i></div></div>']
    h.append('<h3 style="margin-top:18px">Bölümler</h3><div class="scroll"><table class="durum"><thead><tr><th>Parça</th><th>Sorumlu</th><th>Durum</th><th>Kendi defteri</th><th>Ortak defter</th><th>Okuma</th><th>Varsayım</th><th>Katkı</th><th>YZ</th><th>Kaynak</th></tr></thead><tbody>')
    for r in satirlar:
        k, o = r["k"], r["o"]
        kd = f'{e(k["ad"].replace("BIL545_Proje2_", "").replace(".ipynb", ""))}<br><small>{k["yorum"]}/{k["yorum_n"]} yorum{" · varsayım" if k["varsayim"] else ""} · {e(k["tarih"])}{" · HATA" if k["hata"] else ""}{" · dosya adında “(1)”" if "(1)" in k["ad"] else ""}</small>' if k else '<small>yok</small>'
        od = f'{o["yorum"][0]}/{o["yorum"][1]} yorum · {o["kod"][0]}/{o["kod"][2]} kod{" · " + str(o["hata"]) + " hata" if o["hata"] else ""}'
        h.append(f'<tr><td><b>{e(r["ad"])}</b></td><td>{e(r["kim"])}</td><td><span class="rz {r["sinif"]}">{e(r["durum"])}</span></td><td>{kd}</td><td>{od}</td>'
                 f'<td>{rozet(o["okuma"]) if o["okuma"] is not None else rozet(None)}</td><td>{rozet(r["varsayim"])}</td><td>{rozet(r["katki"])}</td><td>{rozet(r["ai"])}</td><td>{rozet(r["kaynak"])}</td></tr>')
    h.append('</tbody></table></div><h3 style="margin-top:18px">Ortak parçalar</h3><div class="scroll"><table class="durum"><thead><tr><th>Parça</th><th>Sorumlu</th><th>Durum</th></tr></thead><tbody>')
    for ad, kim, dolu in ORTAK:
        taslak = dolu and "onayı bekleniyor" in TASLAK.get(ad, "")
        rz, yz = ("yarim", "taslak · onay bekliyor") if taslak else (("ok", "dolu") if dolu else ("yok", "boş"))
        h.append(f'<tr><td><b>{e(ad)}</b></td><td>{e(kim)}</td><td><span class="rz {rz}">{yz}</span></td></tr>')
    h.append('</tbody></table></div><h3 style="margin-top:18px">Teslim kuralları (yönerge 3.2–3.3)</h3><ul class="kural">')
    kurallar = [
        (tumu and ardisik, "Ortak defter Çalışma Zamanı → Tümünü çalıştır ile baştan sona hatasız çalışıyor",
         "Bazı kod hücreleri çalıştırılmamış ya da sırasız. Birleştirmeden sonra ortak defter Colab'da baştan sona bir kez çalıştırılmalı."),
        (all(r["katki"] for r in satirlar), "Katkı beyanında beş üyenin satırı var",
         "Eksik satırlar: " + ", ".join(r["kim"] for r in satirlar if not r["katki"]) + ". Katkı puanı bu beyana ve commit geçmişine göre veriliyor."),
        (all(r["ai"] for r in satirlar), "Yapay zekâ beyanında beş üyenin satırı var",
         "Eksik: " + ", ".join(r["kim"] for r in satirlar if not r["ai"]) + ". Kullanmayan “Kullanılmadı” yazmalı; beyan edilmemiş kullanım dürüstlük ihlali sayılıyor."),
        (all(r["varsayim"] for r in satirlar[:3]), "Varsayım defterinde üç bölümün satırları var",
         "Eksik: " + ", ".join(r["ad"].split(" ·")[0] for r in satirlar[:3] if not r["varsayim"]) + "."),
        (all(r["kaynak"] for r in satirlar[:3]), "Kaynaklarda üç bölümün makalesi var",
         "Eksik makale: " + ", ".join(r["ad"].split(" ·")[0] for r in satirlar[:3] if not r["kaynak"]) + "."),
        (not veri_depoda, "Veri depoya konmamış",
         "proje2/veri/ içinde CSV var. Taslak depoda sorun değil; resmi depoya (Uskudar-Universitesi) veri dosyaları konmamalı, yalnız indirme adımı kalmalı."),
    ]
    for ok, iyi, kotu in kurallar:
        h.append(f'<li><span class="rz {"ok" if ok else "yok"}">{"tamam" if ok else "eksik"}</span> {e(iyi if ok else kotu)}</li>')
    h.append(f'</ul><p class="st" style="margin-top:12px">Anlık görüntü: {datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).strftime("%d.%m.%Y %H:%M")} · efulii/datamining, proje2/ · Sayfa GitHub\'a kendi bağlanamıyor (tarayıcı güvenliği); durum <code>proje2/atolye/durum.py</code> ile depodan okunup sayfaya yazılıyor. Güncellemek için Claude\'a “durumu güncelle” demen yeterli.</p>')
    return "\n".join(h)

if __name__ == "__main__":
    for r in satirlar: print(r["ad"], "|", r["durum"], "| katkı", r["katki"], "ai", r["ai"], "kaynak", r["kaynak"], "vars", r["varsayim"], r["o"])
    print([(a, d) for a, _, d in ORTAK], "tümü", tumu, ardisik, "veri", veri_depoda)

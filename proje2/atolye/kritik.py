# Her bölümün kritik kodu: ortak defterden birebir alınan kısa parçalar + ne işe yaradığı, neden kritik olduğu.
# Hocanın Proje 1 geri bildirimi: "sunumda koda da yer verin". Parçalar defterden okunur, elle kopyalanmaz.
import nbformat as nbf, pathlib, html

P2 = pathlib.Path(__file__).resolve().parent.parent
e = lambda s: html.escape(str(s), quote=False)

# (bölüm, adım no [1'den], başlık, hücrenin ilk satırı, [(başlangıç satırı, bitiş satırı), ...], ne işe yarar, neden kritik)
KRITIK = [
    ("b1", "11", "Hopkins: %1–99 kutusu, titreşim ve sıfır modeli", "# 1.1 Hopkins",
     [("def hopkins", "return np.mean(H), np.std(H)"), ("titret = lambda", "karistir = lambda")],
     "Verinin kümelenmeye eğilimini ölçer: kutuya rastgele atılan noktaların en yakın ilana uzaklığını (u), ilanların birbirine uzaklığıyla (w) karşılaştırır. Aynı ölçü, sütunları ayrı ayrı karıştırılmış veride de hesaplanır (H₀).",
     "Ders kitabındaki formül bu veride her durumda 1,000 verdi, karıştırılmış veride bile. Rastgele noktaları %1–99 aralığından çekmek, aynı satırlara küçük titreşim eklemek ve H₀ ile kıyaslamak olmasaydı bölümün ilk sonucu (\"veri çok kümeli\") yanlış olurdu."),
    ("b1", "12", "Ben-Hur kararlılığı: k seçimi", "# 1.2 k seçimi",
     [("def jaccard", "return n11 / (A + B - n11)"), ("for k in K_ARALIK:", "kararlilik[k] = np.array(benzerlik)")],
     "Her k için ilanların iki ayrı %80'lik alt örneğini kümeler ve ikisinde de bulunan ilanlarda iki bölmenin ne kadar örtüştüğünü (çift sayımlı Jaccard) ölçer; 50 kez tekrarlar.",
     "k=4 kararı buna dayanıyor ve bölümün makaleye dayanan kararı bu. Dirsek yöntemi net bir k göstermedi; kararlılık k=3'ün iki tepeli (kararsız), k≥5'in dağınık olduğunu gösterdi."),
    ("b2", 1, "Üç aykırılık sıralaması", "# ---- Birleştirme notu",
     [("IF_TOHUM = ", "skor_lof = skor_lof_tum[LOF_ANA_K]")],
     "Aynı uzayda (fiyat, yapı, konaklama süresi, konum) üç sıralama üretir: Isolation Forest (5 tohumun ortalaması), LOF (k=50) ve karşılaştırma için tek değişkenli fiyat kuralı.",
     "Isolation Forest rastgele olduğu için tek tohum yanıltıcı olurdu. LOF'ta k, birebir aynı noktada duran en büyük ilan yığınından büyük seçilmezse yerel yoğunluk sonsuza gider; veride yüzlerce aynı ilan var."),
    ("b2", 3, "Aykırılık yalnız eğitim katında", "# 2.3 (a)",
     [("def egitimde_skor", "raise ValueError(yontem)"), ('elif kurulum.startswith("Çıkar"):', "m = clone(hat).fit(X.iloc[tr][tut]")],
     "Aykırılık skoru ve \"en aykırı %1\" eşiği her katta yalnız eğitim ilanlarıyla hesaplanır; en aykırılar eğitimden çıkarılır, test katına dokunulmaz.",
     "Skor bütün veride hesaplansaydı test ilanları da \"kim aykırı\" kararına katılırdı ve 2.3'ün sonucu sızıntıyla iyimser çıkardı."),
    ("b3", 2, "Adillik ölçütleri ve taban oranı", "# ---- 3.1 (b)",
     [("# Demografik eşitlik", "for g in SIRA[boyut]])})")],
     "25 test katının her birinde, her boyut için üç adillik farkını (seçim oranı, TPR, TPR ile FPR birlikte) ve grupların gerçek pahalı oranı (taban oranı) farkını hesaplar.",
     "Bölümün ana bulgusu (süper ev sahibinde fırsat eşitliği farkı 0,263) buradan geliyor. Taban oranı farkını yan yana koymak, farkın modelden mi yoksa verinin kendisinden mi geldiğini ayırmayı sağlıyor."),
    ("b3", 4, "Gruba göre eşik: kaydırma eğitimde seçilir", "# ---- 3.3",
     [("ic_cv = list(", "deltalar[g] = DELTA[int(np.argmin(fark))]")],
     "Her gruba ayrı bir kaydırma (δ) seçer: eğitim katı kendi içinde ev sahibine göre 3'e bölünür, iç tahminlerle her grubun TPR'sini genel TPR'ye en yakın yapan δ bulunur, sonra dış test katına uygulanır.",
     "δ test katında seçilseydi adillik iyileşmesi iyimser olurdu. Bu düzen sayesinde 0,263 → 0,043 sonucu ve bedeli (makro F1 −0,011) güvenilir."),
    ("ek1", 2, "Kümeleme hattın içinde", "# ======================================================================================\n# E1.2",
     [("class KumeSutunu", 'hat_kume = Pipeline([("kume_ekle"')],
     "Kümelemeyi modelin hattına ilk adım olarak koyar: her katta kümeler yalnız eğitim ilanlarıyla kurulur, test ilanları bu kümelere atanır ve \"kume\" sütunu modele girer.",
     "Bölüm 1'in bütün veriyle kurduğu kümeleri doğrudan kullanmak test ilanlarının bilgisini modele sızdırırdı. Hattın içinde kurulan kümeler Bölüm 1'dekilerle %99,4 aynı çıktı, yani sızıntısız düzen sonucu bozmadan kuruldu."),
    ("ek1", 2, "Nadeau–Bengio düzeltilmiş t testi", "# ======================================================================================\n# E1.2",
     [("def nadeau_bengio", "return t, 2 * stats.t.sf(abs(t), J - 1)")],
     "Aynı 25 bölmedeki iki modelin farkını test eder; farkların varyansını bölmelerin örtüşmesine göre büyütür.",
     "25 bölmenin eğitim kümeleri büyük ölçüde örtüştüğü için sıradan t testi onları bağımsız sayar ve küçük farkları \"anlamlı\" gösterirdi."),
    ("ek2", 2, "Permütasyon önemi test katında", "# =====================================================================\n# E2.1 (a)",
     [("for k, (tr, te) in enumerate(E2_BOLMELER):", "kat_onem.append(")],
     "Her katta modeli eğitim kısmında kurar; önemi, test kısmında bir sütun karıştırılınca makro F1'in ne kadar düştüğüyle ölçer. İki rastgele kontrol sütunu da modele eklenir.",
     "Gini önemi eğitim verisinde ölçüldüğü için iyimserdir. Test katında ölçülen önem ve rastgele sütunlardan oluşan eşik, \"ev sahibi girdileri gürültü düzeyinde\" sonucunu mümkün kılıyor."),
    ("ek2", 2, "Vekil testi: ev sahibine göre bölünmüş AUC", "# =====================================================================\n# E2.1 (d)",
     [("#  - Model: HistGradientBoosting", "#  - Ölçüt: test katında ROC AUC"), ("def auc_cv", "return np.mean(s), np.std(s)")],
     "En önemli özniteliklerin bir ev sahibi grubunu (ör. süper ev sahibi) tek başına ne kadar ayırt ettiğini, ev sahibine göre bölünmüş 5 katta AUC ile ölçer.",
     "Ev sahibine göre bölünmeseydi model aynı ev sahibinin ilanlarını tanıyarak yüksek AUC alırdı. \"En az konaklama süper ev sahibini 0,748 AUC ile ele veriyor\" sonucu bu ayrımla anlam kazanıyor."),
]

def _parca(kaynak, bas, son):
    s = kaynak.splitlines()
    i = next(k for k, l in enumerate(s) if l.strip().startswith(bas.strip()))
    j = next(k for k in range(i, len(s)) if s[k].strip().startswith(son.strip()))
    return '\n'.join(s[i:j + 1])

def kutular():
    """{(bölüm, adım): html} — adım: Bölüm 1 için '11'/'12', diğerleri için 1'den başlayan adım sırası."""
    C = nbf.read(P2 / 'BIL545_Proje2.ipynb', 4).cells
    out = {}
    for bol, adim, baslik, hucre, araliklar, ne, neden in KRITIK:
        kaynak = next(c.source for c in C if c.cell_type == 'code' and c.source.startswith(hucre))
        kod = '\n    # …\n'.join(_parca(kaynak, a, b) for a, b in araliklar)
        out.setdefault((bol, adim), []).append(
            f'<div class="box kritik"><h3>Kritik kod · {e(baslik)}</h3><pre><code>{e(kod)}</code></pre>'
            f'<p><b>Ne işe yarar?</b> {e(ne)}</p><p><b>Neden kritik?</b> {e(neden)}</p></div>')
    return {k: ''.join(v) for k, v in out.items()}

if __name__ == '__main__':
    for k, v in kutular().items(): print(k, len(v))

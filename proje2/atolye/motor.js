// Kümeleme atölyesi hesap motoru: k-ortalamalar (ağırlıklı, k-means++), Hopkins, Ben-Hur kararlılığı, Cramér's V.
// scikit-learn'deki adımları izler; tohum sabit olduğu için aynı ayar her zaman aynı sonucu verir.
(function (root) {
  function rng(seed) { // mulberry32
    let a = seed >>> 0;
    const f = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    f.normal = () => { let u = 0, v = 0; while (u === 0) u = f(); v = f(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
    return f;
  }
  // Ham sütunlardan (X[j][i]) dönüştürülmüş satır matrisi: Float64Array n*d
  function hazirla(X, sutunlar, olcek) {
    const n = X[0].length, d = sutunlar.length, Z = new Float64Array(n * d);
    for (let j = 0; j < d; j++) {
      const c = X[sutunlar[j]]; let s = 0, s2 = 0;
      for (let i = 0; i < n; i++) { let v = c[i]; if (olcek === 'log') v = Math.log1p(Math.max(v, 0)); Z[i * d + j] = v; s += v; s2 += v * v; }
      if (olcek !== 'yok') { const m = s / n, sd = Math.sqrt(Math.max(s2 / n - m * m, 1e-12)); for (let i = 0; i < n; i++) Z[i * d + j] = (Z[i * d + j] - m) / sd; }
    }
    return { Z, n, d };
  }
  // Aynı satırları birleştir: benzersiz satırlar + her ilanın hangi satıra düştüğü
  function tekille(M) {
    const { Z, n, d } = M, harita = new Map(), idx = new Int32Array(n), U = [];
    for (let i = 0; i < n; i++) {
      let key = ''; for (let j = 0; j < d; j++) key += Z[i * d + j].toFixed(6) + ',';
      let u = harita.get(key); if (u === undefined) { u = harita.size; harita.set(key, u); for (let j = 0; j < d; j++) U.push(Z[i * d + j]); }
      idx[i] = u;
    }
    return { U: Float64Array.from(U), m: harita.size, d, idx };
  }
  function d2(A, i, B, j, d) { let s = 0; for (let t = 0; t < d; t++) { const x = A[i * d + t] - B[j * d + t]; s += x * x; } return s; }
  // Ağırlıklı k-ortalamalar: P (m*d), w (m), k; en iyi inertia'lı başlangıcı döndürür
  function kmeans(P, m, d, w, k, nInit, seed, maxIter = 100) {
    const r = rng(seed); let best = null;
    const act = []; let W = 0; for (let i = 0; i < m; i++) if (w[i] > 0) { act.push(i); W += w[i]; }
    for (let run = 0; run < nInit; run++) {
      const C = new Float64Array(k * d), D = new Float64Array(m).fill(Infinity);
      // k-means++: ilk merkez ağırlıkla rastgele, sonrakiler uzaklık² × ağırlık ile
      let t = r() * W, first = act[act.length - 1]; for (const i of act) { t -= w[i]; if (t <= 0) { first = i; break; } }
      for (let j = 0; j < d; j++) C[j] = P[first * d + j];
      for (let c = 1; c < k; c++) {
        let S = 0; for (const i of act) { const v = d2(P, i, C, c - 1, d); if (v < D[i]) D[i] = v; S += D[i] * w[i]; }
        let u = r() * S, pick = act[act.length - 1]; for (const i of act) { u -= D[i] * w[i]; if (u <= 0) { pick = i; break; } }
        for (let j = 0; j < d; j++) C[c * d + j] = P[pick * d + j];
      }
      const lab = new Int32Array(m).fill(-1); let inertia = 0;
      for (let it = 0; it < maxIter; it++) {
        let degisti = 0; inertia = 0;
        for (const i of act) { let bi = 0, bv = Infinity; for (let c = 0; c < k; c++) { const v = d2(P, i, C, c, d); if (v < bv) { bv = v; bi = c; } } if (lab[i] !== bi) { lab[i] = bi; degisti++; } inertia += bv * w[i]; }
        const S = new Float64Array(k * d), N = new Float64Array(k);
        for (const i of act) { const c = lab[i]; N[c] += w[i]; for (let j = 0; j < d; j++) S[c * d + j] += P[i * d + j] * w[i]; }
        for (let c = 0; c < k; c++) if (N[c] > 0) for (let j = 0; j < d; j++) C[c * d + j] = S[c * d + j] / N[c];
        if (!degisti && it) break;
      }
      if (!best || inertia < best.inertia) best = { lab, C, inertia };
    }
    return best;
  }
  // Çift sayımlı Jaccard: aynı kümede olan çiftlerin örtüşmesi; c = ortak ağırlık
  function jaccard(a, b, c, m, k) {
    const T = new Float64Array(k * k), A = new Float64Array(k), B = new Float64Array(k);
    for (let i = 0; i < m; i++) if (c[i] > 0) { T[a[i] * k + b[i]] += c[i]; A[a[i]] += c[i]; B[b[i]] += c[i]; }
    const ch = x => x * (x - 1) / 2; let n11 = 0, sa = 0, sb = 0;
    for (const v of T) n11 += ch(v); for (const v of A) sa += ch(v); for (const v of B) sb += ch(v);
    return n11 / (sa + sb - n11);
  }
  // Ben-Hur vd. (2002): iki %80'lik alt örnek, ayrı ayrı kümele, ortak ilanlarda Jaccard
  function kararlilik(T, k, tekrar, seed, nInit = 2) {
    const r = rng(seed), n = T.idx.length, out = [];
    for (let t = 0; t < tekrar; t++) {
      const a = new Float64Array(T.m), b = new Float64Array(T.m), c = new Float64Array(T.m);
      for (let i = 0; i < n; i++) { const x = r() < 0.8, y = r() < 0.8, u = T.idx[i]; if (x) a[u]++; if (y) b[u]++; if (x && y) c[u]++; }
      const la = kmeans(T.U, T.m, T.d, a, k, nInit, (r() * 1e9) | 0).lab, lb = kmeans(T.U, T.m, T.d, b, k, nInit, (r() * 1e9) | 0).lab;
      out.push(jaccard(la, lb, c, T.m, k));
    }
    return out;
  }
  function yuzdelik(a, p) { const s = Float64Array.from(a).sort(), h = (s.length - 1) * p / 100, lo = Math.floor(h); return s[lo] + (s[Math.min(lo + 1, s.length - 1)] - s[lo]) * (h - lo); }
  // Hopkins: H = Σu^p/(Σu^p+Σw^p); p = 1 (bizim sürüm) ya da d (ders kitabı). En yakın komşu kaba kuvvetle.
  function hopkins(M, o) {
    const { n, d } = M, r = rng(o.seed || 42); let Z = M.Z;
    if (o.titret) { Z = Float64Array.from(Z); for (let j = 0; j < d; j++) { let s = 0, s2 = 0; for (let i = 0; i < n; i++) { s += Z[i * d + j]; s2 += Z[i * d + j] ** 2; } const sd = Math.sqrt(Math.max(s2 / n - (s / n) ** 2, 0)); for (let i = 0; i < n; i++) Z[i * d + j] += r.normal() * 0.01 * sd; } }
    if (o.karistir) { const Y = new Float64Array(n * d); for (let j = 0; j < d; j++) { const p = Array.from({ length: n }, (_, i) => i); for (let i = n - 1; i > 0; i--) { const q = (r() * (i + 1)) | 0; [p[i], p[q]] = [p[q], p[i]]; } for (let i = 0; i < n; i++) Y[i * d + j] = Z[p[i] * d + j]; } Z = Y; }
    const lo = [], hi = [];
    for (let j = 0; j < d; j++) { const c = new Float64Array(n); for (let i = 0; i < n; i++) c[i] = Z[i * d + j]; lo.push(o.kutu ? yuzdelik(c, 1) : Math.min(...c)); hi.push(o.kutu ? yuzdelik(c, 99) : Math.max(...c)); }
    const p = o.us ? d : 1, m = o.m || 400, Hs = [], q = new Float64Array(d);
    for (let t = 0; t < (o.tekrar || 3); t++) {
      let U = 0, Wd = 0;
      for (let s = 0; s < m; s++) {
        const a = (r() * n) | 0; let bw = Infinity; for (let i = 0; i < n; i++) if (i !== a) { const v = d2(Z, a, Z, i, d); if (v < bw) bw = v; }
        for (let j = 0; j < d; j++) q[j] = lo[j] + r() * (hi[j] - lo[j]);
        let bu = Infinity; for (let i = 0; i < n; i++) { const v = d2(q, 0, Z, i, d); if (v < bu) bu = v; }
        U += Math.sqrt(bu) ** p; Wd += Math.sqrt(bw) ** p;
      }
      Hs.push(U / (U + Wd));
    }
    const mean = Hs.reduce((x, y) => x + y) / Hs.length;
    return { H: mean, sd: Math.sqrt(Hs.reduce((x, y) => x + (y - mean) ** 2, 0) / Hs.length) };
  }
  function cramer(a, b) { // a, b: tam sayı etiket dizileri
    const ka = Math.max(...a) + 1, kb = Math.max(...b) + 1, T = new Float64Array(ka * kb), A = new Float64Array(ka), B = new Float64Array(kb), n = a.length;
    for (let i = 0; i < n; i++) { T[a[i] * kb + b[i]]++; A[a[i]]++; B[b[i]]++; }
    let x2 = 0; for (let i = 0; i < ka; i++) for (let j = 0; j < kb; j++) { const e = A[i] * B[j] / n; if (e > 0) x2 += (T[i * kb + j] - e) ** 2 / e; }
    const ra = A.filter(v => v > 0).length, rb = B.filter(v => v > 0).length;
    return Math.sqrt(x2 / (n * (Math.min(ra, rb) - 1)));
  }
  const api = { rng, hazirla, tekille, kmeans, jaccard, kararlilik, hopkins, cramer, yuzdelik };
  if (typeof module !== 'undefined') module.exports = api; else root.Motor = api;
})(this);

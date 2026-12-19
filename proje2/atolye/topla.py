import nbformat as nbf, json, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.show=lambda *a,**k: plt.close('all')
# Not: veriyi indiren yükleme hücresi için defterin klasöründe çalıştırın
nb=nbf.read(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','BIL545_Proje2_Bolum1_Baris.ipynb'),4)
ns={"display":lambda *a,**k:None,"__name__":"__main__"}
import os; os.chdir('/home/claude/p2b1')
for c in nb.cells:
    if c.cell_type=='code':
        src="\n".join(l for l in c.source.splitlines() if not l.strip().startswith(('%','!')))
        exec(src,ns)
df=ns['df']; Zh=ns['Z_ham']; Y=ns['YAPI']
R=lambda a,n=3: [round(float(x),n) for x in a]
out={}
out['Y']=Y
out['X']=[R(Zh[:,j],2) for j in range(5)]
out['eksik']=[int(i) for i in np.where(ns['eksik'].any(1))[0]]
out['fiyat']=[int(round(v)) for v in df.fiyat]
out['dilim']=df.fiyat_dilimi.map({'ucuz':0,'orta':1,'pahalı':2}).astype(int).tolist()
out['ev']=(df.oda_tipi=="Entire home/apt").astype(int).tolist()
odalar=sorted(df.oda_tipi.unique()); out['odalar']=odalar; out['oda']=df.oda_tipi.map({o:i for i,o in enumerate(odalar)}).tolist()
il=df.ilce.value_counts().index.tolist(); out['ilceler']=il; out['ilce']=df.ilce.map({o:i for i,o in enumerate(il)}).tolist()
out['lat']=[int(round(v*1e4)) for v in df.enlem]; out['lon']=[int(round(v*1e4)) for v in df.boylam]
out['kume_nb']=ns['kume'].tolist()
# referans tablolar
ref={}
ref['k12']={int(k):{"med":float(np.median(v)),"min":float(v.min()),"p90":float((v>=.9).mean()),"inertia":float(ns['inertia'][k]),"j":R(v)} for k,v in ns['kararlilik'].items()}
t13=ns['tablo_13']; ref['k13']={i:{c:float(t13.loc[i,c]) for c in t13.columns} for i in t13.index}
ref['profil']=json.loads(ns['profil'].round(1).to_json(orient='index',force_ascii=False))
ref['capraz']=json.loads(ns['capraz'].round(1).to_json(orient='index',force_ascii=False))
ref['kiyas']={i:float(ns['kiyas'].loc[i,"Cramér's V"]) for i in ns['kiyas'].index}
# HDBSCAN taraması + PCA örneklem
from sklearn.cluster import HDBSCAN
Z=ns['Z']; P=ns['P']; rng=np.random.default_rng(7); orn=rng.choice(len(Z),4000,replace=False)
J=Z+np.random.default_rng(1).normal(0,0.01*Z.std(0),Z.shape)
P2=P.transform(J[orn]); tip=ns['tip']
hd={}
for m in [50,100,200,500,1000]:
    l=HDBSCAN(min_cluster_size=m).fit_predict(Z)
    s=pd.Series(tip[l>=0]).groupby(l[l>=0]).agg(lambda x:x.value_counts(normalize=True).iloc[0])
    vc=pd.Series(l[l>=0]).value_counts()
    buy=[]
    for k in vc.index[:5]:
        t=pd.Series(tip[l==k]).value_counts(normalize=True); buy.append([int(vc[k]),t.index[0],round(100*t.iloc[0])])
    hd[str(m)]={"kume":int(len(vc)),"tek":int((s>=.95).sum()),"gurultu":round(100*(l==-1).mean(),1),"buyuk":buy,"l":l[orn].tolist()}
lt=ns['etiket']["HDBSCAN (titreşimli)"]; hd['200t']={"kume":int(lt.max()+1),"gurultu":round(100*(lt==-1).mean(),1),"l":lt[orn].tolist()}
ref['hd']=hd; ref['pca']={"x":R(P2[:,0],2),"y":R(P2[:,1],2),"km":(ns['kume'][orn]-1).tolist(),"ev":[float(v) for v in P.explained_variance_ratio_]}
ref['ari']=[0.158,0.154]
out['ref']=ref
json.dump(out,open('/home/claude/atolye2/veri.json','w'),ensure_ascii=False,separators=(',',':'))
print(os.path.getsize('/home/claude/atolye2/veri.json')//1024,"KB")
print({m:(v['kume'],v.get('tek'),v['gurultu']) for m,v in hd.items()})

import nbformat as nbf, re, subprocess, html
import pathlib, durum, bolumler, kritik
BURA=pathlib.Path(__file__).resolve().parent
nb=nbf.read(BURA.parent/'BIL545_Proje2_Bolum1_Baris.ipynb',4)
def md(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s); s=re.sub(r'(?<![\w*])\*(?!\s)(.+?)\*(?!\w)',r'<i>\1</i>',s)
    out=[]
    for blok in re.split(r'\n\s*\n',s.strip()):
        satir=blok.strip().split('\n')
        if all(l.startswith('- ') for l in satir): out.append('<ul class="vd">'+''.join(f'<li>{l[2:]}</li>' for l in satir)+'</ul>')
        else: out.append('<p>'+' '.join(satir)+'</p>')
    return '\n'.join(out)
yorum=[c.source for c in nb.cells if c.cell_type=='markdown' and c.source.startswith('**Yorum**')]
assert len(yorum)==4
temiz=lambda s: s.replace('**Yorum**','',1).replace('*(bu hücreyi silmeyin; ne bulduğunuzu ve bunun ne anlama geldiğini yazın)*','').strip()
okuma=[c.source for c in nb.cells if 'Okuma notu' in c.source][0].split('**Okuma notu (3–4 cümle):**',1)[1].strip()
vars_=[c.source for c in nb.cells if c.source.startswith('## Varsayım defteri')][0].split('\n',1)[1].strip()
commit=subprocess.check_output(['git','-C',str(BURA.parents[1]),'log','-1','--format=%h','--','proje2/BIL545_Proje2_Bolum1_Baris.ipynb']).decode().strip()
s=open(BURA/'sablon.html').read()
for k,v in {'OKUMA':md(okuma),'Y11':md(temiz(yorum[0])),'Y12':md(temiz(yorum[1])),'Y13':md(temiz(yorum[2])),'Y14':md(temiz(yorum[3])),'VARSAYIM':md(vars_),'COMMIT':commit,'DURUM':durum.uret(),'BOLUMLER':bolumler.uret(),'KRITIK_11':kritik.kutular()[('b1','11')],'KRITIK_12':kritik.kutular()[('b1','12')]}.items():
    assert '{{'+k+'}}' in s; s=s.replace('{{'+k+'}}',v)
open(BURA/'index.html','w').write(s); print('ok',commit,len(s)//1024,'KB')

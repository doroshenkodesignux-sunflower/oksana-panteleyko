# Adds <link rel="canonical"> to every public page (idempotent). Run after any build.
import os,re
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B='https://panteleyko.com/'
ALIAS={'alberti2':'alberti','alberti2-ua':'alberti-ua'}
PAGES=['alberti2','alberti2-ua','index','ua','portfolio','portfolio-ua','alberti','alberti-ua','soshell','soshell-ua','avectoi','avectoi-ua','consultations','consultations-ua','frenchhouse','frenchhouse-ua','atmosphere','atmosphere-ua']
for p in PAGES:
    f=os.path.join(D,p+'.html')
    if not os.path.exists(f): continue
    s=open(f,encoding='utf-8').read()
    q=ALIAS.get(p,p);url=B if q=='index' else B+q+'.html'
    tag='<link rel="canonical" href="%s">'%url
    s=re.sub(r'\s*<link rel="canonical"[^>]*>','',s)
    s=s.replace('</title>','</title>\n'+tag,1)
    open(f,'w',encoding='utf-8').write(s)

"""Tạo public/vi/dict.json. Xem README.md trong thư mục này."""
import json
import os
import re
import sys
from collections import Counter
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','')
SRC,WORDNET=sys.argv[1:3]
POS=[('ngoại động từ','vt'),('nội động từ','vi'),('động từ','v'),('danh từ','n'),('tính từ','adj'),('phó từ','adv'),('giới từ','prep'),('liên từ','conj'),('đại từ','pron'),('thán từ','int'),('mạo từ','art'),('số từ','num')]
def pos_of(l):
    l=l.lower()
    best=None
    for k,v in POS:
        i=l.find(k)
        if i>=0 and (best is None or i<best[0]): best=(i,v)
    if best and best[1]=='v' : pass
    return best[1] if best else ''
RARE=re.compile(r'từ cổ|cổ,|từ hiếm|hiếm,|tiếng lóng|lóng|Ê-cốt|thơ ca|\(sử học\)|từ lóng')
def clean(s):
    s=s.strip(); rare=bool(RARE.search(s[:45]))
    dom=bool(re.match(r'\s*\((?!(?:\s*(?:thông tục|số nhiều|nghĩa bóng|thường|từ Mỹ|định ngữ)))',s))
    s=re.sub(r'\(\(cũng\).*','',s)
    s=re.sub(r'\(\(thường\)[^()]*\)','',s)
    for _ in range(3): s=re.sub(r'\([^()]*\)','',s)
    s=re.sub(r'[()+]','',s); s=re.sub(r'\.\.\.','',s); s=re.sub(r'\s+',' ',s)
    s=re.sub(r'\s+([,;.])',r'\1',s); s=re.sub(r'([,;])(\s*[,;])+',r'\1',s).strip(' ,;.:-')
    if '=' in s or re.search(r'^(xem|như)\b',s): return None
    parts=re.split(r'\s*[;,]\s*',s); out=[];n=0
    for p in parts:
        if not p or p in out: continue
        if out and (n+len(p)>42 or len(out)>=3): break
        out.append(p); n+=len(p)
    t=', '.join(out)
    if not t or len(t)>90: return None
    return t,(2 if rare else 1 if dom else 0)
D={}; IDI={}
cur=None;pos='';key=None
def idiom(e,m):
    e=e.strip().lower(); e=re.sub(r'^(to|the|a|an) ','',e); 
    c=clean(m)
    if c and ' ' in e and len(e)<45: IDI.setdefault(e,c[0])
lastid=None; sub=False
for raw in open(SRC,encoding='utf-8-sig'):
    l=raw.rstrip('\n').strip()
    if not l: continue
    c=l[0]
    if c=='@':
        h=re.split(r'\s*[/(\[]',l[1:].strip())[0].strip(); key=h.lower(); pos=''; lastid=None
        cur=D.setdefault(key,{}) if h else {}
    elif cur is None: continue
    elif c=='*': pos=pos_of(l[1:]); lastid=None
    elif c=='!': lastid=l[1:].strip()
    elif c=='-':
        if lastid: idiom(lastid,l[1:]); 
        else:
            r=clean(l[1:])
            if r: cur.setdefault(pos,[]).append(r)
            m=re.match(r'-\s*(?:như|xem)\s+([a-z][a-z \-]+)$',l)
            if m: cur.setdefault('=',[]).append(m.group(1).strip())
    elif c=='=' and '+' in l:
        e,m=l[1:].split('+',1); idiom(e.replace('_','-'),m)
def pick(d):
    o={}
    for p,ss in d.items():
        if p=='=': continue
        ss=sorted(ss,key=lambda x:x[1]); seen=set(); out=[]
        good=[s for s in ss if s[1]==0] or [s for s in ss if s[1]==1] or ss
        for t,_ in good:
            w=[x for x in t.split(', ') if x not in seen]; seen.update(w)
            if w: out.append(', '.join(w))
            if len(out)==2: break
        if out: o[p]='; '.join(out)
    return o
B={k:pick(v) for k,v in D.items()}
for k,v in D.items():
    if not B[k] and '=' in v:
        for r in v['=']:
            if B.get(r): B[k]=B[r];break
B={k:v for k,v in B.items() if v}
HY={}
for k in B:
    n=re.sub(r'[\s\-]','',k); HY.setdefault(n,k)
SP=[('or$','our'),('ize','ise'),('ization','isation'),('er$','re'),('ll','l'),('l','ll'),('og$','ogue'),('ense$','ence'),('or','our'),('ise','ize'),('isation','ization'),('our','or'),('é','e'),('coo','co-o')]
def base(w):
    x=w.lower().replace('’',"'").strip()
    x=re.sub(r'\s+',' ',x)
    if x in B: return B[x],None
    for p in(r'^(to|the|a|an) ',r' (sb|sth|sb\.|sth\.|somebody|something)\.?$',r'\.\.\.$|…$'):
        y=re.sub(p,'',x).strip()
        if y!=x and y in B: return B[y],None
    n=re.sub(r'[\s\-]','',x)
    if n in HY: return B[HY[n]],None
    for a,b in SP:
        y=re.sub(a,b,x)
        if y!=x and y in B: return B[y],None
    y=re.sub(r'^(to|the|a|an|be) ','',x)
    if y in IDI: return {'':IDI[y]},None
    if ' ' in x or '-' in x: return None,None
    c=[]
    if x.endswith('ies'):c.append((x[:-3]+'y','np'))
    if x.endswith('es'):c.append((x[:-2],'np'))
    if x.endswith('s') and not x.endswith('ss'):c.insert(0,(x[:-1],'np'))
    for s in('ing','ed'):
        if x.endswith(s) and len(x)>len(s)+2:
            r=x[:-len(s)]
            if r[-1:]==r[-2:-1]: c.append((r[:-1],'v'))
            c+= [(r,'v'),(r+'e','v')]
    if x.endswith('ied'):c.append((x[:-3]+'y','v'))
    if x.endswith('ily'):c.append((x[:-3]+'y','adv'))
    elif x.endswith('ally'):c+=[(x[:-4],'adv'),(x[:-2],'adv')]
    if x.endswith('ly'):c+=[(x[:-2],'adv'),(x[:-1]+'e','adv'),(x[:-1]+'le'[1:],'adv')]
    for r,t in c:
        if r in B:
            b=B[r]
            if t=='v': b={k:v for k,v in b.items() if k in('v','vt','vi')}
            if t=='adv': b={k:v for k,v in b.items() if k=='adj'}
            if b: return b,r
    return None,None
def entries():
    t=open(R+'src/resources/dictionary.ts').read()
    return re.findall(r"url: '([^']+)',\s*length: \d+,\s*language: 'en'",t)
OV={}
# The files that come later win.
for f in('oxford.txt','overrides.txt'):
    for l in open(os.path.join(R,'scripts','vi',f),encoding='utf-8'):
        if l[0]=='#' or '=' not in l: continue
        k,v=l.split(' = ' if ' = ' in l else '=',1); k=k.strip()
        OV[k if k[0]=='^' else k.lower()]=v.strip().replace(' | ','|')
WN={}
P={'noun':'n','verb':'v','adj':'adj','adv':'adv'}
for p,t in P.items():
    data={}
    for l in open(os.path.join(WORDNET,f'data.{p}'),encoding='latin1'):
        if l[0]==' ':continue
        g=l.split('|',1)[1].split('; "')[0].strip(); data[l[:8]]=g
    for l in open(os.path.join(WORDNET,f'index.{p}'),encoding='latin1'):
        if l[0]==' ':continue
        f=l.split(); n=int(f[2]); off=f[-n]
        WN.setdefault(f[0].replace('_',' '),{}).setdefault(t,data.get(off,''))
out={}; st=Counter(); c=Counter(); names={}
for u in entries():
    for w in json.load(open(R+'public'+u)):
        n=w['name'].strip(); c[n]+=1
for n,f in c.items():
    k=n.lower()
    if k in out: st[out[k][1]]+=f; continue
    if k in OV: v,s=OV[k],'tay'
    else:
        b,r=base(n)
        b=b and {p:re.sub(r'<[^>]*>\s*','',t) for p,t in b.items() if "/" not in t and "'" not in t[:4] and t.lower() not in B}
        if b and len(b)>1: b.pop('',None)
        if b:
            s='dạng' if r else 'td'
            v='|'.join(f'{p}:{t}' for p,t in b.items())
            if r: v=f'~{r}|'+v
        else:
            g=WN.get(k) or WN.get(re.sub(r'^(to|the|a|an|be) ','',k))
            if g: v='|'.join(f'{p}:{t}' for p,t in list(g.items())[:2]); v='*'+v; s='wn'
            else: v=None;s='thiếu'
    out[k]=(v,s); st[s]+=f
T=sum(c.values()); print({a:round(b/T*100,2) for a,b in st.items()}); print(Counter(s for v,s in out.values()))
d={k:v for k,(v,s) in sorted(out.items()) if v}
d.update({k:v for k,v in OV.items() if k[0]=='^'}); d.update({k:v for k,v in OV.items() if k not in d})
os.makedirs(R+'public/vi',exist_ok=True)
json.dump(d,open(R+'public/vi/dict.json','w'),ensure_ascii=False,separators=(',',':'))
print(os.path.getsize(R+'public/vi/dict.json'))

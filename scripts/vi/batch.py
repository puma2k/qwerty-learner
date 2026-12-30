"""next N: in N câu chưa dịch theo thứ tự ưu tiên. add FILE: nhập bản dịch 'số câu' và kiểm tra. stat: tiến độ."""
import json,os,re,sys
R='/home/claude/qwerty-learner/'; D=R+'build/examples/'; V=R+'public/vi/examples.json'; C='/home/claude/work/current.json'
P=['toeic','toeic-3500','oxford5000','common5000','ielts_order','toefl','english-2818','zero_to_talk','voa','basic-english-850','awl','ket','pet-2024','fce-words','cefr-c1','cefr-c2']
t=json.load(open(V)); F={}
for f in sorted(os.listdir(D)):
    if f.endswith('.json'): F[f.split('.')[0].lower()]=[e['en'] for e in json.load(open(D+f)).values() if e and e.get('en')]
def todo():
    s=set(t)
    for k in P+[k for k in F if k not in P]:
        for x in F.get(k,[]):
            if x not in s: s.add(x); yield k,x
dig=lambda s:sorted(re.findall(r'\d+',re.sub(r'(?<=\d)[.,](?=\d)','',s)))
if sys.argv[1]=='next':
    o=[]
    for k,x in todo():
        o.append((k,x))
        if len(o)>=int(sys.argv[2]): break
    json.dump([x for _,x in o],open(C,'w')); print('nguồn',sorted({k for k,_ in o}))
    print('\n'.join(f'{i} {x}' for i,(_,x) in enumerate(o)))
elif sys.argv[1]=='add':
    c=json.load(open(C)); g={}
    for l in open(sys.argv[2]):
        if l.strip(): i,v=l.rstrip('\n').split(' ',1); assert int(i) not in g,i; g[int(i)]=v.strip()
    print('thiếu',[i for i in range(len(c)) if i not in g],'thừa',[i for i in g if i>=len(c)])
    for i,v in g.items():
        if i<len(c):
            if dig(c[i])!=dig(v): print('số?',i,c[i],'|',v)
            if re.search('[\u3400-\u9fff]',v): print('hán?',i,v)
            t[c[i]]=v
    json.dump(t,open(V,'w'),ensure_ascii=False,indent=0)
if sys.argv[1]!='next': print('đã dịch',len(t),'còn',sum(1 for _ in todo()),{k:'%d%%'%(100*sum(x in t for x in F[k])//len(F[k])) for k in P if k in F})

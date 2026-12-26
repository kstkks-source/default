"""원문 추출: python3 -I 원문추출.py <작업폴더>
작업폴더에 01.pdf~04.pdf(https://imwerden.de/pdf/novy_mir_1988_NN__ocr.pdf)를 받고
각각 pdftotext -layout NN.pdf NN.l.txt 를 돌린 뒤 실행하면 ru/NN.txt(부별 원문)가 생긴다.
리하초프 서문과 편집자 주석은 쓰지 않는다."""
import re,subprocess,sys,os
N=sys.argv[1].rstrip('/')+'/';W=N+'ru/';os.makedirs(W,exist_ok=True)
R=[('01',11,113),('02',97,158),('03',91,175),('04',49,129)]
names='перв втор трет четв пят шест седьм восьм девят десят одиннадцат двенадцат тринадцат четырнадцат пятнадцат шестнадцат семнадцат'.split()
paras=[];log=[]
for n,a,b in R:
    P=open(N+n+'.l.txt',encoding='utf8').read().split('\f')
    for pg in range(a,b+1):
        L=[l.rstrip() for l in P[pg-1].split('\n') if l.strip()]
        # running head: within first 3 lines
        out=[]
        for k,l in enumerate(L):
            s=re.sub(r'[\s\W\d_]','',l).upper()
            if k<3 and (re.fullmatch(r'\W*\d*\W*',l) and k==0 or re.search(r'П[АЛ]СТ.{2,3}Н[АЛ]К$|^Б[ОC]РИС|^ДОКТОР.?ЖИВАГ.$|^ДОКТОРЖ',s) and len(s)<20 or (k<2 and re.fullmatch(r'\s*\d{1,3}\s*',l) and int(l)==pg-1)): continue
            out.append(l)
        if not out: continue
        ind=sorted(len(l)-len(l.lstrip()) for l in out if len(l.strip())>45)
        base=ind[len(ind)//4] if ind else 0
        for l in out:
            i=len(l)-len(l.lstrip()); t=re.sub(r'\s+',' ',l.strip())
            m=re.fullmatch(r'\W*(\d{1,2})\W*',t)
            if m: paras.append(['#',m[1],n,pg]); continue
            if re.match(r'Ч\s?а\s?с\s?т\s?ь ',t) and len(t)<32 and '.' not in t: paras.append(['P',t,n,pg]);continue
            if i-base>=2 or not paras or paras[-1][0]!='t': paras.append(['t',t,n,pg])
            else:
                q=paras[-1]
                if re.search('[\xad¬-]$',q[1]) and re.search('\xad$|¬$',q[1]): q[1]=q[1][:-1]+t
                else: q[1]+=' '+t
part=0;files={}
for k,t,n,pg in paras:
    if k=='P': part+=1; print(part,t,n,pg)
    files.setdefault(part,[]).append({'#':f'\n## {t}','P':'# '+t,'t':t}[k])
for p,x in files.items():
    s='\n'.join(x); open(W+f'{p:02d}.txt','w',encoding='utf8').write(s)
    print(p,len(s),'secs',re.findall(r'^## (\d+)',s,re.M))

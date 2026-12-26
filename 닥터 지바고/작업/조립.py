"""배포용 md 조립: python3 조립.py  (본문/NN.md가 17부 모두 있으면 완성본, 아니면 진행본)"""
import re,glob,os
d=os.path.dirname(os.path.abspath(__file__)); rd=lambda p:open(os.path.join(d,p),encoding='utf8').read().strip()
parts=sorted(glob.glob(d+'/본문/*.md')); toc=[]; body=[]
for p in parts:
    n=os.path.basename(p)[:2]; s=open(p,encoding='utf8').read().strip()
    toc.append(f"[{re.match(r'## (.+)',s)[1]}](#p{n})  "); body.append(f'<a id="p{n}"></a>\n\n{s}')
full=len(parts)==17
toc.append('[낱말과 배경](#notes)  ')
out='\n\n'.join([rd('00_앞부분.md'),rd('01_일러두기.md'),'## 차례\n\n'+'\n'.join(toc),*body,'<a id="notes"></a>\n\n'+rd('98_낱말과배경.md'),rd('99_뒷부분.md')])+'\n'
name='닥터지바고.md' if full else f'닥터지바고_진행본_1-{len(parts)}부.md'
open(os.path.join(d,'..',name),'w',encoding='utf8').write(out); print(name,len(out),'자')

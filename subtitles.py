"""Group dialogue into readable cues with balanced lines."""
from math import ceil
import re

def groups(line):
    parts=[]
    for sentence in re.split(r'(?<=[.!?]) +',line):
        while len(sentence)>58:
            target=len(sentence)/ceil(len(sentence)/58)
            cut=min((i for i,a in enumerate(sentence[:59]) if a==' ' and i>15),
                    key=lambda i:abs(i-target)-(9 if sentence[i-1] in ',.' else 0))
            parts.append(sentence[:cut])
            sentence=sentence[cut+1:]
        if parts and len(parts[-1])+len(sentence)<58:
            parts[-1]+=' '+sentence
        else:parts.append(sentence)
    return parts

def stamp(t):
    m,ms=divmod(round(t*1000),60000)
    h,m=divmod(m,60)
    return f'{h:02}:{m:02}:{ms//1000:02},{ms%1000:03}'

def write(path,scenes,fps,clips,N):
    import numpy as np
    cues={}
    with open(path,'w',encoding='utf8') as subtitles:
        num=0
        for key,title,world,start,lines in scenes:
            for at,dur,who,line,_ in lines:
                parts=groups(line)
                total=sum(max(16,len(x)) for x in parts)
                count=0
                cues[at]=[]
                prev=0
                clip=clips[at]
                rms=np.sqrt(np.mean(np.pad(clip,(0,dur*N-len(clip))).reshape(dur,N)**2,axis=1))
                for chunk in parts:
                    num+=1
                    a=stamp((at+prev)/fps)
                    count+=max(16,len(chunk))
                    end=dur
                    if count<total:
                        target=round(dur*count/total)
                        window=min(round(.47*fps),target//3,(dur-target)//3)
                        end=min(range(max(prev+1,target-window),target+window+1),
                                key=lambda i:float(rms[i])+.0025*abs(i-target))
                    b=stamp((at+end)/fps)
                    prev=end
                    if len(chunk)>31:
                        cut=min((n for n,ch in enumerate(chunk) if ch==' '),key=lambda n:abs(n-len(chunk)/2))
                        chunk=chunk[:cut]+'\n'+chunk[cut+1:]
                    cues[at].append((at+end,chunk))
                    print(num,a+' --> '+b,chunk,'',sep='\n',file=subtitles)
    return cues

"""Group dialogue into readable cues with balanced lines."""
from math import ceil
import re

def groups(line):
    parts=[]
    for sentence in re.split(r'(?<=[.!?]) +',line):
        while len(sentence)>72:
            target=len(sentence)/ceil(len(sentence)/72)
            cut=min((i for i,a in enumerate(sentence[:73]) if a==' ' and i>15),
                    key=lambda i:abs(i-target)-(9 if sentence[i-1] in ',.' else 0))
            parts.append(sentence[:cut])
            sentence=sentence[cut+1:]
        if parts and len(parts[-1])+len(sentence)<72:
            parts[-1]+=' '+sentence
        else:parts.append(sentence)
    return parts

def stamp(t):
    m,ms=divmod(round(t*1000),60000)
    h,m=divmod(m,60)
    return f'{h:02}:{m:02}:{ms//1000:02},{ms%1000:03}'

def write(path,scenes,fps):
    with open(path,'w',encoding='utf8') as subtitles:
        num=0
        for key,title,world,start,lines in scenes:
            for at,dur,who,line,_ in lines:
                parts=groups(line)
                total=sum(max(16,len(x)) for x in parts)
                count=0
                for chunk in parts:
                    num+=1
                    a=stamp((at+dur*count/total)/fps)
                    count+=max(16,len(chunk))
                    b=stamp((at+dur*count/total)/fps)
                    if len(chunk)>38:
                        cut=min((n for n,ch in enumerate(chunk) if ch==' '),key=lambda n:abs(n-len(chunk)/2))
                        chunk=chunk[:cut]+'\n'+chunk[cut+1:]
                    print(num,a+' --> '+b,chunk,'',sep='\n',file=subtitles)

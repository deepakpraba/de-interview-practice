def split_sql(s):
    out=[];cur='';q=None;i=0
    while i<len(s):
        c=s[i]
        if q:
            cur+=c
            if c==q: q=None
        elif c in "'\"": q=c; cur+=c
        elif s.startswith('--',i):
            j=s.find('\n',i); j=len(s) if j<0 else j; i=j; continue
        elif c==';':
            if cur.strip(): out.append(cur.strip())
            cur=''
        else: cur+=c
        i+=1
    if cur.strip(): out.append(cur.strip())
    return out


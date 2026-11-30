import json,re,collections,sys
u=json.load(open('units.json'))
by=collections.defaultdict(list)
for ver in ('V','NE'):
    for xid,t in u[ver]:
        p=xid.split('.'); k=(int(p[1]),int(re.match(r'\d+',p[2]).group()))
        by[(ver,k)].append(t)
def cands(k):
    for ver in ('V','NE'):
        ts=by[(ver,k)]
        for t in reversed(ts[-5:]):
            m=re.search(r"(?:sthāne|tantre)\s+(.+?)\s+nāma", t)
            if m and len(m.group(1))<60: yield m.group(1)
            m=re.search(r"([^\s|]+) nāma", t)
            if m and ('iti' in t or 'dhyāy' in t): yield m.group(1)
    for ver in ('V','NE'):
        for t in by[(ver,k)][:4]:
            m=re.search(r"athāt(?:o|aḥ) (['’]?\S+?)(?: adhyāyaṃ| adhyāyam)? (?:vyākhyāsyāmaḥ|vyākhyāsyāma|vakṣyāmaḥ)", t)
            if m: yield m.group(1)
def stem(t):
    t=t.replace("’","'")
    if t.startswith("'"): t="a"+t[1:]
    t=re.sub(r"ādhyāy(o|a|aḥ)$","a",t)
    t=" ".join(re.sub(r"(ṃ|m|ḥ)$","",w) for w in t.split())
    t=re.sub(r"ir$","i",t); t=re.sub(r"o$","a",t); t=re.sub(r"ur$","u",t)
    return t
T={}
for k in sorted(set(k for _,k in by)):
    c=next(cands(k),'')
    T[f"{k[0]}.{k[1]}"]=stem(c) if c else ''
print([k for k,v in T.items() if not v]); print(list(T.items())[46:80])
json.dump(T,open('titles.json','w'),ensure_ascii=False)

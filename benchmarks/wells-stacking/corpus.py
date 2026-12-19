"""Whole-volume, public-domain Wells benchmark. Set WELLS_CORPUS to the exact raw UTF-8 files."""
import hashlib,json,os,re,unicodedata
from pathlib import Path
import numpy as np
S=64;B=4;D=48;V=128
DOM=("wells_fiction",)
SPLIT={"train":(36,159,1013),"dev":(5230,),"test":(35,)}
N_EVAL={"dev":72,"test":144}
EVAL_SEED={"dev":934003,"test":934033}
ROOT_DEFAULT=str(Path(__file__).resolve().parent/"data")
TITLE={35:"The Time Machine",36:"The War of the Worlds",159:"The Island of Doctor Moreau",5230:"The Invisible Man",1013:"The First Men in the Moon"}
MARKER=r'^[*]{{3}}\s*{}\s+OF\s+(?:THE|THIS)\s+PROJECT GUTENBERG EBOOK\b[^\n]*$'
TR=str.maketrans({"’":"'","‘":"'","”":'"',"“":'"',"—":"--","–":"-","…":"..."," ":" "})
def sha(d):return hashlib.sha256(d).hexdigest()
def find_raw(root,gid):
    # Official mirror can be staged under either 35.txt or pg35.txt; never select processed text as raw.
    names=(f"pg{gid}.txt",f"{gid}.txt",f"pg{gid}-0.txt",f"{gid}-0.txt",f"{gid}.raw.txt",f"pg{gid}.raw.txt")
    roots=(root/"raw",root,root/"texts")
    eligible=[d/n for d in roots for n in names if (d/n).is_file()]
    if not eligible:raise FileNotFoundError(f"Missing official raw UTF-8 of Gutenberg ID {gid}; set WELLS_CORPUS")
    h={sha(x.read_bytes()) for x in eligible}
    if len(h)!=1:raise ValueError(f"Ambiguous raw versions for {gid}: normalize stage first")
    return eligible[0]
def stripped(raw):
    s=raw.decode("utf-8-sig").replace("\r\n","\n").replace("\r","\n")
    lo=re.search(MARKER.format("START"),s,re.I|re.M);hi=re.search(MARKER.format("END"),s,re.I|re.M)
    if lo is None or hi is None or lo.end()>=hi.start():raise ValueError("Cannot locate disjoint Gutenberg START/END markers")
    return s[lo.end():hi.start()]
def paras(s):
    for x in re.split(r"\n[ \t]*\n+",s):
        x=" ".join(x.translate(TR).split()).strip()
        if not x:continue
        x=unicodedata.normalize("NFKD",x).encode("ascii","ignore")
        # Boilerplate even if mirrored inside wrappers. Drop non-prose stubs, illustration/copy notes, and headers.
        words=re.findall(rb"[a-z0-9]+(?:'[a-z]+)?",x.lower())
        if not words or re.search(rb"project gutenberg|www\.gutenberg|distributed proofreading|transcrib(?:er|ed)'?s? note|public domain|e[- ]?book (?:is|was) for the use",x,re.I):continue
        if re.match(rb"^(\[illustration|^\[transcrib|end of (?:the|this) book|^\s*contents\b)",x,re.I):continue
        if x==x.upper() and len(x)<180:continue
        yield x,words
def shingle(ws):
    return {b" ".join(ws[i:i+14]) for i in range(max(0,len(ws)-13))}
def build():
    root=Path(os.environ.get("WELLS_CORPUS",ROOT_DEFAULT))
    expected={a["id"]:a for a in json.loads(Path(__file__).with_name("public_sources.json").read_text())["books"]}
    assert set(expected)==set(TITLE)
    prev=set();seen=set();parts={};meta={}
    for split,ids in SPLIT.items():
        local_sh=set();docs=[]
        for pg in ids:
            path=find_raw(root,pg);raw=path.read_bytes()
            ref=expected[pg]
            if ref["role"]!=split or len(raw)!=ref["bytes"] or sha(raw)!=ref["sha256"]:raise ValueError(f"Source digest or edition mismatch: Gutenberg {pg}")
            chunks=[];buf=[];counts={"kept_paragraphs":0,"dropped_repeats":0}
            for x,words in paras(stripped(raw)):
                key=sha(x.lower());s=shingle(words)
                if (len(x)>=55 and key in seen) or not s.isdisjoint(prev):
                    counts["dropped_repeats"]+=1
                    if buf:chunks.append(b"\n\n".join(buf));buf=[]
                    continue
                if len(x)>=55:seen.add(key)
                local_sh.update(s);buf.append(x);counts["kept_paragraphs"]+=1
            if buf:chunks.append(b"\n\n".join(buf))
            chunks=[r for r in chunks if len(r)>=S+2]
            assert any(len(z)>10000 for z in chunks),(pg,[len(x) for x in chunks[:10]])
            docs.extend((pg,i,v) for i,v in enumerate(chunks));meta[str(pg)]=dict(source=f"https://www.gutenberg.org/ebooks/{pg}",raw_sha256=sha(raw),raw_bytes=len(raw),title=TITLE[pg],split=split,
                filtered_bytes=sum(map(len,chunks)),chunks=[{"sha256":sha(c),"bytes":len(c)} for c in chunks],**counts)
        prev.update(local_sh);parts[split]=docs
    def coverage(ds,l):return np.cumsum([len(b)-l+1 for _,_,b in ds],dtype=np.int64)
    blocked=b"\0".join(b.lower() for _,_,b in parts["train"])
    evidence={};val={}
    for split in ("dev","test"):
        rng=np.random.default_rng(EVAL_SEED[split]);pieces=parts[split];n=S+1;cs=coverage(pieces,n);used={};v=[];m=[];have=set();tries=0
        while len(v)<N_EVAL[split]:
            tries+=1
            if tries>100000:raise RuntimeError("Not enough disjoint evaluation windows")
            s=int(rng.integers(cs[-1]));j=int(np.searchsorted(cs,s,side="right"));off=s-(0 if j==0 else int(cs[j-1]))
            pg,i,x=pieces[j];w=x[off:off+n];key=w.lower()
            if key in blocked or key in have or any(abs(off-z)<n for z in used.get((pg,i),[])):continue
            have.add(key);used.setdefault((pg,i),[]).append(off)
            v.append(np.frombuffer(w,dtype=np.uint8));m.append([pg,i,off,sha(w)])
        val[split]={DOM[0]:np.stack(v)};evidence[split]=m
        if split=="dev":blocked+=b"\0"+b"\0".join(b.lower() for _,_,b in pieces)
    t=parts["train"];train=(t,coverage(t,S+2))
    return train,val,{"schema":"Wells Gutenberg whole-volume gate v1","S":S,"B":B,"D":D,"V":V,
                      "versions":{"books":",".join(str(i) for ids in SPLIT.values() for i in ids),"processing":"UTF8→controlled ASCII with paragraph boundaries"}, 
                      "split_docs":{k:list(v) for k,v in SPLIT.items()},"volumes":meta,"eval_windows":evidence,"public_corpus_only":True}
VERSION={"corpus":"Project Gutenberg H. G. Wells 5 volume public text"}
def sample(train,rng):
    bs,idx=train;windows=[]
    for g in rng.integers(idx[-1],size=B):
        n=int(np.searchsorted(idx,g,side="right"));off=int(g)-(0 if n==0 else int(idx[n-1]))
        windows.append(np.frombuffer(bs[n][2][off:off+S+2],dtype=np.uint8))
    return np.stack(windows)


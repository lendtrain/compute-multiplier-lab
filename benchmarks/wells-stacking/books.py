"""Stage the five pinned public-domain editions and fail closed on changed bytes."""
import argparse,hashlib,json,re,urllib.request
from pathlib import Path
from urllib.parse import urlsplit
BOOK_IDS={35,36,159,5230,1013}
def verify(b,record):
    if len(b)!=record["bytes"] or hashlib.sha256(b).hexdigest()!=record["sha256"]:
        raise ValueError(f'Wrong bytes for Gutenberg {record["id"]}. Use the exact linked edition.')
    b.decode("utf-8-sig",errors="strict")
def resolved_url(record):
    url=record["raw_url"]
    u=urlsplit(url)
    if u.scheme!="https" or u.netloc!="raw.githubusercontent.com" or u.query or u.fragment or not re.fullmatch(r"/GITenberg/[A-Za-z0-9_.-]+/[0-9a-f]{40}/[0-9-]+\.txt",u.path):
        raise ValueError("Expected a pinned public GITenberg raw URL")
    return url
def local_path(root,i):
    paths=[root/f"pg{i}.txt",root/f"{i}.txt",root/f"{i}-0.txt",root/f"pg{i}-0.txt"]
    usable=[p for p in paths if p.is_file()]
    if not usable:raise FileNotFoundError(f"No .txt edition for Gutenberg {i} in the supplied directory")
    return usable[0]
def main():
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("action",choices=["stage","check"])
    arg.add_argument("--output",type=Path,default=Path("data"))
    arg.add_argument("--from-dir",type=Path,help="Read matching local public files instead of HTTPS.")
    a=arg.parse_args()
    books=json.loads(Path(__file__).with_name("public_sources.json").read_text())["books"]
    assert len(books)==len(BOOK_IDS) and {b["id"] for b in books}==BOOK_IDS
    ready={}
    for record in books:
        i=record["id"]
        out=a.output/f"pg{i}.txt";url=resolved_url(record)
        if a.action=="check":
            b=out.read_bytes()
        elif a.from_dir is not None:
            b=local_path(a.from_dir,i).read_bytes()
        elif out.is_file():
            b=out.read_bytes()
        else:
            with urllib.request.urlopen(url,timeout=30) as t:
                if t.geturl()!=url:raise ValueError("Unexpected redirect")
                b=t.read(record["bytes"]+1)
        verify(b,record)
        if out.exists() and out.read_bytes()!=b:
            raise FileExistsError(f"Will not overwrite a different edition for Gutenberg {i}")
        ready[out]=b
    if a.action=="stage":
        a.output.mkdir(parents=True,exist_ok=True)
        for out,raw in ready.items():
            if not out.exists():
                with out.open("xb") as h:h.write(raw)
    print("Verified all five pinned public editions.")
if __name__=="__main__":main()


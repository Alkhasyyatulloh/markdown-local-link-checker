import argparse, pathlib, re, sys
LINK=re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
def broken_links(md_path):
    text=pathlib.Path(md_path).read_text(encoding="utf-8",errors="ignore")
    bad=[]
    for target in LINK.findall(text):
        if target.startswith(("http://","https://","mailto:","#")): continue
        path=target.split("#")[0]
        if path and not (pathlib.Path(md_path).parent/path).exists(): bad.append(target)
    return bad
def collect(paths):
    files=[]
    for p in paths:
        p=pathlib.Path(p)
        files += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    return files
def main(argv=None):
    p=argparse.ArgumentParser(description="Check local Markdown links")
    p.add_argument("paths",nargs="+"); a=p.parse_args(argv)
    bad_total=0
    for f in collect(a.paths):
        for target in broken_links(f):
            print(f"{f}: missing {target}"); bad_total+=1
    print(f"Checked, {bad_total} broken local link(s).")
    return 1 if bad_total else 0
if __name__=="__main__": raise SystemExit(main())

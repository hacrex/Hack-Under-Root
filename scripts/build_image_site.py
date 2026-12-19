from pathlib import Path
import yaml
from image_manifest import load_approved

def main():
    root=Path.cwd().resolve()
    out=root/"_image_site"
    out.mkdir(exist_ok=False)
    (out/"index.html").write_text("<!doctype html><title>Hack Under Root image assets</title>",encoding="utf-8")
    for path in sorted(Path("publishing/images").glob("*.yaml")):
        m=yaml.safe_load(path.read_text(encoding="utf-8"))
        if m.get("review_status")!="approved": continue
        relative=Path(m["local_path"]).resolve().relative_to(root)
        if relative.parts[:2]!=("assets","images"): raise ValueError("Invalid asset path")
        year=int(relative.parts[2])
        m,data,info=load_approved(path,year)
        if relative.stem!=m["sha256"]: raise ValueError("Use immutable SHA-256 filename")
        target=out/relative
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(data)

if __name__=="__main__":
    main()

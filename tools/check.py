# SPDX-FileCopyrightText: 2026 gaokao-english contributors
# SPDX-License-Identifier: MIT

"""离线检查本地校订本，仅读取文件。Python 3.10+，无额外依赖。"""
from views import ROOT, read, outputs
from materials import validate_materials
import csv
import hashlib
from collections import Counter
import json, re
import xml.etree.ElementTree as ET

def require(ok, message):
    if not ok:
        raise ValueError(message)

def safe_path(parent, local):
    f = (parent / local).resolve()
    require(f.is_relative_to(parent.resolve()) and f.is_file(), f"文件缺失或引用越界 {local}")
    return f

def public_index(catalog):
    """每个标注为全文的条目都必须能定位到一套实际公开的文件。"""
    with (ROOT/"index"/"试卷.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["公开内容"] == "全文及解析"]
    published = {r["整理稿"]: r for r in rows}
    paths = {m["path"] + "/questions.json" for m in catalog}
    require(len(rows) == len(paths) == len(catalog) and paths == published.keys(),
            "全文索引、整理稿与目录不一致")
    for entry in catalog:
        row = published[entry["path"] + "/questions.json"]
        for field, key in (("招生年","year"),("题组","groups"),("作答项","items"),
                           ("听力组","listening"),("图件","images")):
            require(int(row[field]) == entry[key], entry["name"] + " 索引不符 " + field)

def check_outputs(root, meta, qs, used):
    views = outputs(meta, qs)
    for name, expected in views.items():
        actual = safe_path(root, name).read_text(encoding="utf-8")
        require(actual.strip() and actual == expected, f"{meta['name']} {name} 与源数据不同步")
    student = views["paper.txt"]
    require(not any(x in student for x in ("<details>", "答案与解析", "教学示例与写作要点",
                                           "{{media:", "[[Q", "查看本段听力原文")), "学生题面混入解析或标记")
    for q in qs:
        for line in q["english"].get("lines", []):
            require(line["speaker"] + "　" + line["text"] in views["listening.txt"],
                    q["key"] + " 听力文本遗漏话轮")
        for a in q.get("assets", {}).values():
            require(a["web"] in student and f'({a["web"]})' in views["README.md"],
                    q["key"] + " 缺少原题配图位置")
            if a.get("print"):
                require(f'({a["print"]})' in views["README.md"], q["key"] + " 缺少印刷图入口")
    actual = {f.relative_to(root.resolve()).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
              for f in used}
    require(actual == meta.get("figureHashes", {}), meta["name"] + " 配图与已核定稿不符")

def check():
    tot = Counter()
    keys = set()
    license_texts = {ROOT/"LICENSES"/name for name in ("MIT.txt", "CC-BY-NC-SA-4.0.txt")}
    for f in ROOT.rglob("*"):
        require(not f.is_symlink(), "链接不应指向目录外")
        if not f.is_file() or {".git","__pycache__",".venv"}.intersection(f.parts) or f.name in {".DS_Store",".gitignore",".gitattributes"}:
            continue
        text_export = f.name in {"paper.txt","listening.txt"} and f.is_relative_to(ROOT/"papers")
        if f.suffix.lower() in {".png", ".jpg"}:
            magic = b"\x89PNG\r\n\x1a\n" if f.suffix.lower()==".png" else b"\xff\xd8\xff"
            require(f.parent.name=="figures" and f.is_relative_to(ROOT/"papers")
                    and f.read_bytes().startswith(magic), "非题图文件")
            continue
        require(text_export or f in license_texts or f.suffix.lower() in {".json",".md",".csv",".html",".py",".pdf",".svg",".css"}, f"未登记文件类型 {f.name}")
        if f.suffix.lower() == ".pdf":
            require(f.parent.name == "figures" and f.read_bytes().startswith(b"%PDF-"),"仅允许印刷图")
        elif f.suffix.lower() != ".py":
            t = f.read_text(encoding="utf-8-sig")
            require(not re.search(r'(?i)file:/+|/Users/|/Volumes/|data:audio|<audio\b|[.](?:mp3|flac|ogg|wav|m4a|aac)\b|(?:github_pat_|ghp_|sk-)[\w-]{18,}|-----BEGIN [A-Z ]*PRIVATE KEY|Bearer\s+[A-Za-z0-9._-]{10,}', t),f"发现私有引用或音频 {f.name}")
    catalog = read(ROOT / "catalog.json")
    public_index(catalog)
    require(len(catalog)==len({m["id"]for m in catalog}),"卷号重复")
    for m in catalog:
        root = ROOT / m["path"]
        require(root.resolve().is_relative_to((ROOT/"papers").resolve()), "目录越界")
        meta = read(root / "paper.json")
        qs = read(root / "questions.json")
        require(m["id"]==meta["id"] and len(qs)==meta["groups"]==m["groups"] and meta["listening"]["includeAudio"] is False,"卷信息不符")
        seq=[]; total=0; used=set(); turns=0; count=0; gaps=0; fill=0; ng=0; nl=0
        for j,(q,sec) in enumerate(zip(qs,meta["sections"],strict=True),1):
            k=q["key"]; e=q["english"]; s=q["sources"][0]
            require(k not in keys and q["subject"]=="英语" and e["edition"]==2 and e["exam"]=="高考" and not ({"rev","author","bank","mathVersion","id"}&q.keys()),k)
            keys.add(k)
            require((j,meta["year"],meta["volume"],meta["id"],len(qs),sec["no"],sec["section"])==(s["order"],s["year"],s["volume"],s["id"],s["expectedCount"],s["no"],s["section"]),k+" 来源不符")
            parts=q.get("parts",[q]);count+=len(parts);total+=q["score"]
            require((k,j,len(parts),q["score"])==(sec["key"],sec["order"],sec["items"],sec["points"]) and sum(p["score"]for p in parts)==q["score"],k+" 分值")
            if "parts" in q:
                nums=[int(p["key"][1:]) for p in parts]
                require(str(s["no"]).replace("-","–")==("–".join(map(str,[nums[0],nums[-1]]))if len(nums)>1 else str(nums[0])), k+" 原题号")
                seq.extend(nums)
            for p in parts:
                require(all(p.get(a)for a in ["stem","answer","solutions","topics","en"]),k+" 缺题文或答案")
                if p.get("choices"):
                    require(p["answer"] in list("ABCDEFG"[:len(p["choices"])]), k+" 选项")
                if "fill" in p["en"]:
                    require(p["en"]["fill"]==p["answer"] and " / " not in p["answer"] and e["policy"]=="gaps", k+" 回填")
                    fill+=1
            if e["task"]=="听力":
                ng+=1;nl+=len(parts)
                lines=e["lines"];turns+=len(lines)
                require(bool(lines) and all(ln["text"].strip() and ln["speaker"] in "ABN" and len(ln["speaker"])==1 for ln in lines), k+" 台词")
                require(set(ln["speaker"] for ln in lines)==({"N"} if e["form"]=="独白" else {"A","B"}),k+" 角色")
                require("\n".join(a["text"]for a in lines)==e["analysisSource"] and not e.get("passage"),k+" 原文")
            else:
                require(not e.get("lines"),k+" 非听力台词")
            if e["task"] in ["七选五","完形填空","语法填空"]:
                marks=re.findall(r"\[\[([A-Za-z0-9_-]+)\]\]",e["passage"])
                require(marks==[p["key"]for p in parts] and e["passage"]==e["analysisSource"], k+" 空位")
                gaps+=len(marks)
                if e["task"]=="七选五":
                    require(re.findall(r"(?m)^([A-G])\.",q["stem"])==list("ABCDEFG") and all(not p.get("choices") for p in parts), k+" 公共选项")
            if e["task"]!="语法填空":
                require(e["policy"]=="whole", k+" 整组")
            refs=set(re.findall(r"\{\{media:([^}]+)\}\}",json.dumps(q,ensure_ascii=False)))
            require(refs==set(q.get("assets",{})),k+" 图键")
            for a in q.get("assets",{}).values():
                require(bool(a.get("web")), k+" 缺可读配图")
                for role,path in a.items():
                    f=safe_path(root,path);used.add(f)
                    if f.suffix==".svg":
                        svg=ET.parse(f)
                        require(not any(it.tag.split("}")[-1] in ("image","script","foreignObject")for it in svg.iter()),"非纯矢量")
            tot["图"]+=len(refs)
        require(seq==list(range(1,meta["numberedQuestions"]+1)) and count==m["items"]==meta["items"]==len(seq)+meta["writingTasks"],"题序或总数不符")
        require(ng==meta["listening"]["groups"] and nl==meta["listening"]["items"] and total==m["points"]==meta["points"],"总分或听力不符")
        require(ng == m["listening"] and sum(len(q.get("assets",{})) for q in qs) == m["images"], "听力或配图数量与目录不符")
        check_outputs(root, meta, qs, used)
        require({f.resolve()for f in (root/"figures").glob("*")if f.is_file()and not f.name.startswith(".")}==used,"存在闲置图")
        tot.update({"卷":1,"题组":len(qs),"作答项":count,"听力组":ng,"听力题":nl,"话轮":turns,"空位":gaps,"可回填":fill})
        print(f"{meta['name']}　{len(qs)} 组　{count} 项　{total:g} 分　{turns} 个话轮")
    validate_materials(ROOT)
    print("三套解析示例　"+"　".join(str(n)+unit for unit,n in tot.items()))
    print("全部公开题面校验通过")
    return tot
if __name__=="__main__":
    check()

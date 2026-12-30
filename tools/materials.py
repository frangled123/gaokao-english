# SPDX-FileCopyrightText: 2026 gaokao-english contributors
# SPDX-License-Identifier: MIT

"""从不含答案的题面数据生成可在线阅读的页面和独立 UTF-8 文本。"""
from collections import Counter
import csv
import hashlib
import html
import json
from pathlib import Path
import re

MEDIA = re.compile(r"\{\{media:([A-Za-z0-9_-]+)\}\}")


def ensure(ok, message):
    if not ok:
        raise ValueError(message)


def choices(items):
    return "\n".join(f"{chr(65 + i)}. {value}" for i, value in enumerate(items))


def expand(text, table):
    if not table:
        return text
    ensure(text.count("{{table}}") == 1, "表格与题面位置不一致")
    lines = ["　│　".join(str(s) for s in row) for row in table]
    return text.replace("{{table}}", "\n" + "\n".join(lines) + "\n").strip()


def group_text(g):
    stem = expand(g["stem"], g.get("table"))
    passage = g.get("passage", "")
    task = g["task"]
    if g.get("parts") and task in ("七选五", "完形填空", "语法填空"):
        matches = re.findall(r"\[\[([\w-]+)\]\]", passage)
        ensure(matches == [part["key"] for part in g["parts"]], "核对题文空位")
        for part in g["parts"]:
            tip = part["stem"]
            hint = f"（{tip}）" if task == "语法填空" and tip != "无提示词" else ""
            passage = passage.replace("[[" + part["key"] + "]]", f" ＿{part['number']}＿{hint} ")
    if task in ("七选五", "读后续写") and "\n" in stem:
        intro, tail = stem.split("\n", 1)
        segments = [intro, passage, tail]
    else:
        segments = [stem, passage]
    if g.get("choices"):
        segments.append(choices(g["choices"]))
    if task not in ("七选五", "语法填空"):
        for part in g.get("parts", []):
            prompt = expand(part["stem"], part.get("table"))
            if task == "完形填空" and prompt == "空位":
                prompt = ""
            opt = choices(part.get("choices", []))
            prompt = (prompt + ("\n" + opt if opt else "")).strip()
            if prompt:
                segments.append(f"{part['number']}. {prompt}" if len(g["parts"]) > 1 else prompt)
    return "\n\n".join(s.strip() for s in segments if s.strip())


def md_text(value):
    # 保留原卷横线、星号、换行和方括号，防止被解释为 Markdown 标记。
    codes = {ord(c): f"&#{ord(c)};" for c in r"\*~_[]#|=+$" + chr(96)}
    return html.escape(value, quote=False).translate(codes).replace("\n", "<br>\n")


def render(m):
    name = f"{m['year']} 年高考英语 · {m['paper']}"
    status = m["status"]
    heading = f"{status}　·　{len(m['groups'])} 个题组　·　{m['items']} 个作答项"
    intro = [name, "", heading]
    if m.get("missing"):
        intro += ["缺项　" + m["missing"]]
    notice = f"听力　{m['listeningStatus']}。"
    intro += [notice]
    if m.get("evidence"):
        intro += ["来源与版本　" + m["evidence"]]
    plain = list(intro)
    listen = [name + " · 听力原文", "", notice,
              "A、B 等标记区分同段中的说话人，N 表示独白。各段正文只列一次。"]
    files = ["[按年查卷](../../../index/下载.md)", "[试卷 TXT](paper.txt)"]
    if m["listeningGroups"]:
        files.append("[听力 TXT](listening.txt)")
    if m["figures"]:
        files.append("[定稿配图](figures/)")
    files.append("[题面数据](materials.json)")
    page = ["# " + name, "", " · ".join(files), "", md_text("\n".join(intro[2:])), "",
            "本页按原卷题号列出已核题面，不附答案或解析。"]
    if m["listeningGroups"]:
        page[-1] += "听力原文可在各段下方展开。"
    figure_map = m["figures"]

    def image_txt(match):
        key = match[1]
        return f"【图 {int(key)}】 " + figure_map[key]["web"]

    def image_md(match):
        key = match[1]
        figure = figure_map[key]
        caption = "图 " + str(int(key))
        web = figure["web"]
        links = f"[放大查看]({web})"
        if figure.get("print") and figure["print"] != web:
            links += f' · [印刷 PDF]({figure["print"]})'
        return f'\n\n![{caption}]({web})\n\n{caption}　{links}\n\n'

    for g in m["groups"]:
        title = f"{g['section']}　·　{g['no']}　·　{g['score']:g} 分"
        text = group_text(g)
        plain += ["", title, "", MEDIA.sub(image_txt, text)]
        page += ["", "### " + md_text(title), "", MEDIA.sub(image_md, md_text(text))]
        if g.get("lines"):
            turns = [line["speaker"] + "　" + line["text"] for line in g["lines"]]
            listen += ["", title, "", "\n\n".join(turns)]
            page += ["", "<details><summary>查看本段听力原文</summary>", "",
                     "\n\n".join(md_text(t) for t in turns), "", "</details>"]
    page.extend(["", "[返回历年索引](../../../index/README.md)"])
    out = {"README.md": "\n".join(page).rstrip() + "\n",
           "paper.txt": "\n".join(plain).rstrip() + "\n"}
    if m["listeningGroups"]:
        out["listening.txt"] = "\n".join(listen).rstrip() + "\n"
    return out


def rows(root):
    with (root / "index/试卷.csv").open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def records(root):
    for row in rows(root):
        if row["公开内容"] == "全文及解析":
            continue
        where = root / row["材料数据"]
        ensure(where.resolve().is_relative_to((root/"papers").resolve())
               and where.name == "materials.json" and not where.is_symlink(), "题面数据路径错误")
        yield row, where.parent, json.loads(where.read_text(encoding="utf-8"))


def write_materials(root):
    for row, folder, record in records(root):
        for name, text in render(record).items():
            dest = folder / name
            ensure(not dest.is_symlink(), "不能覆盖链接")
            dest.write_text(text, encoding="utf-8", newline="\n")


def validate_materials(root):
    counts = Counter()
    index = rows(root)
    ensure(len(index) == len({r["题面文本"] for r in index}), "题面路径重复")
    manifest = {row["题面文本"] for row in index} | {row["听力文本"] for row in index if row["听力文本"]}
    actual = {p.relative_to(root).as_posix() for p in (root/"papers").rglob("*.txt")}
    ensure(manifest == actual, "存在未登记或缺失的文本文件")
    by_paper = {}
    with (root/"index/题组.csv").open(encoding="utf-8-sig", newline="") as f:
        for part in csv.DictReader(f):
            key = part["招生年"], part["卷别"]
            by_paper.setdefault(key, []).append(part)
    ensure(set(by_paper) == {(r["招生年"],r["卷别"]) for r in index}, "题组索引和试卷索引不一致")
    for row in index:
        parent = (root / row["材料数据"]).parent
        ensure((root / row["阅读页"]) == parent/"README.md" and (root / row["题面文本"]) == parent/"paper.txt",
               "题面路径与数据目录不同")
        if row["听力文本"]:
            ensure(root / row["听力文本"] == parent/"listening.txt", "听力文件不在本卷目录")
        if row["配图目录"]:
            ensure(root / row["配图目录"] == parent/"figures", "配图目录不在本卷目录")
        for field, needed in (("阅读页", True), ("题面文本", True), ("材料数据", True),
                              ("听力文本", int(row["听力组"]) > 0), ("配图目录", int(row["图件"]) > 0)):
            relative = row[field]
            ensure(bool(relative) == needed, row["卷别"] + " 缺项与索引不符 " + field)
            if needed:
                f = root / relative
                ensure(f.resolve().is_relative_to((root/"papers").resolve()), "目录越界")
                ensure(f.is_dir() if field == "配图目录" else f.is_file() and f.stat().st_size,
                       "缺少公开文件 " + relative)
    for row, folder, m in records(root):
        label = row["招生年"] + " " + row["卷别"]
        groups = m["groups"]
        slots = by_paper[row["招生年"], row["卷别"]]
        for g, slot in zip(groups, slots, strict=True):
            ensure((str(g["order"]), str(g["no"]), g["task"], g["score"], len(g.get("parts") or [g]))
                   == (slot["材料顺序"], slot["原题号"], slot["题型"], float(slot["该组分值"]), int(slot["作答项"])),
                   label + " 题组位置或分值不符")
        ensure((str(m["year"]), m["paper"], m["status"], m["missing"]) ==
               (row["招生年"], row["卷别"], row["材料状态"], row["缺项"]), label + " 卷头有异")
        ensure(len(groups) == int(row["题组"]) and len({g["order"] for g in groups}) == len(groups)
               and [g["order"] for g in groups] == sorted(g["order"] for g in groups), label + " 题序")
        ensure(sum(len(g.get("parts") or [g]) for g in groups) == m["items"] == int(row["作答项"]),
               label + " 作答项")
        ensure(sum(bool(g.get("lines")) for g in groups) == m["listeningGroups"] == int(row["听力组"]),
               label + " 听力组")
        for group in groups:
            ensure(group["stem"].strip() and (group["task"] == "听力") == bool(group.get("lines")),
                   label + " 题干或听力原文缺失")
            for turn in group.get("lines", []):
                ensure(turn["speaker"] in {"A","B","N"} and turn["text"].strip(), label + " 话轮")
        for name, expected in render(m).items():
            path = folder / name
            ensure(path.is_file() and path.read_text(encoding="utf-8") == expected, label + " 请重新生成 " + name)
            ensure("{{media:" not in expected and "{{table}}" not in expected and "[[Q" not in expected,
                   label + " 未解析的题面标记")
        ensure((folder/"listening.txt").exists() == bool(m["listeningGroups"]), label + " 听力文件状态")
        refs = {match[1] for g in groups for match in MEDIA.finditer(group_text(g))}
        ensure(refs == set(m["figures"]) and len(refs) == int(row["图件"]), label + " 缺少图位或配图")
        used = set()
        for fig in m["figures"].values():
            for src in (fig["web"], fig.get("print") or fig["web"]):
                f = folder / src
                ensure(f.resolve().parent == (folder/"figures").resolve() and f.is_file(), label + " 缺图")
                used.add(src)
        ensure(used == {p.relative_to(folder).as_posix() for p in (folder/"figures").glob("*")
                        if p.is_file() and not p.name.startswith(".")}, label + " 图件目录有异")
        ensure({src: hashlib.sha256((folder/src).read_bytes()).hexdigest() for src in used}
               == m["figureHashes"], label + " 配图与定稿不符")
        counts.update({"题组位置": len(groups), "作答项": m["items"], "听力组": m["listeningGroups"],
                       "配图位置": len(refs), "记录": 1})
    print("其他公开题面　" + "　".join(f"{count}{key}" for key, count in counts.items()))

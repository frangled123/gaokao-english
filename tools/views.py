# SPDX-FileCopyrightText: 2026 gaokao-english contributors
# SPDX-License-Identifier: MIT

"""用同一套题目数据生成学生题面、听力稿和带解析的阅读页。"""
import html
import re
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def transcript(meta, qs):
    info = meta["listening"]
    text = ["# " + meta["name"] + " · 听力原文", "",
            "A、B 表示同一材料内的不同说话人，N 表示独白。只列一次正文。",
            f"第一节每段读 {info['firstSectionRepetitions']} 遍，第二节每段读 {info['secondSectionRepetitions']} 遍。",""]
    for q in qs:
        e = q["english"]
        if e["task"] != "听力":
            continue
        s = q["sources"][0]
        text.extend([f"## Text {s['order']}　{e['form']} · 第 {s['no']} 题", ""])
        for ln in e["lines"]:
            text.extend(["**"+ln["speaker"]+"**　"+ln["text"],""])
    text.extend(["## 版本说明",""])
    text.extend("- "+note for note in info["notes"])
    text.extend(["", "核听记录所据版本为"+info["reference"]["publisher"]+"收录版（"+info["reference"]["date"]+"）。",""])
    return "\n".join(text)



def safe(t):
    return html.escape(str(t),quote=False).replace("|","&#124;").replace("______","＿＿＿＿＿＿")

def lines(t):
    return safe(t).replace("\n","<br>\n")

def story(t):
    return "\n\n".join(lines(p) for p in t.split("\n\n"))

def alternatives(choices):
    return "<br>\n".join(f"{letter}. {safe(t)}"for letter,t in zip("ABCDEFG",choices))

def display(meta, qs, *, student=False):
    li=meta["listening"]
    out=[f'# {meta["name"]}',"",
         f'考试时间 {meta["durationMinutes"]} 分钟　·　满分 {meta["points"]} 分　·　按原卷题号展示',"",
         "[返回总目录](../../../README.md) · [分角色听力原文](listening.md) · [题目数据](questions.json) · [卷别与来源](paper.json)","",
         "[听力](#listening)　[阅读](#reading)　[语言运用](#language)　[写作](#writing)","",
         "每组末尾可展开答案和解析。写作给出教学示例，其他合题意的表达也可。"]
    if student:
        out = out[:4]  # 卷名、时长、总分。导航和教师提示只用于阅读页。
    else:
        out[4:4] = ["[试卷 TXT](paper.txt) · [听力 TXT](listening.txt)", ""]
    titles={1:("listening","第一部分　听力"),11:("reading","第二部分　阅读"),
            16:("language","第三部分　语言运用"),18:("writing","第四部分　写作")}
    for j,q in enumerate(qs,1):
        e=q["english"];s=q["sources"][0];task=e["task"];ps=q.get("parts",[q])
        if j in titles:
            at,name=titles[j]
            out+=["",f'<a id="{at}"></a>',"",f"## {name}",""]
        if j in [1,6]:
            repeat=li["firstSectionRepetitions" if j==1 else "secondSectionRepetitions"]
            out+=["**"+("第一节"if j==1 else "第二节")+f"**　从 A、B、C 三个选项中选出最佳选项。每段材料读{['','一','两'][repeat]}遍。",""]
        number=str(s["no"])
        label=(f"Text {j}　·　第 {number} 题" if task=="听力" else (f'{s["section"]}　·　{number}'if "parts" in q else ("第一节　" if j==18 else "第二节　")+s["section"]))
        out+=[f'### {label}　·　{q["score"]:g} 分',""]
        if task!="听力":
            stem=re.sub(r"\{\{media:[^}]+\}\}","",q["stem"]).strip()
            prompt,_,tail=stem.partition("\n")
            if "parts" not in q and not e.get("passage"):
                out.extend([lines(stem),""])
            else:
                out.extend([safe(prompt),""])
                if task=="读后续写" and tail:
                    intro,_,tail=tail.partition("\n\n")
                    out.extend([lines(intro),""])
                para=e["passage"]
                if e["task"] in {"七选五","完形填空","语法填空"}:
                    for p in ps:
                        tip="（"+p["stem"]+"）"if e["task"]=="语法填空"and p["stem"]!="无提示词"else ""
                        para=para.replace("[["+p["key"]+"]]"," ＿"+str(int(p["key"][1:]))+"＿"+tip+" ")
                if q["key"]=="G25-en-Q21":
                    b=para.split("\n\n")
                    notes=read(ROOT/"papers/2025/national-i/chart-text.json")
                    assert len(b)==4 and q["table"]==[["{{media:carbon}}"],["{{media:future}}"]]
                    out.extend([safe(b[0]),"",safe(b[1]).replace("CO2 emissions","CO₂ emissions"),"",
                                "![2018 年各类运输方式的排放占比](figures/carbon.svg)","",
                                "<details><summary>排放数据文字版</summary>","",story("\n\n".join(notes["carbon"])),"","</details>","",
                                safe(b[2]),"","![未来运输燃料](figures/future.svg)","",
                                "<details><summary>未来燃料文字版</summary>","",story("\n\n".join(notes["future"])),"","</details>","",safe(b[3]),""])
                    tail=""
                else:
                    out.extend([story(para).rstrip(),""])
                if tail:out.extend([lines(tail),""])
        if "parts" in q:
            for p in ps:
                if task in {"七选五","语法填空"}:continue
                num=str(int(p["key"][1:]))
                text=safe(p["stem"]) if task!="完形填空" else ""
                out+=[f"**{num}.**"+(" "+text if text else "")+"<br>\n"+alternatives(p.get("choices",[])),""]
        if student:
            continue
        if task=="听力":
            out+=["<details><summary>查看本段听力原文</summary>",""]
            for a in e["lines"]:
                out+=[f'**{a["speaker"]}**　{safe(a["text"])}',""]
            out+=["</details>",""]
        out+=["<details><summary>"+("答案与解析" if "parts" in q else "教学示例与写作要点")+"</summary>",""]
        for p in ps:
            if "parts" in q:
                out.extend([f'**{int(p["key"][1:])}. {safe(p["answer"])}**　'+lines(p["solutions"][0]["text"]),""])
            else:
                out.extend([story(p["answer"]),"","**写作要点**　"+lines(p["en"]["points"]),""])
            proof=p["en"].get("evidence",[])
            if p["en"].get("whole") and p["en"].get("credit") and q["key"]=="G25-en-Q21":
                out+=["图示依据　"+safe(p["en"]["credit"]),""]
            if proof:
                out+=["依据　"+" · ".join("“"+safe(i)+"”"for i in proof),""]
        out+=["</details>",""]
    if student:
        return plain_paper(out)
    out.extend(["## 核对记录",""]+["- "+safe(a)for a in meta["references"]+li["notes"]]+["","[回到总目录](../../../README.md)",""])
    page = "\n".join(line.rstrip() for line in "\n".join(out).split("\n"))
    for q in qs:
        for asset in q.get("assets", {}).values():
            view = asset["web"]
            links = f"[查看重绘图]({view})"
            if asset.get("print"):
                links += f' · [印刷 PDF]({asset["print"]})'
            page = page.replace(f"]({view})\n", f"]({view})\n\n{links}\n")
    return page



def plain_paper(parts):
    """只对已分离的学生题面去除排版标记，保留图在原文中的位置和文字版。"""
    text = "\n".join(parts)
    text = re.sub(r'(?m)^<a id="[^"]+"></a>$', "", text)
    text = re.sub(r"(?m)^#{1,3} ", "", text)
    text = re.sub(r"!\[([^]]+)\]\((figures/[^)]+)\)", r"【图　\1】 \2", text)
    text = re.sub(r"<details><summary>([^<]+)</summary>", r"\1", text)
    text = text.replace("</details>", "").replace("<br>", "").replace("**", "")
    text = "\n".join(line.rstrip() for line in text.splitlines())
    return html.unescape(re.sub(r"\n{3,}", "\n\n", text)).rstrip() + "\n"


def outputs(meta, qs):
    full = display(meta, qs)
    audio_text = transcript(meta, qs)
    plain = re.sub(r"(?m)^#{1,2} ", "", audio_text)
    plain = re.sub(r"(?m)^\*\*([ABN])\*\*　", r"\1　", plain)
    return {
        "README.md": full,
        "paper.txt": display(meta, qs, student=True),
        "listening.md": audio_text,
        "listening.txt": plain,
    }

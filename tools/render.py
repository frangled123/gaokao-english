"""从每卷的两份 JSON 生成可直接阅读的试卷和听力原文。"""
import html
import re
from check import ROOT, read, transcript, check

def safe(t):
    return html.escape(str(t),quote=False).replace("|","&#124;").replace("______","＿＿＿＿＿＿")

def lines(t):
    return safe(t).replace("\n","<br>\n")

def story(t):
    return "\n\n".join(lines(p) for p in t.split("\n\n"))

def alternatives(choices):
    return "<br>\n".join(f"{letter}. {safe(t)}"for letter,t in zip("ABCDEFG",choices))

def display(meta, qs):
    li=meta["listening"]
    out=[f'# {meta["name"]}',"",
         f'考试时间 {meta["durationMinutes"]} 分钟　·　满分 {meta["points"]} 分　·　按原卷题号展示',"",
         "[返回总目录](../../../README.md) · [分角色听力原文](listening.md) · [题目数据](questions.json) · [卷别与来源](paper.json)","",
         "[听力](#listening)　[阅读](#reading)　[语言运用](#language)　[写作](#writing)","",
         "每组末尾可展开答案和解析。写作给出教学示例，其他合题意的表达也可。"]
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
    out.extend(["## 核对记录",""]+["- "+safe(a)for a in meta["references"]+li["notes"]]+["","[回到总目录](../../../README.md)",""])
    return "\n".join(line.rstrip() for line in "\n".join(out).split("\n"))

def write():
    for entry in read(ROOT/"catalog.json"):
        folder=ROOT/entry["path"]
        meta=read(folder/"paper.json")
        qs=read(folder/"questions.json")
        (folder/"listening.md").write_text(transcript(meta,qs),encoding="utf-8")
        (folder/"README.md").write_text(display(meta,qs),encoding="utf-8")
    check()

if __name__=="__main__":
    write()

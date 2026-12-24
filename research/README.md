# 高考英语公开项目对比

[总目录](../README.md) · [逐条索引](现有数据库逐条索引.csv) · [文件级证据](原始文本线索.csv) · [本项目阅读题比对](../reports/三卷阅读逐题比对.csv)

优先复用现有项目的检索线索，按同一场考试的题组关系、题号、听力原文及版本差异补充资料。此次检索覆盖 GitHub、Gitee、GitLab 和 Hugging Face，尚未找到从早期题文一路覆盖到近年、同时提供整卷题组和分角色听力原文的同类项目。检索结果会随版本更新。

| 项目 | 核查到的内容 | 最适合做什么 |
| --- | --- | --- |
| [gaokao-english-exam-database](https://github.com/ZhangYixuan-in-BUPT/gaokao-english-exam-database/tree/cb3f2bcb6612e5467a87ae26aae2892b2362ca93) | 数据版本 7.8，2008–2026 年。233 条试卷记录，857 篇阅读，阅读下共 3,478 小题。主记录没有分角色听力字段。 | 用卷名、阅读题和提取稿查重，逐项复核原文。 |
| [Zaxaerith/GaokaoENG](https://github.com/Zaxaerith/GaokaoENG/tree/e92b512a4b0d48cff691359e5a22b1feab3c72b9) | 实际找到 2017–2024 年的 37 份 Word 文件。和 [JsoonLi 的分支](https://github.com/JsoonLi/GaokaoENG/tree/6c87200f1ecbadc1b248ddf9347825c33ebfd888) 比对，37 个文档对象完全重合。 | 按年份找卷面。空目录不计为已收，分支不作为第二份独立证据。 |
| [China-Gaokao-Papers-Collection](https://github.com/qingshuo/China-Gaokao-Papers-Collection/tree/b33ea3dd5427afa963a944808d3a6c0183fc454e) | 试卷主目录中找到 10 个英语文件，另有补充和局部材料。 | 参考主卷、附件、残页分离的做法，回看版面。 |
| [GAOKAO-Bench](https://huggingface.co/datasets/RUCAIBox/gaokao-bench/tree/main/test) · [GitLab 条目](https://gitlab.com/qingbeidushu/GAOKAO-Bench) | 可按题型查看[英语阅读](https://huggingface.co/datasets/RUCAIBox/gaokao-bench/blob/main/test/2010-2022_English_Reading_Comp.jsonl)及[填空](https://huggingface.co/datasets/RUCAIBox/gaokao-bench/blob/main/test/2010-2022_English_Fill_in_Blanks.jsonl)等评测集。 | 比较题型，不能据此证明整卷覆盖。 |
| [deekur/gaokao-system](https://github.com/deekur/gaokao-system/tree/047adca17a3b49153bcdf6a41750f944c2ccad26) | 各地区用卷、分省听力政策和沿革。 | 具体展开方式和复核来源见[历史说明](../history/README.md)。 |
| [deekur/gaokaomath](https://github.com/deekur/gaokaomath/tree/579ca9a3cb6fcc030dd2f33a432471147f4c2e36) | 数学历年卷及排版资料。 | 参考按年份检索和保留资料出处的做法。英语另保留段落、说话人、公共选项和空位键。 |

## 复查外部数据库

按固定版本读取[试卷记录](https://github.com/ZhangYixuan-in-BUPT/gaokao-english-exam-database/blob/cb3f2bcb6612e5467a87ae26aae2892b2362ca93/structured/database.json)、[原始资料清单](https://github.com/ZhangYixuan-in-BUPT/gaokao-english-exam-database/blob/cb3f2bcb6612e5467a87ae26aae2892b2362ca93/structured/raw_file_list.json)及两类文本目录。这里只提供统计、出处及复核索引，未镜像题库或文件内容。

1. 按数组顺序标记 233 条记录。其中 13 条的阅读数组为空，含听力专卷等特殊材料。不同标题可能属于同场考试，不能按数组长度统计完整套数。
2. 两类目录共有 742 个文本文件，剔除一个办公软件临时文件后筛查 741 个。按年份与卷名匹配，统一罗马数字和全半角，保留月份、首考、春秋考等场次。209 条卷名直接匹配，7 条有地区或别名线索，17 条未直接定位。匹配只用于找资料。
3. 题面提示包括听力节名、读题说明和常见英文听力标题。原文强线索要求至少 16 行带角色标记的发言，或至少 5 个不同 Text 序号且有 4 行角色发言。原文标题、少量角色或序号归入弱线索。按同组文件的最强线索标记。OCR 断行、单人独白和地区版式都可能影响结果。
4. 上游清单列有 149 条录音文件名。仅将卷名与目录匹配，未获取音频。2026 年全国Ⅰ卷的原文可在上游提取稿定位，主记录未单列听力。
5. 三套Ⅰ卷的第 21–35 题共 45 道。统一大小写、全半角，忽略标点与空格后对照题干和同序选项。39 题题干一致，45 题答案字母一致。2026 年第 21、22、32–35 题题干和选项存在文字差异。第 22 题另有纸本冠词差异，逐项处理见[对照清单](../reports/三卷阅读逐题比对.csv)。

公开可读的外部项目有各自的使用条件。未识别到明确开源许可的资料仅用作核对线索。

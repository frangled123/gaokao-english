# 中国高考英语历年试卷

[试卷收录标准](docs/试卷收录标准.md)　·　[按年查收集进度](collection/README.md)　·　[历年索引 · 1950–2026](history/年份索引.md)　·　[全国及地方用卷](history/README.md)　·　[听力缺项](reports/README.md)　·　[整理规范](docs/整理规范.md)　·　[参与校对](CONTRIBUTING.md)

按**年份、场次和卷别**整理高考英语。可以直接读题，也可以从 JSON 取出整篇文章、题组、分角色台词、选项、答案和解析。多省共用一卷时，题文只存一份。

**已整理 3 套整卷**，共 57 个题组、201 个作答项、30 组听力原文。普通高考主目录从 1952 年起，历史索引另存 1950、1951 年的资料。索引包含待核资料和停考年份，完整题文的范围见下表。

## 收录哪些考试

只收**国家或省级普通高校统一招生**使用的英语试题。省级包括省、自治区和直辖市。**北京、天津、上海、重庆的普通高考统考卷照常收录**。普通本科和专科共用的卷子只收一份，专科专用卷不收。学考、会考只有与普通高考共卷时才按高考保留。独立春考还须满足同年英语难度要求。 见[收录标准与例外](docs/试卷收录标准.md)。

## 直接看卷

| 考试年份 | 试题、答案与解析 | 听力原文 | 结构化题目 | 卷别与来源 |
| --- | --- | --- | --- | --- |
| 2026 | [全国Ⅰ卷](papers/2026/national-i/README.md) | [10 组](papers/2026/national-i/listening.md) | [JSON](papers/2026/national-i/questions.json) | [来源](papers/2026/national-i/paper.json) |
| 2025 | [全国Ⅰ卷](papers/2025/national-i/README.md) | [10 组](papers/2025/national-i/listening.md) | [JSON](papers/2025/national-i/questions.json) | [来源](papers/2025/national-i/paper.json) |
| 2024 | [新课标Ⅰ卷](papers/2024/national-i/README.md) | [10 组](papers/2024/national-i/listening.md) | [JSON](papers/2024/national-i/questions.json) | [来源](papers/2024/national-i/paper.json) |

每套 150 分，保留第 1–65 题和两节写作的原号。展开各组下方可查答案、原文依据和解析。写作采用教学示例。听力原文按说话顺序保留一份，播放遍数按年份另记。仓库不收录声音文件。

[逐卷核验](reports/逐卷核验.csv) · [题组目录](reports/题组目录.csv) · [听力逐组核对](reports/听力逐组核对.csv) · [整卷数据索引](catalog.json)

## 历年卷别收集进度

2026 年 12 月 28 日更新。原登记 438 条，依据[逐卷判定](collection/收录范围.csv)，计入主目录 **401 条**。其中 389 条已有主要笔试材料，含 5 条参考或回忆稿。另有 9 条待补、3 场暂缓。主目录之外，19 条春考待核同年难度，10 条省级考区待证，8 条归档。详见[当前缺项](collection/缺卷索引.md)和[归档记录](collection/归档/README.md)。

[书刊定位](collection/书刊定位.csv) · [出版资料线索](collection/补缺书刊单.md) · [历次来源记录](collection/可信来源.md) · [听力材料核验](reports/README.md)

## 从哪里开始查

| 想找的内容 | 入口 |
| --- | --- |
| 1952 年起的统考题文及已归档的早期材料 | [早期汇编的 45 条题页记录](history/早期汇编题页.csv)，含副题和存疑材料 |
| 某年用哪套卷，听力是否另考 | [地区和场次](history/历年分地区用卷线索.csv) · [1999–2026 听力政策](history/分省听力政策.csv) |
| 近五年哪些卷已有题面和听力文字 | [27 套汇编目录](reports/已有汇编逐卷目录.csv) · [独立听力与听说待补](reports/独立听力与听说待补.csv) |
| 其他项目已有的材料 | [同类项目对比](research/README.md) · [卷名和原文线索](research/现有数据库逐条索引.csv) |
| 哪些书值得查 | [出版资料和版本对照](docs/出版资料.md) |

## 为什么保留卷别和版本

2026 年全国Ⅰ卷第 21 题问的是体育场**当月**赛程。有一份外部结构化资料把时间范围写成了赛季，答案字母却仍然相同。阅读 D 的四个问题也有版本差异。可查[三套卷阅读题逐题对照](reports/三卷阅读逐题比对.csv)。校对时要同时核原文、问题和选项。

## 本地使用

下载后在目录中运行 `python3 -B tools/check.py`，仅需 Python 3.10 及以上版本。修改题目后用 `python3 -B tools/render.py` 重新生成每卷的阅读页和听力稿。详细字段和校验范围见[整理规范](docs/整理规范.md)。

本项目为独立校订资料。题文、听力文字及所引作品的权利归各自权利人。句法与词义标注包含待复核内容，状态见题目数据。欢迎通过 [Issues](https://github.com/frangled123/gaokao-english/issues) 提交勘误或权利反馈，注明年份、卷别和题号即可。

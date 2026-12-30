# 中国高考英语历年试卷

[按年份查卷和下载](index/下载.md) · [题组索引](index/README.md) · [解析示例](#解析示例) · [重绘配图](#重绘配图) · [本地使用](#本地使用) · [许可与署名](#许可与署名) · [下载公开资料（ZIP）](https://github.com/frangled123/gaokao-english/archive/refs/heads/main.zip)

<!-- coverage:start -->
这里按年份、卷别和场次整理 **1952 至 2026 年**的普通高考英语试题。[全部 532 条卷次或分场记录](index/下载.md)都可以在线阅读、下载已核题面。**461 条已收齐整卷或整场，71 条只收录部分题组**，缺项写在各卷开头。

| 想获取的资料 | 可下载的内容 |
| --- | --- |
| 学生题面 | 532 份试卷 TXT，覆盖 12,150 个题组位置、30,767 个作答项。同一题组用于多套卷时，各卷保留原题号。 |
| 听力原文 | 376 份分角色 TXT，共 2,991 组。另有 17 份原文待补，139 份不要求随卷听力。仓库不提供录音。 |
| 定稿配图 | 174 份卷次或分场材料含图，共 570 个配图位置。可在题面中看图，也可下载对应的 SVG、PDF、PNG 或 JPG。 |
| 答案与解析 | [3 套解析示例](#解析示例)额外提供答案、原文依据和解析。其他 529 条记录提供已核题面及相应材料。 |
<!-- coverage:end -->

## 怎么查卷

**直接看一份卷**　打开[按年下载表](index/下载.md)，先点年份，再点卷名。以 [2026 年全国Ⅱ卷](papers/2026/全国Ⅱ卷/README.md)为例，可单独取用[试卷 TXT](papers/2026/全国Ⅱ卷/paper.txt)、[听力 TXT](papers/2026/全国Ⅱ卷/listening.txt) 和[题面数据](papers/2026/全国Ⅱ卷/materials.json)。读题和下载都无需安装 Python。

**一次下载全部资料**　[下载仓库 ZIP](https://github.com/frangled123/gaokao-english/archive/refs/heads/main.zip) 并解压。题面、听力文字和配图按年份与卷别放在 `papers/` 下。用表格软件打开 `index/试卷.csv`，可按「招生年」「卷别」「材料状态」筛选。表内文件路径都从仓库根目录算起。

| 想查什么 | 从哪里开始 |
| --- | --- |
| 某省某年使用哪套卷 | [历年分地区用卷线索](history/历年分地区用卷线索.csv) · [全国及地方用卷](history/README.md) |
| 哪些是整卷、还缺什么 | [试卷明细](index/试卷.csv) · [逐卷待核](index/待核.csv) |
| 某题的原号、题型和分值 | [题组明细](index/题组.csv)。例如筛选 2026 年全国Ⅱ卷的七选五，可查到第 36–40 题，共 5 小题、12.5 分。 |
| 听力和听说是否齐全 | [听力核验表](index/听力核验.csv)分列文字和录音的证据等级。[听力待核表](index/听力待核.csv)列出缺项和版本分歧。 |

## 解析示例

下面三套展示同一份材料如何组织题面、分角色台词、答案和解析。点击卷名先自行作答，再展开「答案与解析」。写作答案为教学示例。

<!-- examples:start -->
| 年份 | 整卷与解析 | 学生题面 | 分角色听力原文 | 题目与来源 |
| --- | --- | --- | --- | --- |
| 2026 | [全国Ⅰ卷](papers/2026/national-i/README.md) | [试卷 TXT](papers/2026/national-i/paper.txt) | [在线读](papers/2026/national-i/listening.md) · [听力 TXT](papers/2026/national-i/listening.txt) | [题目 JSON](papers/2026/national-i/questions.json) · [来源](papers/2026/national-i/paper.json) |
| 2025 | [全国Ⅰ卷](papers/2025/national-i/README.md) | [试卷 TXT](papers/2025/national-i/paper.txt) | [在线读](papers/2025/national-i/listening.md) · [听力 TXT](papers/2025/national-i/listening.txt) | [题目 JSON](papers/2025/national-i/questions.json) · [来源](papers/2025/national-i/paper.json) |
| 2024 | [新课标Ⅰ卷](papers/2024/national-i/README.md) | [试卷 TXT](papers/2024/national-i/paper.txt) | [在线读](papers/2024/national-i/listening.md) · [听力 TXT](papers/2024/national-i/listening.txt) | [题目 JSON](papers/2024/national-i/questions.json) · [来源](papers/2024/national-i/paper.json) |

3 套示例共 57 个题组、201 个作答项、30 组听力原文。可查[逐卷核验](reports/逐卷核验.csv)、[题组目录](reports/题组目录.csv)和[听力逐组核对](reports/听力逐组核对.csv)。
<!-- examples:end -->

## 重绘配图

在[按年下载表](index/下载.md)的「配图」列点击图片数量，即可打开对应的 `figures/` 目录。试卷 TXT 在原题位置标出文件名。图表和线稿可放大查看 SVG 或下载印刷 PDF，情境插画和照片保留对应的高清文件。

例如，[2019 年北京卷](papers/2019/北京卷/README.md)的书面表达第二节有[情境插画](papers/2019/北京卷/figures/002.png)。[2025 年全国Ⅰ卷阅读 A](papers/2025/national-i/README.md#reading)的两张图还提供了文字版。

| 图名 | 放大查看 | 打印 |
| --- | --- | --- |
| 2018 年各类运输方式的排放占比 | [SVG](papers/2025/national-i/figures/carbon.svg) | [PDF](papers/2025/national-i/figures/carbon.pdf) |
| 未来运输燃料 | [SVG](papers/2025/national-i/figures/future.svg) | [PDF](papers/2025/national-i/figures/future.pdf) |

<details>
<summary>展开预览两张重绘图</summary>

![2018 年各类运输方式的排放占比](papers/2025/national-i/figures/carbon.svg)

![未来运输燃料](papers/2025/national-i/figures/future.svg)

</details>

## 本地使用

读题、查表和下载文本都不需要运行脚本。按下面的方法处理 JSON 或参与校对时，使用 Python 3.10 或更高版本即可，无需安装第三方库。

### 获取数据

解压上方的 ZIP 后打开仓库目录，或在终端用 Git 下载。

```bash
git clone https://github.com/frangled123/gaokao-english.git
cd gaokao-english
```

以下操作都在仓库根目录进行。批量读取请以 [`index/试卷.csv`](index/试卷.csv) 的「题面文本」「听力文本」「配图目录」「材料数据」列为准。[`catalog.json`](catalog.json) 只列三套带完整解析的示例。

### 读取任意卷的题面和听力

在仓库根目录运行 `python3`，把下面的代码粘贴到交互窗口。更改 `year` 和 `name` 即可查其他卷。名称沿用试卷明细中的写法。

```python
import csv
from pathlib import Path

year, name = "2026", "全国Ⅱ卷"
with open("index/试卷.csv", encoding="utf-8-sig", newline="") as f:
    row = next(r for r in csv.DictReader(f)
               if r["招生年"] == year and r["卷别"] == name)

print(Path(row["题面文本"]).read_text(encoding="utf-8"))
if row["听力文本"]:
    print(Path(row["听力文本"]).read_text(encoding="utf-8"))
else:
    print(row["听力文本状态"])

if row["配图目录"]:
    print(list(Path(row["配图目录"]).iterdir()))

```

一般卷的 `materials.json` 按原卷顺序保存题组、选项、文字材料和图片路径。有完整解析的示例使用 `questions.json`。两种数据的字段见[整理规范](docs/整理规范.md)。

<details>
<summary>从解析示例中读取一道题的原文、问题、选项和答案</summary>

以 2026 年全国Ⅰ卷第 21 题为例。

```python
import json
from pathlib import Path

path = Path("papers/2026/national-i/questions.json")
groups = json.loads(path.read_text(encoding="utf-8"))
group = next(g for g in groups if g["key"] == "G26-en-Q21")
question = next(q for q in group["parts"] if q["key"] == "Q21")

print(group["english"]["passage"])
print(question["stem"])
for letter, choice in zip("ABCD", question["choices"]):
    print(f"{letter}. {choice}")

print("答案", question["answer"])
```

这组阅读的第 21–23 题共用 `english.passage`，各小题保存在 `parts` 中。听力台词保存在 `english.lines` 中。写作等独立题可直接在题组上读取答案和解析。

</details>

### 校验数据与生成阅读页

退出 Python 交互窗口后，在终端按需运行下列命令。这两个工具仅用于本地校对和生成文件，不会启动刷题网站、下载其他题文或向题库提交数据。

| 命令 | 用途 |
| --- | --- |
| `python3 -B tools/check.py` | 检查试卷目录、题号、分值、听力台词、文本文件和配图定稿是否一致。 |
| `python3 -B tools/render.py` | 修改源数据后，重新生成并覆盖阅读页、题面 TXT 和适用的听力稿，再执行校验。 |

## 收录范围与资料来源

收录国家或省级普通高校统一招生使用的英语试题，省级包括省、自治区和直辖市。本科与专科共用的卷子只收一份，专科专用卷不收。学考、会考仅在与普通高考共卷时收录。独立春考还须满足同年难度要求。详见[收录标准与例外](docs/试卷收录标准.md)。

<details>
<summary>查看采集进度、分场统计和早期记录</summary>

<!-- progress:start -->
采集目录共 580 项，整卷或整场齐备 461 项，部分题组 61 项。[逐卷待核表](index/待核.csv)另列 49 项分场材料、7 项早年卷、1 项待人工核对的卷次和 1 个同卷异名。后两类不宜算作找不到试卷。1998 年广东笔试不另计，试点听力仍缺同场题面及配套原文或录音。

按采集目录合并场次后，已核题组覆盖 522 项。北京的 8 次听说考试在索引里分列为 18 份附卷，因此索引有 532 条记录。详见[分场说明](index/README.md)。
<!-- progress:end -->

[历史索引](history/年份索引.md)另存 1950、1951 年的资料。[按年采集底表](collection/README.md)、[收录范围](collection/收录范围.csv)、[当时的缺项](collection/缺卷索引.md)和[归档记录](collection/归档/README.md)保留早期采集时的统计。查当前进度请以[试卷明细](index/试卷.csv)为准。

</details>

- **地区与考期**　[全国及地方用卷](history/README.md) · [各省听力政策](history/分省听力政策.csv) · [独立听力与听说](reports/独立听力与听说待补.csv)
- **版本核对**　[三套卷阅读题逐题对照](reports/三卷阅读逐题比对.csv) · [听力材料核验](reports/README.md) · [已有汇编目录](reports/已有汇编逐卷目录.csv)
- **书刊与出处**　[早期汇编题页](history/早期汇编题页.csv) · [出版资料](docs/出版资料.md) · [书刊定位](collection/书刊定位.csv) · [补缺书刊单](collection/补缺书刊单.md) · [来源记录](collection/可信来源.md)
- **相关项目**　[同类项目对比](research/README.md) · [卷名和原文线索](research/现有数据库逐条索引.csv)

## 许可与署名

| 你想使用的内容 | 适用许可 | 如何使用 |
| --- | --- | --- |
| [工具程序](tools/)和文档中的原创代码示例 | [MIT](LICENSES/MIT.txt) | 可修改、分发和商用。分发代码副本或其实质部分时保留版权和许可声明。 |
| 数据的原创选择、编排和标注，原创解析，以及项目有权许可的原创绘图和重绘部分 | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans) | 仅限非商业性使用。分享时署名、附来源与许可链接、注明修改，分享改编作品时按相同方式授权。 |
| 原始试题、听力原文、引用文章、第三方图片等 | 保留原权利人的权利 | 上述两份许可不涵盖这些材料。使用前请按原始来源核对。 |

同一份文件可包含不同权利人的内容。例如，转载项目原创解析时，所附的阅读原文和原题仍需单独核对使用依据。详见[分项授权说明与署名示例](LICENSE.md)及 [CC 许可全文](LICENSES/CC-BY-NC-SA-4.0.txt)。

## 参与校对

欢迎按[校对指南](CONTRIBUTING.md)通过 [Issues](https://github.com/frangled123/gaokao-english/issues) 补充来源、提交勘误或反馈权利问题。请注明年份、卷别、场次和原题号。核对时请同时检查原文、问题和选项。2026 年全国Ⅰ卷第 21 题就有过「当月」被误写为「赛季」、答案字母却相同的情况。

仅提交有权公开分享的材料。部分句法与词义标注仍待复核，状态见题目数据。

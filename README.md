# BOSS直聘求职助手

把真实经历写成一份针对岗位的简历，再用同一份事实写打招呼语。可以单独生成简历，也可以在多次投递时复用候选人画像，按版本复盘哪些经历值得写得更清楚。

**先看一个案例**　[候选人口述与 JD](examples/input.md) · [一页 PDF](examples/resume.pdf) · [简历正文](examples/resume.md) · [本人核对单](examples/resume-review.md)

比如，岗位要求解决“文档更新后仍搜出旧条款”的问题。只写“熟悉 RAG，具备丰富的知识库优化经验”，招聘者很难判断候选人具体做过什么。用案例里已有的事实，可以写得更清楚。

> 用 Python 将错答工单按漏检、搜到旧条款等原因归类。在 Elasticsearch 中为商品别名配置同义词，并按商品型号和条款生效日期过滤结果。
>
> 团队用同一批 200 条脱敏工单做离线评测，检索 Top 3 命中率从 68% 升至 81%。

第一条能追问实现，第二条说清数字是谁测的、测的是什么。没有量化数据时写实际交付的功能或文档即可。案例中的人名、单位和数字均为虚构。

## 快速使用

在支持本地技能的 AI 助手里安装 [resume-optimizer](resume-optimizer/SKILL.md)，附上简历或口述经历。岗位描述（JD）可选。直接发送这段话即可试用。

> 请根据我的经历和这份 JD 生成投递简历，重点写我亲手做过的工作。给我 Markdown 和一份可复制文字的 PDF，把缺口、依据和待确认问题单独放进核对单。不要公开客户名。

| 文件 | 怎么用 |
| --- | --- |
| `resume.md` | 可编辑的投递正文。核对联系方式、日期和成果归属后使用。 |
| `resume.pdf` 或 `resume.html` | 按需导出的单栏排版稿。PDF 使用本地浏览器生成。 |
| `resume-review.md` | 只给本人看。对照 JD 找出有直接经验、仅有相关经验、尚未确认和明确不符合的条件。 |

只给 JD 时，助手会先索取实际经历。只给经历时，可以先做通用版。如果你已有旧版 `candidate-profile.md`，可以直接使用，缺失的单位、日期或教育经历按原始材料补充。

## 如何兼顾 GEO 和真人阅读

[GEO 原论文](https://arxiv.org/abs/2311.09735)研究网页内容在生成式搜索答案中的可见性。这里借用它的思路，把目标限定为 **AI 能准确复述简历里的事实**。项目不推测 BOSS直聘内部算法，不承诺排名、过筛率或回复率。

- **AI 能否准确复述**　只读正文，分清求职方向与真实职务、个人动作与团队成果、离线评测与线上效果。每个关键判断都应能指回原句。JD 里的加分项不能变成候选人的技能。
- **招聘系统能否提取**　采用可选中文字、常规栏目、单栏阅读顺序。姓名和联系方式放正文。设计参考了 [Greenhouse 列出的解析问题](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse)。
- **招聘者能否扫读**　开头优先展示最相关的一件事，术语跟着动作出现。朗读后删掉空泛自评，再用一个面试追问检查表述。可参考 [Harvard 简历写作指南](https://careerservices.fas.harvard.edu/resources/create-a-strong-resume/)。

## 组合使用

| 想做什么 | 使用的技能 | 可以这样说 |
| --- | --- | --- |
| 整理一次、多岗位复用 | [resume-profile-extractor](resume-profile-extractor/SKILL.md) | “从简历和补充说明中提取画像，标明来源和不能公开的内容。” |
| 针对岗位改简历 | [resume-optimizer](resume-optimizer/SKILL.md) | “用我的画像投这个岗位，保留实习和个人项目的性质。” |
| 创建或更新个人打招呼技能 | [greeting-skill-generator](greeting-skill-generator/SKILL.md) | “根据画像和投递正文，生成我的打招呼技能。” |
| 写一条打招呼语 | `ai-job-greeting`（上一步生成，可改名） | “这是 JD，帮我写一条能发给招聘方的打招呼语。” |
| 比较投递结果 | [boss-funnel-review](boss-funnel-review/SKILL.md) | “这两版简历都投了后端岗，比较投递后 7 天内的面试邀约，指出一处值得改的内容。” |

打招呼技能返回简评、打招呼、投递提示。只有中间一段给招聘方看。候选人画像、核对单和生成的个人技能可能包含隐私，请保存在自己的工作目录。分享本仓库时不要附上个人材料。

## 安装

从仓库根目录复制需要的**整个技能目录**。下面是首次安装到 Codex 用户目录的示例。使用 QoderWork 时可把目标目录改成 `~/.qoderworkcn/skills`。已有同名技能时先保留自己的定制内容。

**Windows PowerShell**

```powershell
$dest = Join-Path $HOME ".codex/skills"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item -Recurse -Destination $dest -LiteralPath "resume-optimizer", "resume-profile-extractor", "greeting-skill-generator", "boss-funnel-review"
```

**macOS / Linux**

```bash
dest="$HOME/.codex/skills"
mkdir -p "$dest"
cp -R resume-optimizer resume-profile-extractor greeting-skill-generator boss-funnel-review "$dest/"
```

## 在本地试排版

写 Markdown 无需运行脚本。需要排版时，使用 Python 3.9+，无需安装 Python 第三方包。PDF 还需本机 Chrome、Edge 或 Chromium 和支持中文的字体。没有合适的浏览器时可只导出 HTML。

```bash
python resume-optimizer/scripts/render_resume.py examples/resume.md -o resume.html
python resume-optimizer/scripts/render_resume.py examples/resume.md -o resume.pdf
```

脚本只处理简历正文，支持 `# 姓名`、`## 栏目`、`### 单位与职位｜日期`、`- 要点` 和每行一段的纯文本。文件使用 UTF-8，网址直接写全。输出文件已存在时换一个文件名。脚本能拦截常见的画像和内部标记，投递前仍需人工核对内容与分页。

运行 `python -m unittest discover -s tests -v` 检查导出行为。若已安装 `pdfplumber` 且检测到浏览器，还会重新导出案例 PDF，将提取的全文和原稿按阅读顺序比对。修改技能后可用[人工验收场景](tests/scenarios.md)复查实际生成的内容。

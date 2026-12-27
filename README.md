# BOSS 直聘打招呼助手

给一段自己的经历，贴一份职位描述（JD）或岗位截图，拿到一条可以直接复制的开场白。

经常投不同岗位？把经历和说话习惯存成自己的打招呼 Skill，以后发 JD 就行。

## 同一个人，投两个岗位

假设你给售后客服做过知识库搜索，也写过条款导入接口。平时习惯说“你好”，不爱每次都问“方便聊聊吗”。

**岗位一 · 客服搜索，想解决政策更新后还搜到旧条款的问题**

> 你好，我之前给售后做过知识库搜索。你们提到的旧条款问题我也碰到过，当时是按商品型号和生效日期来筛的。

**岗位二 · Python 后端，负责批量导入和重复提交处理**

> 你好，我用 FastAPI 写过一个条款导入接口。运营把同一份文件传两遍，第二次会直接返回原来的记录，不会再存一份。

两个例子来自同一份虚构经历。第一条聊客服遇到的麻烦，第二条聊接口的实际行为。每次挑一件对方容易接话的事。

## 只写一条

装好 [greeting-skill-generator](greeting-skill-generator/SKILL.md) 就能试。可以用已有简历，也可以随口讲一段，省去填表和建档。

> 帮我写条 BOSS 开场白。这家连锁餐饮招运营，要跟门店一起分析退单。我之前当过门店运营助理，每周统计退款原因，后来和店长把手填原因改成了五个选项。用“您好”开头，短一点。

默认只返回消息正文。

> 您好，我之前在门店做运营助理，每周都会整理退款原因。原来要店员自己填，后来我和店长把它改成了五个选项。

想改口吻也可以直接说“这句太正式了，保留我原来的开头”“对面是技术负责人，多讲一句怎么做的”。需要判断岗位是否合适时，补一句“给我完整三段式”，会附上简评和投递提示。

## 生成自己的打招呼 Skill

1. **说一次自己的经历和习惯。** 可以发简历、项目介绍，或贴一两条自己觉得顺口的旧消息。语气样本只用来参考说法。
2. **明确要求保存。** 例如“帮我生成个人打招呼 Skill，主投 Python 后端。用短句，不说贵司，不提客户名。”默认生成 `ai-job-greeting/SKILL.md`，也可以自定义名称。
3. **以后直接贴岗位。** 用生成的个人 Skill 发 JD 或截图。换岗位时会重新选经历。只想临时换个语气，直接说就行。要长期保留，再要求更新个人 Skill。

已经用过旧版？用原来的 `candidate-profile.md` 说“更新我的打招呼 Skill，默认只给一条能发的消息”，就可以把新规则带进个人技能。

已有经历不够时，助手会问你实际做过哪一块。要求里写了某项技术，不代表你用过。个人技能和画像可能含有求职信息，请保存在自己的目录里。助手只起草消息，发送由你决定。

## 安装

从仓库根目录把需要的技能文件夹复制到 AI 助手的技能目录。下面的首次安装命令只复制核心技能。以 Codex 为例，QoderWork 用户可以把目标目录改为 `~/.qoderworkcn/skills`。

**Windows PowerShell**

```powershell
$dest = Join-Path $HOME ".codex/skills"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item -LiteralPath "greeting-skill-generator" -Destination $dest -Recurse
```

**macOS / Linux**

```bash
mkdir -p "$HOME/.codex/skills"
cp -R greeting-skill-generator "$HOME/.codex/skills/"
```

另外两个技能按需复制，写开场白时可以只安装核心技能。

- [resume-profile-extractor](resume-profile-extractor/SKILL.md) 帮你从已有简历、口述和偏好中整理可复用的候选人画像。
- [boss-funnel-review](boss-funnel-review/SKILL.md) 对照实际发出的开场白和招聘方反馈，区分礼貌拒绝、追问经历、索要简历等结果。

调整提示词后，可以用[试用场景](tests/scenarios.md)检查选材、语气、隐私和复盘结果。

## 需要制作简历？

下面是独立的开源项目，按需选用。

- [CocoCV](https://github.com/wycocoyu/cococv) 适合用中文对话整理经历，选择模板并预览排版。
- [ai-auto-resume](https://github.com/Kidding-Ma/ai-auto-resume) 可以从旧简历和零散的项目笔记生成 PDF 和可编辑的 TeX 源文件。
- [Resume Matcher](https://github.com/srbhr/Resume-Matcher) 适合在一份主简历的基础上，针对不同 JD 分别改写。
- [Reactive Resume](https://github.com/reactive-resume/reactive-resume) 支持可视化编辑、实时预览及 PDF、Word 等格式导出。

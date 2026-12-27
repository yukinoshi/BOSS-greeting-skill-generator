# BOSS 直聘打招呼助手

可以直接写一条，也可以把自己的经历和说话习惯做成个人 Skill。以后选它，贴一张岗位截图，就能拿到一条可以复制的开场白。

假设你做过电商选品后台，也维护过组件库。同一份经历，投不同的前端岗可以这样开口。

**商家后台岗，想知道入职后先做哪块**

> 你好，我之前也做过选品后台，解决过翻页就得重新勾选的问题。想问下这个岗前期更偏选品还是库存？

**组件库岗，团队在改进键盘操作**

> 你好，想跟你聊聊组件库这个岗。我之前给日期选择器加过键盘操作，看到你们也在改这块。

这两条用的是虚构经历。第一条有个想确认的问题，第二条已经有共同话题，不用硬凑一个问句。

## 第一次用

只需要 [greeting-skill-generator](greeting-skill-generator/SKILL.md) 这一个技能。它既能直接写一句，也能帮你做一个带个人经历的专属技能。

- **QoderWork**　打开上面的文件，下载原始 `SKILL.md`。在「扩展 → 技能 → 安装技能」上传这个文件。之后在输入框打 `/` 选择技能。[QoderWork 技能说明](https://docs.qoder.com/zh/qoderwork/skills)
- **Codex**　把整个 `greeting-skill-generator` 文件夹放进 `~/.agents/skills/`，输入 `$greeting-skill-generator` 选用。已有同名技能时更新原位置，避免重复安装。[Codex 技能说明](https://learn.chatgpt.com/docs/build-skills)

### 想先试一条

可以先用虚构材料试，不用上传自己的简历。选 `greeting-skill-generator`，附上[这张示例岗位截图](tests/merchant-job.png)，发下面这段话。

> 我做过电商选品后台，让运营翻页后还能保留勾选的商品。我想知道入职先做选品还是库存，帮我写条打招呼语。

也可以直接发文字，把经历和职位描述（JD）放在一起。

> 我在社区书店做过运营，每周末组织亲子共读，会把孩子们提的问题整理成下一期的选书单。这家儿童出版社招人策划线下阅读活动，帮我跟 HR 打个招呼，别太正式。

你会得到类似这样的消息。

> 你好，我之前在书店带亲子共读，会根据孩子们现场提的问题列下一期的书单。想聊聊你们的读者活动岗。

### 经常投岗位

**第一次**，选 `greeting-skill-generator`，附上简历、旧画像或一段口述，再告诉它自己的习惯。想沿用原来的流程，可以先用下方的画像提取技能整理简历。

> 帮我生成并安装个人打招呼 Skill，主投前端。我习惯用“你好”，说话简短，不提客户名。以后我贴岗位截图，你只给我一条能发的消息。

**以后**，选生成的 `ai-job-greeting`，直接贴 JD 或截图。它已经带上了可用的个人经历。若助手只交付了文件，先把生成的 `ai-job-greeting/SKILL.md` 安装好。

- 说“短一点，别用问号”，只改上一条。
- 换一张新岗位截图，重新选适合这份工作的经历。
- 说“给我完整三段式”，额外查看简评和投递提示。
- 想长期改口吻或补项目，用 `greeting-skill-generator` 更新个人技能。

## 用过旧版？

原来的“提取画像 → 生成个人技能 → 发 JD”仍然可用。**更新生成器不会自动改变之前生成的个人技能。** 如果还在收到固定三段长消息，先更新 `greeting-skill-generator`，然后选它发下面这段。

> 请从我提供的旧资料里保留真实经历、说话习惯和保密要求。默认只给一条能发的消息。另存为 my-boss-hello，保留旧版。

附上旧的 `candidate-profile.md` 或 `ai-job-greeting/SKILL.md` 即可，不必重新填表。以后选 `my-boss-hello` 试一份 JD。想原地升级时，把最后一句换成“更新原来的 ai-job-greeting”。

## 另外两个可选技能

- [resume-profile-extractor](resume-profile-extractor/SKILL.md) 从已有简历、口述和偏好中整理 `candidate-profile.md`，方便自己核对和更新。
- [boss-funnel-review](boss-funnel-review/SKILL.md) 对比实际发出的开场白，区分礼貌拒绝、追问经历、索要简历等反馈。

个人技能和画像里可能有求职信息，请留在自己的设备上。项目只起草消息。想检查调整后的效果，可以用这些[虚构场景](tests/scenarios.md)试写。

## 需要制作简历？

下面是独立的开源项目，按需选用。

- [CocoCV](https://github.com/wycocoyu/cococv) 适合用中文对话整理经历，选择模板并预览排版。
- [ai-auto-resume](https://github.com/Kidding-Ma/ai-auto-resume) 可以从旧简历和零散的项目笔记生成 PDF 和可编辑的 TeX 源文件。
- [Resume Matcher](https://github.com/srbhr/Resume-Matcher) 适合在一份主简历的基础上，针对不同 JD 分别改写。
- [Reactive Resume](https://github.com/reactive-resume/reactive-resume) 支持可视化编辑、实时预览及 PDF、Word 等格式导出。

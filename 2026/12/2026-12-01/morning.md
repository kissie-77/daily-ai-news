# 每日 AI 事件 · 2026-12-01
> 更新时间：2026-12-01 10:00（北京时间）｜收录范围：2026-11-30 10:00 ~ 2026-12-01 10:00｜摘要为自行整理，详情请以原文为准。
## 1. OpenAI 与 Anthropic 同日呼吁为前沿 AI 设限
11 月 30 日，Anthropic 首席执行官阿莫代发文宣布，下一代前沿模型的预训练推迟至少六周至明年 1 月，并呼吁国会立法限制递归自我改进的速度。同日，OpenAI 在 ChatGPT 发布四周年之际发文，提出以模型困惑度等指标衡量能力阈值、跨越前须先证明安全保障。两家实验室罕见地在同一天转向“踩刹车”，而谷歌则在同一时期凭借 Gemini 4 系列在第三方调用支出上接连超过对手。
**来源**：[Developers Codex](https://developerscodex.com/openai-anthropic-ai-limits-google/)
## 2. Mistral 发布开源多模态嵌入模型 Clipstral
11 月 30 日，Mistral 发布 Mistral Multimodal Embed（代号 Clipstral），1.24B 参数，把图片、短视频片段与多语言文本映射进同一个 1024 维向量空间，权重与推理代码按 Apache 2.0 协议开源。模型由 4.09 亿参数视觉模块、5 千万参数视频时序模块与 7.83 亿参数文本模块组成，单张 H100 或 H200 即可部署，面向图库检索与企业内网搜索场景。
**来源**：[TestingCatalog](https://www.testingcatalog.com/mistral-releases-clipstral-open-multimodal-embedding-model/)
## 3. 小米开源 4B 多模态模型 Xiaomi-Lens-0
11 月 30 日，小米发布并开源 4B 多模态模型 Xiaomi-Lens-0，以 Qwen3.5-4B 为基座，仅新增特殊标记与一个轻量掩码解码器，新增参数不到总量 2%。模型能按自然语言指令识别画面目标、用边界框定位并沿轮廓分割，回答复杂视觉问题时还能标出推理依据的图像区域。模型权重、推理评测与两阶段训练代码已全部开放，相关技术已用于 HyperOS 的“灵感球”功能。
**来源**：[IT之家](https://www.ithome.com/1/034/580.htm)
## 4. 阿里千问发布全双工实时语音模型 Qwen-Audio-3.1-Live
11 月 30 日，阿里千问发布全双工实时语音模型 Qwen-Audio-3.1-Live，支持边听、边说、边办事，用户可在模型说话时随时插话补充，模型据此调整回应。模型采用双流交错架构，前台负责持续对话，后台并行执行推理与工具调用；在千问公布的十项双工子能力测试中综合均分 83.65，现已上线千问 AI 平台并提供 API 预览服务。
**来源**：[IT之家](https://www.ithome.com/1/034/426.htm)
## 5. 三大厂商同日下线旧模型，Gemini 2.5 接口今日起自动改道
11 月 30 日，OpenAI、Anthropic 与谷歌同日下线一批旧模型与工具：Claude Sonnet 4.5 正式从 API 退役，谷歌从 Antigravity 下架 5 款模型，OpenAI 则关闭 Agent Builder 等三项功能。12 月 1 日起，调用 gemini-2.5-pro 的请求将自动改道至 gemini-3.8-flash，gemini-2.5-flash 改道至 gemini-3.5-flash-lite；GPT-5 系列与 o3 将于 12 月 11 日关闭，开发者需尽快核查配置。
**来源**：[TechBytes](https://techbytes.app/posts/one-claude-model-retires-30-nov-two-gemini-ids-silently/)

# 每日 AI 事件 · 2026-12-04
> 更新时间：2026-12-04 10:00（北京时间）｜收录范围：2026-12-03 10:00 ~ 2026-12-04 10:00｜摘要为自行整理，详情请以原文为准。
## 1. MiniMax 发布多模态 MoE 模型 M4，总参数 2.74T、上下文 100 万 token
12 月 3 日，MiniMax 公开新一代原生多模态混合专家模型 MiniMax-M4 的技术报告与仓库，总参数达 2.74 万亿、每 token 激活 660 亿，上下文窗口为 100 万 token，权重即将开放。模型用稀疏注意力与 KV 缓存卸载到固态硬盘缓解显存压力，并以多教师在线策略蒸馏合并多个专家模型，官方称其在长程编程与智能体任务上推进了开放权重模型的前沿。
**来源**：[MiniMax](https://github.com/MiniMax-AI/MiniMax-M4)
## 2. Black Forest Labs 发布 FLUX 3.1 Image，1 兆像素生成仅需 3 秒
Black Forest Labs 推出图像生成与编辑模型 FLUX 3.1 Image，100 万像素出图约 3 秒、1600 万像素不到 15 秒，第三方 Elo 排名较上一代上升 14 位并超过 Nano Banana 2.1。模型新增蒙版局部编辑与精确位置控制，提供快速与质量两档，100 万像素单图价格分别为 0.015 与 0.030 美元，面向电商目录、虚拟试穿等大批量场景。
**来源**：[Black Forest Labs](https://bfl.ai/blog/flux-3-1)
## 3. 谷歌发布开源医疗模型 MedGemma 2，原生支持工具调用
谷歌宣布面向医疗 AI 开发者的开源模型 MedGemma 2 正式可用，基于 Gemma 4，把链式推理与结构化函数调用结合，可生成 SQL 与 FHIR 查询调取病历、编写临床评分代码并引用指南原文。模型提供每 token 激活 40 亿的 260 亿参数 MoE 版与适合移动设备的 E4B 版，可部署在医院本地服务器、私有云乃至离线工作站。
**来源**：[Google Research](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)
## 4. 微软发布语音识别模型 MAI Transcribe 2.5，覆盖 65 种语言
微软发布语音识别模型 MAI Transcribe 2.5，支持 65 种语言与最多 1 万个关键词偏置，一小时音频可在 6 秒内转写完成，定价为每小时音频 0.10 美元。官方称其在原有 60 种语言上词错误率较上一代相对降低 23%，复杂会议中的说话人区分错误率降低 66%，已通过 Microsoft Foundry 等渠道开放。
**来源**：[Microsoft AI](https://microsoft.ai/news/mai-transcribe-2-5/)
## 5. Cognition 完成超 30 亿美元融资，估值达 780 亿美元
12 月 3 日，编程智能体 Devin 的开发商 Cognition 宣布以 780 亿美元估值融资超 30 亿美元，由 Founders Fund、General Catalyst、Lightspeed、Khosla Ventures 与 Avenir 领投。公司称自 9 月上一轮以来 Devin 每日合并的拉取请求增长 95%，收入年化运行率从近 9 亿美元升至超 14 亿美元，新资金将投向多智能体协作与软件安全两条线。
**来源**：[Cognition](https://cognition.com/blog/cognition-at-78b)
## 6. 苹果发布 FastFrames 自回归视频扩散模型，实现交互级延迟
苹果机器学习研究团队发布 FastFrames 系列自回归视频扩散模型，在不牺牲质量的前提下把视频生成压到交互级延迟。团队发现 VAE 解码与 KV 缓存更新等常被视为固定实现的环节占端到端延迟一半以上，遂以轻量替代方案替换；13 亿参数版在单张 B200 上每帧仅 36 毫秒，140 亿参数版在 8 张 B200 节点上每帧 45 毫秒。
**来源**：[Apple Machine Learning Research](https://machinelearning.apple.com/research/fastframes-video-generation)

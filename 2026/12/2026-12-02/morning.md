# 每日 AI 事件 · 2026-12-02
> 更新时间：2026-12-02 10:00（北京时间）｜收录范围：2026-12-01 10:00 ~ 2026-12-02 10:00｜摘要为自行整理，详情请以原文为准。
## 1. 亚马逊发布首个开源权重前沿模型 Ergo
12 月 1 日，亚马逊在 re:Invent 2026 上发布首个自研开源权重前沿模型 Ergo，面向编程与企业智能体长流程任务，采用 1.1 万亿参数混合专家架构，每 token 仅激活 550 亿参数，在 Bedrock 上推理速度超过每秒 400 token。配合新发布的 Trainium3SR 推理系统，Ergo Turbo 模式可达每秒 2200 token；模型权重已在 Hugging Face 开放下载，Bedrock 定价为每百万输入 token 1 美元、输出 3 美元。
**来源**：[About Amazon](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)
## 2. 英伟达发布 Nemotron 4 开源模型家族，首款 2027 年初上线
12 月 1 日，英伟达在 GTC 华盛顿大会上发布开源模型家族 Nemotron 4，面向长流程编程与企业知识智能体，首款 Nemotron 4 Super 计划 2027 年初推出，宣称在编程、数学与多语言基准上 token 生成速度最高提升 5 倍。同期还将推出 80 亿参数的决策模型 Nemotron 3.5 Decision，计划 12 月中旬发布，专为智能体的工具选择与快速判断设计；另有面向机器人、生物与自动驾驶的多个行业开源模型一并亮相。
**来源**：[GlobeNewswire](https://www.globenewswire.com/news-release/2026/12/01/3412678/0/en/nvidia-open-models-advance-frontier-for-enterprises-and-industries.html)
## 3. Anthropic 公布 Claude 发现的格密码理论弱点，强调现有加密不受影响
Anthropic 发布四篇格密码学理论论文，核心成果由未发布的 Claude 模型发现：一种量子算法在理论上能更快求解 ML-KEM 与 ML-DSA 两种后量子标准背后的部分数学难题，但仅在远超实际部署的密钥尺寸下才有优势。Anthropic 明确表示，现有系统不受实际威胁，ML-KEM 与 ML-DSA 仍是推荐标准；论文与 Lean 4 形式化证明已在 GitHub 公开，并提前分享给外部密码学家评审组与美国政府。
**来源**：[Security Affairs](https://securityaffairs.com/204448/ai/anthropic-claude-discovers-new-weaknesses-in-lattice-cryptography.html)
## 4. 谷歌 DeepMind 发布开源模型 CellGemma，预测细胞对药物的反应
12 月 1 日，谷歌 DeepMind 发布开源基础模型 CellGemma，可预测人体细胞对候选药物、细胞因子、CRISPR 扰动等干预的反应，基于 Gemma 4 E4B 架构、训练数据覆盖 5.64 亿个细胞状态，单张工作站 GPU 即可运行。与学术伙伴合作中，模型完成超百万次虚拟筛选，找出的候选药物经实验室验证能让原本耐药的甲状腺癌细胞对 CAR T 免疫疗法重新敏感；权重以 Apache 2.0 协议在 Hugging Face 开放。
**来源**：[Google Blog](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)

# 每日 AI 事件 · 2026-11-30

> 更新时间：2026-11-30 10:00（北京时间）｜收录范围：2026-11-29 ~ 2026-11-30｜摘要为自行整理，详情请以原文为准。

## 1. 通义发布音频决策模型 Qwen-Audio-Jev，一次前向推理直接输出判断结果

Qwen 团队开源了音频决策模型 Qwen-Audio-Jev，它不再用自回归方式生成自由文本答案，而是通过专门的决策头，在一次前向推理中直接给出分类概率或评分。模型覆盖语音、声音与音乐三大类任务，支持选项选择、命题判定与质量打分三种输出形式，另有轻量版支持 160 毫秒步进的流式推理，适合实时语音场景。

**来源**：[GitHub](https://github.com/QwenAudio/Qwen-Audio-Jev)

## 2. LlamaIndex 开源 810 万参数 OCR 模型 OCRia-nano-1，纯 CPU 解析文档

LlamaIndex 发布了 OCRia 家族中最小的模型 OCRia-nano-1，仅 810 万参数，可在普通 CPU 上完成文档解析，无需 GPU。它能识别文字、还原表格并恢复页面版式，在自家 ParseBench-2 评测中取得 59.2 分，单核每页平均耗时约 426 毫秒，定位是海量文档积压的低成本首道解析。

**来源**：[MarkTechPost](https://www.marktechpost.com/2026/11/28/lamaindex-ocria-nano-1-cpu-document-parser/)

## 3. 黑五 AI 购物代理交易创纪录，个别消费者授权支出超 1 万美元

Stripe 与 Link 的交易数据显示，今年黑色星期五成为 AI 购物代理最繁忙的一天，交易量较此前纪录增长 36%，支出增长 95%，其中个别消费者授权的单笔购物超过 1 万美元。三分之一的购物者是首次使用 AI 代理下单，零售是占比最大的品类。这一趋势也引发平台博弈，亚马逊此前已封禁并起诉部分未经授权代下单的购物代理。

**来源**：[The Decoder](https://the-decoder.com/some-shoppers-let-ai-agents-spend-more-than-10000-on-black-friday-stripe-data-shows/)

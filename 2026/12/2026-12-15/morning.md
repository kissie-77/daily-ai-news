# 每日 AI 事件 · 2026-12-15
> 更新时间：2026-12-15 09:59（北京时间）｜收录范围：2026-12-14 ~ 2026-12-15｜摘要为自行整理，详情请以原文为准。

## 1. DeepSeek 更新 V4.1-Flash-1214，英伟达与昇腾联合训练、价格不变
DeepSeek 于 12 月 14 日把 V4.1 Flash 更新到 1214 版本，称该模型由英伟达 GPU 与昇腾 950DT 联合训练，现已在网页、App 与 API 同步上线。API 调用方式和价格保持不变，继续用 `deepseek-flash` 即可访问新版；多家报道提到这一版重点强化了并行工具调用、长程智能体任务与桌面操作能力。
**来源**：[DeepSeek API 文档](https://api-docs.deepseek.com/updates/)

## 2. OpenAI 推出 Skydive，ChatGPT 可实时看屏操控 Mac
OpenAI 在 ChatGPT 的 Mac 应用中上线 Skydive，用户边说或边打字，它就能看着实时屏幕画面在应用与文件之间导航、输入并完成任务。OpenAI 称其默认速度比原有电脑操作功能快 17 倍、最快档达 26 倍，且不保存屏幕图像、视频或音频；目前面向欧洲经济区、英国和瑞士以外的 Pro 用户及全球 Business Premium 用户开放。
**来源**：[MacRumors](https://www.macrumors.com/2026/12/14/openai-skydive-real-time-mac-control/)

## 3. 谷歌个人版 Gemini agent 在四国免费上线，可主动提醒并后台办事
谷歌在 Gemini 应用中新增个人版 Gemini agent，以一条持续对话承接日常事务，先在美国、加拿大、澳大利亚和韩国免费推出，明年初再扩展到更多国家。它可连接 Gmail、日历、云端硬盘等应用做晨间汇总、提醒日程冲突、比价追踪优惠，部分地区还能代打商家电话或用 Google Pay 购物，发送消息、付款等动作需用户批准。
**来源**：[Google 官方博客](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)

## 4. 腾讯混元发布语音识别模型 Hy ASR 3.0，覆盖九大汉语方言区
腾讯混元 12 月 14 日发布语音识别模型 Hy ASR 3.0，支持官话、粤语、闽语、吴语、客家话、湘语、晋语、赣语、徽语等九大汉语方言大区，并能结合上下文分辨同音词。官方称其在公开数据集与内部真实业务测试中错误率领先同类模型，还提供高召回与通用两档热词增强；该模型已上线元宝、腾讯云、WorkBuddy、ima 等平台。
**来源**：[凤凰网科技](https://tech.ifeng.com/c/8yr5RLC7e20)

## 5. 字节跳动发布 Seed3D 3.0，1 至 6 张图生成可精修的 3D 模型
字节跳动 Seed 团队 12 月 14 日发布 3D 生成大模型 Seed3D 3.0，输入 1 至 6 张不同角度参考图即可生成带材质的立体模型，几何分辨率最高 4K、纹理最高 8K，并输出可随光照变化的 PBR 材质。新版还支持把模型按语义拆成部件单独精修再拼回，面向物理仿真与工业设计等生产场景，现已在即梦上线，火山引擎 API 将后续开放。
**来源**：[xiaohu.ai](https://xiaohu.ai/article/seed3d-3/)

## 6. Anthropic 为 Claude Enterprise 上线 Auto 模型路由，按任务自动选模型
Anthropic 为 Claude Enterprise 推出测试版模型路由 Auto，管理员开启后，它会读取每个新对话的第一条消息，在 Haiku 5.5、Sonnet 5.5 与 Opus 5.5 之间自动选择模型和投入程度。简单任务交给小模型、多步骤或高风险工作交给 Opus，路由本身不另收费，对话按所选模型的标准价计费，成员仍可手动改选其他模型。
**来源**：[Claude 官方](https://claude.com/resources/articles/auto-model-router)

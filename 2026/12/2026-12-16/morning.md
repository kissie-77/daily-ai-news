# 每日 AI 事件 · 2026-12-16
> 更新时间：2026-12-16 10:00（北京时间）｜收录范围：2026-12-15 ~ 2026-12-16｜摘要为自行整理，详情请以原文为准。
## 1. 谷歌发布音乐模型 Lyria 4，哼唱也能生成完整歌曲
谷歌 DeepMind 发布 Lyria 4，会先规划前奏、主歌与副歌等歌曲结构，再生成约 45 秒至 5 分钟的音频。用户可上传哼唱或乐器片段作参考，试听后只改某段歌词、乐器或片段，无需整首重做；现已在 Google Flow Music、Gemini API 与 AI Studio 等渠道上线。
**来源**：[Google Blog](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)
## 2. 国行 Apple 智能正式上线，Siri 等入口可调用阿里千问
苹果随 iOS 27.3 等系统更新，面向中国大陆用户上线 Apple 智能首批功能，覆盖实时翻译、写作工具、视觉智能与照片消除等。阿里千问作为可选扩展接入 Siri、写作工具和视觉智能，用户需手动启用，每次向千问发送问题或文档前系统都会征求同意；新一代 Siri AI 暂未同步上线。
**来源**：[新浪财经](https://finance.sina.com.cn/wm/2026-12-15/doc-inkeermu7542009.shtml)
## 3. 阿里发布世界模型 HappyOyster 1.5，文字指令约 1 秒改画面
阿里发布实时视频生成世界模型 HappyOyster 1.5，支持文本、图像和语音输入，可连续生成 3 分钟以上的 720p 音画视频。新增的实时文本指令能让用户在生成途中改变角色行动、剧情或场景，阿里称画面响应最快约 1 秒，并以 3D 增强时空记忆维持场景一致性。
**来源**：[奇链](https://www.dbyun.net/article/19753)
## 4. 英伟达正式发布开源决策模型 Nemotron 3.5 Decision
英伟达发布首款开放权重决策模型 Nemotron 3.5 Decision，约 84.9 亿参数，权重已在 Hugging Face 免费开放。它不生成长文本，而是对给定选项输出概率，面向智能体内部的路由、工具选择与安全检查等高频判断，英伟达称单次决策中位延迟约 18 毫秒。
**来源**：[GPUJournal](https://gpujournal.ai/story/nemotron-3-5-decision-open-weights-dec-15)
## 5. Claude Code 上线双向语音对话 Beta，口述需求即可改代码
Anthropic 为 Claude Code 开放双向语音对话测试，Pro、Max、Ultra 与 Team 用户可在桌面端和网页端口述要开发或修改的内容，Claude 会语音回应并把需求交给当前编程会话执行。语音功能在云端与本地会话均可使用，但执行部分命令前仍需人工确认，移动端暂不在测试范围内。
**来源**：[IT之家](https://www.ithome.com/1/042/535.htm)
## 6. OpenAI 研究：模型动态改写利用代码，NGINX 漏洞利用次次成功
OpenAI 公布研究称，在高负载测试服务器上，写死的 NGINX HTTP/2 漏洞利用代码每次都失败，而由 GPT-6 Cyber 边运行边读取内存、动态调整的版本每次都实现了代码执行。该漏洞编号 CVE-2026-123007，已在 NGINX 1.30.7 与 1.31.9 中修复，OpenAI 借此提醒按「难以利用」低估漏洞严重性的评级方式需要重新审视。
**来源**：[Growth Engineer](http://growthengineer.ai/news/openai-shows-gpt-6-cyber-adapting-an-nginx-exploit-live-on-every-run)

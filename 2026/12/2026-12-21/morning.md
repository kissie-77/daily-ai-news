# 每日 AI 事件 · 2026-12-21
> 更新时间：2026-12-21 10:00（北京时间）｜收录范围：2026-12-19 10:00 ~ 2026-12-21 10:00｜摘要为自行整理，详情请以原文为准。
## 1. OpenAI 称内部模型证明 BSD 猜想秩等式，尚待数学界核验
OpenAI 将四份手稿与 Lean 形式化代码放入其公开数学仓库，称一款未发布的内部模型证明了有理数域上椭圆曲线的 Birch and Swinnerton-Dyer 猜想秩等式，主论文约900页。公司同时说明更强的首项系数公式在一般情形下仍未确定，克莱数学研究所也尚未认可这一结果。
**来源**：[Europa Circuit](https://europacircuit.com/future/openai-claims-ai-breakthrough-on-birch-and-swinnerton-dyer-conjecture)
## 2. 美国参议院通过 AI 芯片出口管制法案包，众议院周一表决
美国参议院于12月20日凌晨一致通过出口管制立法，将 AI Overwatch Act、Chip Security Act 与 MATCH Act 的版本合并推进。法案拟让国会对先进芯片出口拥有更大话语权，要求企业追踪芯片以打击走私，并推动盟友限制向中国出售更多芯片制造设备，下一步交众议院审议。
**来源**：[Nikkei Asia](https://asia.nikkei.com/economy/trade-war/us-senate-passes-export-control-legislation-amid-nvidia-concerns)
## 3. 华为盘古重写三大核心算子，昇腾上最高加速约3.5倍并开源
华为盘古团队开源升级版算子库，把 Indexer、SFA 与 mHC 三个主流大模型核心算子在昇腾生态上重写，Atlas A3 上相较原有实现取得约2至3.5倍加速。团队通过重新分配 Cube 与 Vector 的计算任务、减少数据搬运来优化，其中 mHC 在昇腾950上相对三段式 FP32 方案加速达3.34倍。
**来源**：[网易订阅](https://www.163.com/dy/article/LEKDMGVQ0511DSSR.html)
## 4. 韩国 Dalpha 完成470亿韩元 A 轮融资，开发人类行为基础模型 SIMO
韩国 AI 初创公司 Dalpha 于12月20日宣布完成470亿韩元 A 轮融资，累计融资达603亿韩元。其行为基础模型 SIMO 可根据初始状态与行动逐步预测个人和社会反应，公司计划将其用于零售选址、定价与消费产品上市等场景，并与 KAIST 等机构开展联合研究。
**来源**：[Deal Announcements](https://dealannouncements.com/articles/dalpha-banks-krw-47b-series-a-as-behavioral-ai-model-simo-takes-shape)
## 5. DeepSeek 开源 3FS vnext，披露约100 PiB 的 KV Cache 存储集群
DeepSeek 发布分布式文件系统 3FS 的 vnext 分支与15页系统论文，新增纠删码和通过 chunk API 直连存储服务的专用 KVCache 客户端。论文称其训练与推理集群日均服务超过100万亿 token、共存约1 EiB 数据，其中300节点专用实例以约100 PiB 固态盘承载 KV Cache，相关性能数据为公司内部生产测量。
**来源**：[AI Frontier Post](https://aifrontierpost.com/articles/deepseek-3fs-vnext-exbibyte-kvcache-dec19/)
## 6. 研究者披露 Gemini 对话标题曾可未登录实时获取，谷歌已修复
安全研究者 Paul Koeck 披露，Gemini 的实时通知服务 Punctual 曾把每用户通知的所有者误设为公开，移除账号过滤后，未登录也能订阅到其他用户的对话标题、会话标识与稳定伪名标识。谷歌已于11月19日标记修复，研究者复测确认不再收到对话事件，漏洞奖励为31337美元。
**来源**：[Paul Koeck](https://paul.koeck.dev/writeups/gemini-chat-titles)

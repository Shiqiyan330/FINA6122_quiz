# FINA6122 期末复习知识库

本知识库用于整理 FINA6122 课程的课堂讲授纪要、PPT、板书图片与配套练习题库，持续迭代更新以支持系统化温书与自测。

---

> [!CAUTION]
> **期末考试日期重要核对**：`2026-11-24` 课堂白板（`IMG_0309`–`0311`）明确写着 **`Final: Dec. 2 (Wed)`**（2026 年 12 月 2 日确为星期三，而录音转写曾误听为“12月7日周三”）。**请务必立即登录 Blackboard 核对最终考试时间与考场**；已布置作业最迟于**期末考试当天午夜前**提交！

## 1. 期末考试范围与复习策略速览

| 项目 | 课程说明与复习建议 |
| :--- | :--- |
| **期末考试时间与地点** | 白板标注 **`Dec. 2 (Wed)`（12 月 2 日周三）**（原录音误记 12 月 7 日，以 **Blackboard** 为准）；**考场与期中不同**。 |
| **期末考试范围** | **覆盖到 `04. 商品市场与远期定价` 结束**（含**期中考试内容**、股票估值/IPO/P/B/DDM、外汇与国际收支、商品与五类远期定价）。 |
| **不考内容边界** | 收官讲（`05`）内容**不计入期末考试**：期货（Futures）逐日盯市等价证明、期权、结构化产品、数字资产（Crypto / Stablecoin / CBDC）。 |
| **复习核心与作业截止** | **Lectures（课堂讲义与白板）+ Homework（Ch.3 & Ch.9 & Ch.10）** 为核心；**不再布置新作业，所有作业最迟于期末当天午夜前提交**。 |
| **答疑安排（Office Hour）** | 教师两个班分别为**周二、周三课前 1 小时**（无法到场可邮件另约）；TA 亦设有答疑时间。 |
| **贯穿全课核心主线** | **利率（I/R）**：经济与市场状况 $\rightarrow$ 货币政策（Fed / PBOC）$\rightarrow$ 市场利率 $\rightarrow$ 传导至债券、股票折现、外汇**利差**及商品/远期定价。 |

---

## 2. 知识库目录导航

### 课堂笔记与作业精解（`notes/`，已完整融合 10/27–11/24 白板照片与 Mermaid 导图）
- [01. IPO 机制、三地 P/B 制度对比与股息折现推导](notes/ipo-pb-and-ddm.md) *(2026-10-27)*
  - 覆盖：宏观—Fed—I/R—六大市场导图、中美 GDP/债/股体量对比、NP Corp IPO 资产负债表与 `P/B=3` 财富放大/圈钱/禁售期、中美港三地 7 列制度与税率总表、P/B 定义、零增长 & 换元法 Gordon Growth & 两阶段 DDM 推导。
- [02. 股票估值：股息折现、PE/PB 比率与公司治理](notes/equity-valuation.md) *(2026-11-03)*
  - 覆盖：Book Value（向后看）vs Intrinsic Value（向前看）、2/4 阶段 DDM、五大指数精确 `P/B & P/E` 对照表（含 HSI `1.2 / 14`）、白板复原版**建行 CCB DDM 估值（`¥10` 市价 vs `¥8.32` 理论价）**、三类董事与 `Jan 1–Dec 31 / 1Q Board Meeting` 时间轴。
- [03. 外汇市场、国际收支与人民币汇率制度](notes/fx-and-bop.md) *(2026-11-10)*
  - 覆盖：中美经常账户精确分解（`+$12,000亿 Goods - $4,500亿 Services - Small = +$7,500亿`）、`Convert into ¥` 条件与外汇占款（`¥22万亿` vs `M2 ¥360万亿`）、完整货币报价惯例表（`Per US$` vs `US$/per ccy`）、PBOC/SAFE 9:15 中间价与 $\pm 2\%$ 区间、CNY vs CNH、SWIFT vs CHIPS vs **CIPS（报文+支付合一、~2000 行、ONLY in CNH）**、美元四大主导占比（储备 57% / 贸易 40% / 交易 90% / **黄金能源 ~100%**）。
- [04. 商品市场、交易所机制与远期合约无套利定价](notes/commodities-and-forwards.md) *(2026-11-17)*
  - 覆盖：11/17 红框期末范围导图、交易室方法论、七大类活跃商品、郑州与芝加哥水运中心逻辑、Forward 合约定义与 `Cost of Carry`、五类标的 Strategy A vs B 复刻导图及公式总表、7 条新闻复盘。
- [05. 【拓展/不考】期货机制、期权基础、结构化产品与数字资产](notes/futures-options-and-digital-assets.md) *(2026-11-24)*
  - 覆盖（非期末范围）：`Dec. 2 (Wed)` 考务修正、交易所 Platform CCP 导图、Forward vs Futures MTM 卖/买对称数值表、衍生品四组区分、Long Call 收益图与两步现金流、`E-Currencies` 四维对照表及 10 条新闻复盘。
- [HW. 【期末必看】Chapter 3 & Chapter 9 作业精解与避坑手册](notes/homework-ch03-ch09.md)
  - 覆盖：Ch.3（P20, 22, 23, 24, 26, 28）与 Ch.9（P4, 5, 7, 10, 15, 18）完整解答及六大避坑清单。

### 苏格拉底式自测题库与离线刷题系统（参考 FTEC5510 架构）
- **交互式离线刷题页**：[quiz_system.html](quiz_system.html)（或入口页 [index.html](index.html)，直接双击即可在浏览器 `file://` 下离线运行）
  - 支持 **单选（`single`）** 与 **真·不定项选择（`multi`，可含 1 到多个正确选项）**
  - 内置 **💡 苏格拉底提示（`H` 键 / 提示按钮）**：先给不剧透答案的反问引导，再提交核对逐项解析与“再想一步”追问
  - 支持章节练习、全部随机、错题复习与错题本（连续答对 2 次自动移出），以及 JSON / JS 导入导出
- **分章题库源文件（`question_bank/`，共 120 题，其中期末核心 106 题）**：
  - [ch01-equity-valuation.json](question_bank/ch01-equity-valuation.json) — 18 题（核心期末范围）
  - [ch02-fx-and-bop.json](question_bank/ch02-fx-and-bop.json) — 26 题（核心期末范围）
  - [ch03-commodities-and-forwards.json](question_bank/ch03-commodities-and-forwards.json) — 26 题（核心期末范围）
  - [hw-ch03-ch09.json](question_bank/hw-ch03-ch09.json) — 24 题（**期末必刷**：Ch.3 & Ch.9 官方作业题型精练）
  - [wb-key-points.json](question_bank/wb-key-points.json) — 12 题（**期末必刷**：白板新增 IPO、三地税率、建行与外汇惯例）
  - [ch04-futures-options-digital.json](question_bank/ch04-futures-options-digital.json) — 14 题（拓展/不考）
- **合并与同步脚本**：[merge_questions.py](merge_questions.py)（运行 `python merge_questions.py` 可校验并重新生成 `quiz_database.json` 与 `quiz_data.js`）

---

## 3. 白板照片时间线与去重归档总表（`白板经济学笔记照片/` 共 60 张）

| 讲次日期 | 照片编号范围 | 数量 | 去重与合并说明 | 归入笔记 |
| :--- | :--- | :---: | :--- | :--- |
| **2026-10-27** | `IMG_0012`–`0034` | 19 | 拼接 `0014+0012+0013`、`0023+0024+0025`、`0031+0032`；剔除纯重复帧 `0015` 及早期半成品 `0021`/`0022`/`0026`（保留 `0019`/`0020` 独有 `圈錢` 与 `P/B=3`） | [01. ipo-pb-and-ddm.md](notes/ipo-pb-and-ddm.md) |
| **2026-11-03** | `IMG_0087`–`0101` | 12 | 拼接 `0099+0100+0101`；剔除早期版本 `0087`/`0097`；从底板擦痕复原建行 DDM（`¥8.32`）与董事局分类 | [02. equity-valuation.md](notes/equity-valuation.md) & [03. fx-and-bop.md](notes/fx-and-bop.md) |
| **2026-11-10** | `IMG_0152`–`0166` | 13 | **排除 `IMG_0152`（13:32 非本课 AI 推理照片）**；拼接 `0154–0156`、`0161+0163`；去重 `0162`/`0164` 过渡帧 | [03. fx-and-bop.md](notes/fx-and-bop.md) |
| **2026-11-17** | `IMG_0207`–`0219` | 9 | 拼接 `0207–0209`（叠加 `0210` 期末红框）、`0213+0214`、`0218+0219`；记录背景 `Cost of Carry` 与 7 类商品痕迹 | [04. commodities-and-forwards.md](notes/commodities-and-forwards.md) |
| **2026-11-24** | `IMG_0308`–`0321` | 7 | 拼接 `0308+0309`；合并更新版 `0310`（去重近重复帧 `0311`）；独立整理 `0312`/`0313`/`0321` | [05. futures-options-and-digital-assets.md](notes/futures-options-and-digital-assets.md) |

---

## 4. 后续资料维护约定

- **增量融合**：后续上传 PPT、板书截图、其他讲次的录音纪要或作业题时，将按主题合并补全对应笔记（保留公式推导、图表要点与课堂补充案例）。
- **错题与薄弱点追踪**：在后续问答中暴露的概念盲区，会同步回写至对应笔记的高频易错提示中。

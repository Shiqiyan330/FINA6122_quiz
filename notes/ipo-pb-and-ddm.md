# 01. IPO 机制、三地 P/B 制度对比与股息折现推导

> **整理依据**：`2026-10-27` 课堂白板照片（`IMG_0012`–`IMG_0034`，已去重并合并多张拼接板书；其中 `IMG_0015` 为 `0012` 重复帧，`IMG_0021`/`0022`/`0026` 为早期未完成版面，已分别由 `0027` 与 `0025` 取代）。  
> **下接讲次**：[02. 股票估值：股息折现、PE/PB 比率与公司治理](equity-valuation.md)  
> **配套作业精解**：[HW. Chapter 3 & Chapter 9 作业精解与避坑手册](homework-ch03-ch09.md)（含本讲板书布置的 `Ch. 3 #20, 22, 23, 24, 26, 28`）

---

## 0. 本讲定位与教材/作业任务

- **期末考试范围**：属于**期末核心考试范围**。
- **本讲教材与作业要求（`IMG_0013`）**：
  - `Reading`：教材 **Chapter 8**
  - `HW`：教材 **Chapter 3（P.92）# 20, 22, 23, 24, 26, 28**（对应正文 P.69–73），**Due at Final（期末考试当天午夜前提交）**

---

## 1. 宏观—利率—六大金融市场与学习方法论导图（`IMG_0014` + `0012` + `0013`）

```mermaid
flowchart LR
    subgraph Macro["宏观与货币政策传导"]
        R["Global / China / HK"] --> E["Eco"]
        E --> F["Fed."]
        F --> IR["I/R (Interest Rate)"]
    end

    subgraph Markets["Fin. Markets & Instruments"]
        M1["Money markets"]
        M2["Bonds\n(Corp / Gov)"]
        M3["Equities\n(Private / Public)"]
        M4["FX"]
        M5["Commodities"]
        M6["Others\n(Digital, Crypto, Deriv., Bespoke, etc.)"]
    end

    IR --> Markets

    subgraph Method["课程方法论 & 目标"]
        S1["1. What, why, how?\nStake Holders, interest max."]
        S2["2. Observe & ask (1.)"]
        S3["3. Repeat (1.) & (2.)"]
        S1 --> S2 --> S3
        S3 --> G1["(I.) How to think\n(II.) How to learn."]
    end

    Markets --> Method
```

- **核心抓手**：无论美国（Fed）还是中国/香港经济状况，最终都通过**利率（`I/R`）**把货币市场、债券、股票、外汇、商品与其他衍生品市场串联在一起；而持续学习的核心则是不断重复 **Observe（观察）→ 追问 What / Why / How（各利益相关方利益最大化）**。

---

## 2. 中美宏观与股债市场体量对比（`IMG_0016`）

课堂开篇对比了美国与中国实体经济及股债市场规模（`tr.` = 万亿 / Trillion）：

| 国家 | GDP | 债券市场（Bond） | 股票市场（Equity） |
| :--- | :--- | :--- | :--- |
| **US（美国）** | **32 万亿美元**（`$32 tr.`） | **128 万亿美元**（`$128 tr.`） | **65 万亿美元**（`$65 tr.`） |
| **China（中国）** | **140 万亿人民币**（约合 **20 万亿美元**） | **180 万亿人民币**（`¥180 tr.`） | **123 万亿人民币**（`¥123 tr.`） |

---

## 3. IPO 机制、资产负债表变化、P/B 乘数、“圈钱”与禁售期（`IMG_0019`, `0020`, `0024`, `0025`）

教师以虚构公司 **NP Corp** 为例，演示一家公司如何通过 **Initial Public Offering（IPO）** 改写资产负债表并成倍放大原始股东账面财富：

### 3.1 IPO 前后资产负债表（`B/S`）对照

| 阶段 | 资产端（`A.`） | 负债与股东权益端（`L.`） |
| :--- | :--- | :--- |
| **IPO 前（`NP Corp's B/S`）** | `Asset`：100 美元<br>**合计：100 美元** | `Borrow`（借款）：50 美元<br>`Equity`（净资产，**1 股**）：**50 美元**<br>**合计：100 美元** |
| **IPO 发行后（`After IPO`，按 `P/B = 3` 增发 1 股新股募资 150 美元）** | `A`：100 美元<br>`Cash`（新募现金）：**150 美元**<br>**合计：250 美元** | `Borrow`：50 美元<br>`Equity`：50 + 150 = **200 美元（共 2 股）**<br>**合计：250 美元** |

### 3.2 P/B 乘数与原始股财富放大链路

```mermaid
flowchart LR
    Pre["IPO 前原始净资产\n50 美元 (1 股)"] -->|"按 P/B = 3 增发 1 新股\n(募资 150 美元 / 圈钱 & Monopoly)"| PostBV["IPO 后 New Book Value\n50 + 150 = 200 美元 (2 股)"]
    PostBV -->|"市场按 P/B = 3 估值\n(200 × 3)"| MCap["New Market Cap\n600 美元"]
    MCap -->|"均分给 2 股\n(600 / 2)"| Orig["原始股单股市值\n300 美元 (账面成本的 6 倍!)"]
    Orig -->|"防止创始人立刻套现离场"| Lock["禁售期 Lock-up Period\n红字警告: I cannot sell"]
```

- **核心洞察**：
  - 按 `P/B = 3` 发行 1 股新股即可筹得 $3 \times 50 = 150$ 美元现金（板书旁注 **`Price-to-Book`** 与中文 **`圈錢`**，随后又标注 **`Monopoly`** 讨论高估值定价权）。
  - 发行后新净资产（`New Book Value`）升至 $200$ 美元，按市场 `P/B = 3` 倍对应总市值 `New Market Cap = 600` 美元，摊到 2 股每股值 **300 美元**——创始人原本 50 美元的 1 股瞬间翻到 **6 倍**！
  - 正因高估值 IPO 诱发“圈钱套现”冲动，监管制度强制设立 **禁售期（Lock-up Period）**，用板书红字强调 **`I cannot sell`**。

---

## 4. 中美港三地股市制度、散户结构与税率总表（`IMG_0027`）

白板完整比较了中国内地、美国与香港市场的估值倍数、禁售期监管、散户占比与税收制度（`IMG_0027` 为最终完整 7 列版面，取代早期未写全监管方名称的 `0021`/`0022`/`0026`）：

| 地区（Region） | 指数（Index） | `P/B` | 禁售期（`Lock-up-Periods`）与监管方 | 散户占比（`% in Retail`） | 企业所得税（`Corp tax`） | 个人所得税（`Income tax`） | 资本利得税（`Capital Gain Tax`） |
| :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- |
| **China（中国内地）** | `SZ`（深证）<br>`SH`（上证） | `3`<br>`1.5` | **12–36 个月**<br>（`CSRC` 证监会） | 占市值约 **20%**；其中：<br>• `Trade`（成交量）：**60–90%**<br>• `Hold`（持仓）：**25%** | **25%** | **3–45%** | • 企业：`Corp = Corp Income`<br>• 个人：**0**（`Ind. = Ø`） |
| **US（美国）** | `NASDAQ`<br>`S&P 500` | `5.4`<br>`5.5` | **90–180 天**<br>（`SEC`） | 占市值约 **10%**；其中：<br>• `Trade`（成交量）：**25%**<br>• `Hold`（持仓）：**40%** | **21%** | **10–38%** | • 长期（`LT`）：**20%**<br>• 短期（`ST`）：**按 `Income` 税率** |
| **HK（香港）** | `HSI`（恒指） | `1.2` | **6–12 个月**<br>（`SFC`） | 占市值约 **20%**；其中：<br>• `Trade`（成交量）：**40%**<br>• `Hold`（持仓）：**25%** | **16.5%** | **15%** | **0**（`Ø`） |

> [!TIP]
> **三地对比高频考点**：
> 1. **禁售期严厉度**：中国内地最长（**12–36 个月**，证监会 CSRC） $>$ 香港（**6–12 个月**，SFC） $>$ 美国最短（**90–180 天**，SEC）。
> 2. **A 股散户换手特征**：内地市场散户交易占比高达 **60–90%**（远高于美国 25% 与香港 40%）。
> 3. **资本利得税（CGT）**：香港个人与机构均 **免税（0）**，中国内地**个人免征（0）**，美国区分**长期（20%）**与**短期（并入普通所得税）**。

---

## 5. P/B 代数定义与股息折现模型（DDM）核心推导（`IMG_0030`–`0034`）

### 5.1 市净率（P/B Ratio）代数化简（`IMG_0030`）
$$\frac{P}{B} = \frac{\text{Price}}{\text{Book}} = \frac{\text{Total Market Value (Cap)}}{\text{Total Net Asset Value}} = \frac{\text{Market Cap} \,/\, \text{Total \# shares}}{\text{Total Net Asset} \,/\, \text{Total \# shares}} = \frac{\text{Market Price Per Share }(P)}{\text{Net Asset Per Share}}$$

### 5.2 零增长永续股息模型推导（`IMG_0031` + `0032`）
若股票自 `now` 起每年末（$t = 1, 2, 3, \dots$）永续派发固定股息 $D$，折现率为 $r$：

$$P = \frac{D}{1+r} + \frac{D}{(1+r)^2} + \frac{D}{(1+r)^3} + \cdots = D \times \left\{ \frac{1}{1+r} + \frac{1}{(1+r)^2} + \cdots \right\}$$

提取公因子 $\frac{1}{1+r}$，括号内剩余无穷级数恰好又等于 $P$ 本身：

$$P = \frac{1}{1+r} \times \Big\{ D + \underbrace{D \times \left[ \frac{1}{1+r} + \frac{1}{(1+r)^2} + \cdots \right]}_{=\,P} \Big\} = \frac{1}{1+r}(D + P)$$

两侧同乘 $(1+r)$ 移项化简得：
$$P(1+r) = D + P \implies \boxed{P = \frac{D}{r}}$$

### 5.3 固定增长模型（Gordon Growth Model）换元法推导（`IMG_0033`）
令换元因子 $X = \dfrac{1+g}{1+r}$，每年股息按 $g$ 永续增长：

$$P = DX + DX^2 + DX^3 + \cdots = X \times \Big\{ D + \underbrace{[DX + DX^2 + DX^3 + \cdots]}_{=\,P} \Big\} = X(D + P)$$

解得 $P(1 - X) = DX \implies P = D \cdot \dfrac{X}{1 - X}$，代回 $X = \dfrac{1+g}{1+r}$ 化简得：

$$\boxed{P = D \times \left(\frac{1+g}{r-g}\right)} \qquad (r > g)$$

### 5.4 两阶段增长 DDM 时间轴（`IMG_0034`）

```mermaid
flowchart LR
    N["now (t = 0)"] -->|"第 1..k 年\n(增长率 g_1, 折现率 r_1)"| K["t = k"]
    K -->|"第 k+1..无穷\n(增长率 g_2, 折现率 r_2)"| Inf["t = k+1 ... 无穷"]
    Inf -->|"先求阶段 2 终值\n再用 (1+r_1)^k 折现回 now"| N
```

- 板书手写了两阶段模型中 $g_2 > g_1$ 情形下对阶段 2 永续终值使用 $\dfrac{1}{(1+r_1)^k}$ 折现回 `now` 的思路（注：板书简记为 $P_{k+1} = D \cdot \frac{1+g_2}{r_2-g_2}$ 并在矢线上标 $\frac{P_{k+1}}{(1+r_1)^k}$；标准教材计算如 `Ch. 3 P24` 严格以阶段 1 末时点 $P_k = \frac{D_{k+1}}{r_2-g_2}$ 除以 $(1+r_1)^k$，两者在折现期数 $k$ 上一致，做题请以 [作业精解](homework-ch03-ch09.md) 标准下标为准）。

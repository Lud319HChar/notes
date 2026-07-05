---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_c2e3757f74f611f1b2f55254006c9bbf
    ReservedCode1: pNzH4ZQ0r5Nbw6d6mnlCSbS4WlJWs1nK2j9VJW9WfE54x8h8HPIDqiZDUw3/iWzfa/kPdEFRHKdRP75UhOTlElGdcQ+DGQu8Wn0WSD8VP0QTcZgqmn4bawnnX8aLeFtZ5jom48HVvFPzBc4iHBWf8IjLp3J+dIts38+88C6ZLQfsTE7KGh9JcbbFQCY=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_c2e3757f74f611f1b2f55254006c9bbf
    ReservedCode2: pNzH4ZQ0r5Nbw6d6mnlCSbS4WlJWs1nK2j9VJW9WfE54x8h8HPIDqiZDUw3/iWzfa/kPdEFRHKdRP75UhOTlElGdcQ+DGQu8Wn0WSD8VP0QTcZgqmn4bawnnX8aLeFtZ5jom48HVvFPzBc4iHBWf8IjLp3J+dIts38+88C6ZLQfsTE7KGh9JcbbFQCY=
---



# 蜂窝信号强度指标：RSRP-RSSI-RSRQ-SINR全解析

> 前置：[[天线与射频基础：dB、dBi、驻波比与天线参数]]

## 是什么

RSRP、RSSI、RSRQ、SINR 是 UE（手机/模组）测量并上报给基站的四个无线信道质量参数。它们从**信号强度**、**信号总量**、**信号纯度**、**信噪比**四个角度量化"听得见"和"听得清"，构成无线链路质量的完整画像。

## 核心：四个指标的物理定义与公式

### RSRP（Reference Signal Received Power，参考信号接收功率）

- **物理本质**：在参考信号（导频）所在 RE（Resource Element）上测量的平均功率——"选频功率计"，只看有用信号。
- **4G LTE**：测量 CRS（小区参考信号），RSRP = 承载 RS 的所有 RE 上接收功率的线性平均。
  - 取值范围：-44 ~ -140 dBm，规范值 0~97，实际值 = 规范值 - 140
- **5G NR**：测量 SSB（同步信号块）的参考信号。
  - 取值范围：-31 ~ -153 dBm，规范值 0~127，实际值 = 规范值 - 156
- **物理意义**：纯粹的"信号有多强"，排除干扰和噪声。

### RSSI（Received Signal Strength Indicator，接收信号强度指示）

- **物理本质**：整个测量带宽内接收到的总功率——"宽带功率计"，信号 + 干扰 + 噪声全收。
- 包含：服务小区信号 + 邻区干扰 + 热噪声 + 其他无线电辐射。
- **取决于带宽**（带宽越宽 RSSI 越大），因此不能单独判断信号质量。 [待核实]
- 规范值 0~63，实际范围取决于 UE 实现 [待核实]。

### RSRQ（Reference Signal Received Quality，参考信号接收质量）

- **物理本质**：RSRP 与 RSSI 的比值，修正带宽差异——"信号纯度计"。
- **公式**：$\text{RSRQ} = N \times \frac{\text{RSRP}}{\text{RSSI}}$（N 为 RSSI 测量带宽的 RB 数）
- **4G LTE**：-3 ~ -19.5 dB，规范值 0~34
- **5G NR**：-43 ~ 20 dB，规范值 0~127，实际值 = 规范值 / 2 - 43
- **核心洞察**：
  - RSRP 好但 RSRQ 差 → 干扰大（如市中心多基站重叠覆盖）
  - RSRP 差但 RSRQ 尚可 → 覆盖弱但干扰也小（如郊区）

### SINR（Signal to Interference plus Noise Ratio，信干噪比）

- **物理本质**：有用信号功率 /（干扰功率 + 噪声功率）——"净空比"。
- **公式**：$\text{SINR} = \frac{S}{I + N}$
- **4G LTE**：0 ~ 30 dB（实际常用 -5 ~ 25 dB），规范值 0~30 [AI推断]
- **5G NR**：-23 ~ 40 dB，规范值 0~127，实际值 = 规范值 / 2 - 23
- SINR 直接决定最大可用调制编码方式（MCS）和层数（MIMO Rank），进而决定网速。

## 四指标关系

```
RSSI = 想要的信号 + 不想要的信号（干扰 + 噪声）
RSRP = 分离出的想要的信号（只在参考信号 RE 上测）
RSRQ = RSRP / RSSI（信号占比，信号纯净度）
SINR = 想要的信号 / 不想要的信号（直接信噪比）
```

### 教室类比

| 指标 | 类比 |
|------|------|
| RSRP | 教室里老师说话的音量 |
| RSSI | 教室里的总音量（老师 + 同学聊天 + 空调噪声） |
| RSRQ | 老师音量占总音量的比例 |
| SINR | 老师音量 ÷（聊天声 + 噪声） |

## 对比总表

| 指标 | 测量对象 | 类型 | 4G 范围 | 5G 范围 | 决定什么 |
|------|---------|------|--------|--------|---------|
| RSRP | 参考信号子载波 | 功率 | -140~-44 dBm | -153~-31 dBm | 覆盖判断 / 小区选择 |
| RSSI | 全带宽 | 功率 | UE 相关 [待核实] | UE 相关 [待核实] | 总接收功率 |
| RSRQ | RSRP / RSSI 比值 | 质量 | -19.5~-3 dB | -43~20 dB | 干扰水平 |
| SINR | 信号/(干扰+噪声) | 信噪比 | 0~30 dB | -23~40 dB | 速率上限 |

## AI 自查 6 问

> ① **事实可验证吗？** RSRP/RSSI/RSRQ/SINR 的定义和取值范围来自 3GPP TS 36.133（LTE）和 TS 38.133（NR）规范，可在规范文档中交叉验证。RSSI 规范值范围和 UE 实现相关部分标注 [待核实]。
>
> ② **逻辑完整吗？** 四个指标的推导链条完整：从 RE 级功率测量（RSRP）→ 全带宽功率（RSSI）→ 比值修正（RSRQ）→ 直接信噪比（SINR）。教室类比辅助直觉理解。
>
> ③ **我是否越界了？** 未涉及具体芯片寄存器配置或运营商私有参数，保持在 3GPP 物理层测量定义范围内。
>
> ④ **缺少对立观点吗？** RSRQ 在某些场景下（轻载小区）可能无法有效反映干扰水平，因为 RSSI 中干扰分量占比低时 RSRQ 与 RSRP 相关性过高。此限制未在正文展开，读者可进一步参考 3GPP RAN4 讨论。
>
> ⑤ **有隐藏假设吗？** 所有讨论假设下行链路测量（UE 侧接收），未涉及上行 SRS 测量场景；5G 部分默认 FR1（Sub-6 GHz），FR2（毫米波）的波束管理和测量机制不同。
>
> ⑥ **人类能 10 秒定位吗？** 标题直接注明四大指标缩写；概述段给出"四个角度"一句话定位；对比总表提供横向速查入口。

## 相关笔记

- 前置：[[天线与射频基础：dB、dBi、驻波比与天线参数]]
- 深入：[[移动通信信号强度标准与等级划分]]
- 同类：[[嵌入式开发硬件接口工具全景图]]
- 工具：[[ARM Cortex-M 裸机烧录工具链概览]]
- 来源：3GPP TS 36.133 / TS 38.133 [AI推断基于公开规范结构]

---

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*

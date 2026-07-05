---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_719712d0697711f1aa625254006c9bbf
    ReservedCode1: +Y7cyGqYSUpRTym/wrmjELkWSP804uY0/IUn+dWGiIqFnPQw7rBM/kuPDBv1BzoVCnX/YFyhjVNp4CqamSiC7YC3z3QONrdAB+lsKy84iQ7OKHW1dY/stb6pQuDJ0/uDSFtRCAh6UnYh/Iu1+ihyIw9Cg7KYNveA7mYz2J0lnK4dDcQOomiXkPRiefo=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_719712d0697711f1aa625254006c9bbf
    ReservedCode2: +Y7cyGqYSUpRTym/wrmjELkWSP804uY0/IUn+dWGiIqFnPQw7rBM/kuPDBv1BzoVCnX/YFyhjVNp4CqamSiC7YC3z3QONrdAB+lsKy84iQ7OKHW1dY/stb6pQuDJ0/uDSFtRCAh6UnYh/Iu1+ihyIw9Cg7KYNveA7mYz2J0lnK4dDcQOomiXkPRiefo=
---



# 帧率（FPS）

## 定义

**帧率（Frames Per Second, FPS）**指视频每秒显示的静止帧数量。人眼在约 12fps 以上即可感知连续运动，更高帧率使运动更流畅但数据量线性增加。

## 常见帧率标准

| 帧率 | 常见场景 | 特点 |
|:---:|------|------|
| **24 fps** | 电影、影视创作 | 电影感，动态模糊自然，文件最小 |
| **25 fps** | PAL 制广播电视（欧洲/中国） | 与 50Hz 电网同步 |
| **30 fps**（29.97） | NTSC 制广播电视（北美/日本）、通用网络视频 | 最广泛使用的标准帧率 |
| **60 fps** | 游戏录制、体育赛事、高动态内容 | 运动流畅度显著提升 |
| **120/240 fps** | 慢动作摄影、专业高速摄像 | 可减速播放为极致慢动作 |

## 帧率对码率的影响

帧率增加 → 每秒需编码的帧数增加 → 在同等画质下码率线性增长。

近似经验公式：

$$\text{码率}_{60\text{fps}} \approx \text{码率}_{30\text{fps}} \times 1.4 \sim 1.6$$

加倍帧率不需要加倍码率，因为相邻帧之间的时间间隔缩小 → 帧间相似度更高 → 帧间预测更高效。但 60fps 视频在同码率下每帧分配的比特数仍明显少于 30fps。

## 高帧率 vs 高画质的权衡

在固定码率预算下，帧率与单帧画质是一对矛盾：

| 策略 | 优势 | 劣势 |
|------|------|------|
| 高帧率（60fps）+ 适度降画质 | 运动极其流畅 | 静态画面细节可能不足 |
| 标准帧率（30fps）+ 高画质 | 每帧细节更丰富 | 快速运动时可能不够流畅 |

> **核心决策**：内容中有高速运动（体育/游戏/动作片）→ 优先保证帧率；内容以静态/对话为主（访谈/教学）→ 优先保证单帧画质。

## 应用场景推荐

| 场景 | 推荐帧率 | 推荐码率（1080p H.264） | 理由 |
|------|:---:|:---:|------|
| 网络直播 | 30fps | 4-6 Mbps | 平衡流畅度与带宽 |
| 体育/游戏录制 | 60fps | 10-15 Mbps | 捕捉高速运动细节 |
| 影视创作 | 24fps | 8-15 Mbps | 电影质感 |
| 视频会议 | 15-30fps | 1-2 Mbps | 带宽有限，够用即可 |
| 慢动作素材 | 120fps（录制）→ 30fps（回放） | 高码率录制 | 4倍慢放效果 |

## 语义化链接

- 前置：[[输出尺寸（分辨率）]] — 帧率与分辨率共同决定原始数据量
- 深入：[[GOP结构与帧类型]] — 帧类型（I/P/B）的选择依赖于帧间时间相关性
- 同类：[[视频比特率]] — 帧率直接影响码率需求
- 应用：[[编码标准演进]] — 新标准在同等帧率下码率需求递减

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*

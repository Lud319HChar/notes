---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_708ce49d697711f1aa625254006c9bbf
    ReservedCode1: Bu7OaI3nCXoImI2gU/gZMCKh18b1CTTdxudnek/ewO1ZKdyVPVw3j0sq2p7+rkOHKelMuVrHqimjsIb77PW3o1tSgoa5AZ1uKH09IeRXN1PywcRvhWiXlvUCg4CgzuTo+LsN1TfxCZ+mq+1tjohf/aEmGq2MgYN7CTPBJvUuh2EuVoTj2z2153BgdJ8=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_708ce49d697711f1aa625254006c9bbf
    ReservedCode2: Bu7OaI3nCXoImI2gU/gZMCKh18b1CTTdxudnek/ewO1ZKdyVPVw3j0sq2p7+rkOHKelMuVrHqimjsIb77PW3o1tSgoa5AZ1uKH09IeRXN1PywcRvhWiXlvUCg4CgzuTo+LsN1TfxCZ+mq+1tjohf/aEmGq2MgYN7CTPBJvUuh2EuVoTj2z2153BgdJ8=
---



# 编码速度（Preset）

## 定义

**编码速度（Preset）**是编码器在「速度」与「压缩效率」之间的权衡档位。更慢的预设允许编码器执行更充分的率失真优化（RDO），在同等画质下获得更小的文件体积，但编码时间显著增加。

## 速度-质量-体积"不可能三角"

```
              画质 (Quality)
                /\
               /  \
              /    \
             /      \
            /  最优   \
           /   平衡点   \
          /              \
  文件体积 <--------------> 编码速度
(File Size)              (Speed)
```

三者此消彼长，不存在三者同时最优的配置。不同场景需求选择不同的三角偏置。

## x264 / x265 预设对比

| 预设 | 速度 | 压缩效率 | 适用场景 |
|------|:---:|:---:|------|
| **ultrafast** | 极快 | 最低 | 直播流、实时通信 |
| **superfast** | 很快 | 低 | WebRTC 视频通话 |
| **veryfast** | 快 | 较低 | 直播推流常用 |
| **faster** | 较快 | 中低 | — |
| **fast** | 偏快 | 中等 | — |
| **medium** | 中等 | 中高 | **日常转码推荐** |
| **slow** | 较慢 | 高 | 高质量归档 |
| **slower** | 很慢 | 很高 | 专业制作 |
| **veryslow** | 极慢 | 极高 | — |
| **placebo** | 极慢 | 略微提升 | **不推荐**（耗时剧增但收益极小） |

> 预设的主要差异在于：运动估计搜索范围、参考帧数量、分区决策深度、码率控制精度等算法开关。

## 实际影响

- 从 **medium → veryslow**：编码时间可能增加 3-10 倍，码率节省约 10-20%
- 从 **medium → veryfast**：编码时间可缩短 5-10 倍，但同等画质下码率增加约 20-40%
- **placebo** 相比 veryslow 码率节省通常不到 1%，但耗时再增 30%+，不具有实用价值

## 硬件编码器的速度-质量特性

硬件编码器（[[软件与硬件编码器|NVENC / QSV / AMF]]）通常比软件编码器快得多，但同等码率下画质略低。其"速度"由硬件固定流水线决定，通常没有多档预设。

典型场景选型：
- **离线转码/存档**：CRF 模式 + slow/veryslow 预设
- **直播推流**：veryfast/faster + CBR 模式
- **实时通话**：ultrafast + 固定低码率

## 语义化链接

- 前置：[[视频比特率]] — 慢预设可在同等画质下降低所需码率
- 深入：[[软件与硬件编码器]] — 硬件编码器以速度换画质
- 同类：[[图片品质（画质评价）]] — 编码预设直接影响最终画质
- 工具：FFmpeg 参数 `-preset medium`（x264/x265）

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*

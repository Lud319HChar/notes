---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_6f2fdb2d697711f18805525400d9a7a1
    ReservedCode1: druMvRhht1iwP9XM/L8m0LaJfNVWeMdrSqIkV3MNWZwqeP8a7mdRRboHsonnHdaJy5MIfXiGHldHe1PR1GJC7SEjWbnS0uXJUw6sN+BWV9INplwVpAP8AMJ87g1nMU9kJsrkIS+AX/B8zJHuzqVjNeXcgwrdEzSdCnfuqV3+yHiXV/IDcrB6db0HVLo=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_6f2fdb2d697711f18805525400d9a7a1
    ReservedCode2: druMvRhht1iwP9XM/L8m0LaJfNVWeMdrSqIkV3MNWZwqeP8a7mdRRboHsonnHdaJy5MIfXiGHldHe1PR1GJC7SEjWbnS0uXJUw6sN+BWV9INplwVpAP8AMJ87g1nMU9kJsrkIS+AX/B8zJHuzqVjNeXcgwrdEzSdCnfuqV3+yHiXV/IDcrB6db0HVLo=
---



# 视频编码 MOC

> 视频编码（Video Encoding）是将原始视频数据压缩为更小体积的过程，核心是在画质、文件大小、编码速度三者之间权衡。

---

## 一、核心编码参数（5 个基础概念）

- [[输出尺寸（分辨率）]] — 每帧像素数，决定画面细节上限
- [[编码速度（Preset）]] — 编码器速度与压缩效率的权衡档位
- [[视频比特率]] — 每秒视频数据量（Mbps），质量的直接决定因素
- [[帧率（FPS）]] — 每秒显示帧数，影响运动流畅度
- [[图片品质（画质评价）]] — 主观/客观画质评价体系

## 二、码率控制（待补充）

- [[码率控制模式]] — CBR / VBR / ABR / CRF / CQP 五种模式对比

## 三、帧结构与 GOP（待补充）

- [[GOP结构与帧类型]] — I帧 / P帧 / B帧 定义与 GOP 压缩原理

## 四、颜色与采样（待补充）

- [[颜色空间与色度采样]] — YUV 4:4:4 / 4:2:2 / 4:2:0

## 五、编码标准演进（待补充）

- [[编码标准演进]] — H.261 → MPEG-2 → H.264/AVC → HEVC → VVC → AV1

## 六、编码器实现（待补充）

- [[软件与硬件编码器]] — x264 / x265 / NVENC / QSV / AMF

## 七、奠基论文索引（待补充）

- [[视频编码奠基论文索引]] — Shannon 1948 率失真理论、DCT 1974、H.264 2003、HEVC 2012、VVC 2021、SSIM 2004、VMAF 2016

---

## 核心关系

- 码率（比特率）对画质的影响程度 **远大于** 其他所有参数
- 分辨率 × 帧率 × 位深 = 原始数据量，编码器在此基础上压缩
- 编码速度越慢 → 压缩效率越高 → 同等画质下文件更小
- CRF 模式是现代离线编码的最佳实践，兼顾画质与体积

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*

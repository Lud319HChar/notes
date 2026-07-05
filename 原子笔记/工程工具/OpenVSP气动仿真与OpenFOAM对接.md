---
tags: [OpenVSP, 气动仿真, VSPAERO, OpenFOAM, 参数化建模]
category: 工程工具
created: 2026-06-01
related: [[地效飞行器设计]], [[水下飞翼设计]], [[涡格法]], [[面元法]]
---

# OpenVSP 气动仿真与 OpenFOAM 对接

**英文**: OpenVSP Aerodynamic Simulation & OpenFOAM Integration

**缩写**: VSP

## 定义

OpenVSP 是 NASA 开源的飞行器参数化几何建模工具，内置 VSPAERO 求解器（[[涡格法|VLM]] + [[面元法|Panel Method]]），支持 Python API 脚本控制，可导出 STL 几何供 OpenFOAM 进行高精度 CFD 仿真。

本地安装路径：`H:\OpenVSP-3.42.1-win64-Python3.11`

## VSPAERO 内置求解器

### 涡格法 (VLM)

- **原理**: 基于 Prandtl 升力线/面理论，将翼面离散为马蹄形涡格
- **假设**: 无粘、不可压（可选 Prandtl-Glauert 可压缩修正）
- **输出**: $C_L$、$C_{D,i}$（诱导阻力）、$C_M$、下洗流场
- **适用**: 小迎角巡航状态，快速参数扫描

### 面元法 (Panel Method)

- **原理**: 在模型表面分布源/偶极子，可结合边界层修正
- **输出**: $C_p$ 分布、力/力矩系数、零升阻力（型阻）估算
- **优势**: 可处理机身干扰

### 关键边界条件与设置

| 设置项 | 说明 | 建议值 |
|--------|------|--------|
| Symmetry | 对称面设置（X/Y/Z=0） | 半模需开启 |
| Sref / Cref / Bref | 参考面积、参考长度 | 务必在 Geom 中定义 |
| Wake Model | Fixed（快速）/ Free（高精度） | 大迎角用 Free |
| Mach | 马赫数 | >0.3 需开启压缩性修正 |
| Alpha sweep | 迎角扫描范围 | 概念阶段 -5° ~ 15° |
| Num. Elements | 面元数量 | 渐增至 $C_L$ 变化<1% |
| Tail length | 尾流长度 | > 20 倍弦长 |

## OpenVSP → OpenFOAM 工作流程

### Step 1: 几何导出

```
File → Export → STL (.stl)
精度选择 "High" 或 "Very High"
确认导出单位与 OpenFOAM convertToMeters 一致
```

### Step 2: 几何清洗

```bash
surfaceCheck geometry.stl
surfaceClean geometry.stl cleaned.stl 1e-6
```

### Step 3: snappyHexMesh 网格生成

关键参数：
- `nCellsBetweenLevels`: 2~4（加密过渡）
- `nSmoothPatch`: > 3（贴合 VSP 曲面）
- `addLayersControls`: 实体几何启用边界层；中面几何设 `nLayers=0`

### Step 4: 地效仿真边界条件

- 地面设为**对称面**，施加 **Moving Wall Velocity** 边界条件
- 来流速度与壁面速度一致，模拟相对运动
- 湍流模型推荐 $k-\omega$ SST

## Python API 脚本控制

### 环境配置

```python
import sys
sys.path.append(r"H:\OpenVSP-3.42.1-win64-Python3.11\python")
import vsp as vsp
```

### 参数化建模核心 API

| API | 功能 |
|-----|------|
| `vsp.ClearVSPModel()` | 清空模型 |
| `vsp.AddGeom("WING")` | 添加组件 |
| `vsp.FindGeomsWithName(name)` | 查找组件 ID |
| `vsp.GetParm(geom_id, parm_name, group)` | 获取参数句柄 |
| `vsp.SetParmVal(parm_id, value)` | 修改参数值 |
| `vsp.Update()` | 更新几何 |
| `vsp.ExportFile(path, set, fmt)` | 导出文件 |
| `vsp.WriteVSPFile(path)` | 保存 .vsp3 文件 |

### 自动化仿真流程

```
Python脚本修改参数 → vsp.Update() → 导出STL
→ surfaceClean → blockMesh → snappyHexMesh
→ simpleFoam / pimpleFoam → postProcess
→ Python读取结果 → 循环下一组参数
```

## VSPAERO 精度限制

| 场景 | 适用性 | 备注 |
|------|--------|------|
| 小迎角巡航 ($\alpha < 10°$) | ✅ 良好 | VLM 首选 |
| 大迎角 / 失速后 ($\alpha > 15°$) | ❌ 失效 | 流动分离破坏附着涡假设 |
| 地效 | ⚠️ 有限 | 仅捕捉压缩性地效，无法模拟粘性地效 |
| 跨音速 | ⚠️ 需修正 | 必须开启压缩性修正 |
| 全机阻力 | ⚠️ 不完整 | 无法计算摩擦阻力，需经验公式补充 |

## 获取可信结果的最佳实践

1. **网格收敛性**：增加面元数至 $C_L$ 和 $C_M$ 变化 < 1%
2. **尾流长度**：延伸 > 20 倍弦长
3. **参照系验证**：与风洞数据或 RANS CFD 对比标定
4. **几何修剪**：使用 `Intersect` 功能消除部件穿透，生成水密面网格

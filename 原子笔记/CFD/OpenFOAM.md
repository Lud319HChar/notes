---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_5ae4494368b911f18805525400d9a7a1
    ReservedCode1: 1s7Sb4gf6J3nHQPsuV5ytGqev8lmF9EUZK+lmFifFA52mlKnBVNYeZ9mGR/JZPe276lRoIQuLTxm5tbWtj7HhLDL/0AUnzaedc5xJ/7vAHCjv2msNK5CI37iOHnc0vi+ss7c7hbwymdzIJ7jR+eG2Xr5hU8gdSYBVHdyzs4+YqWhDxSrJgOSVkfzEos=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_5ae4494368b911f18805525400d9a7a1
    ReservedCode2: 1s7Sb4gf6J3nHQPsuV5ytGqev8lmF9EUZK+lmFifFA52mlKnBVNYeZ9mGR/JZPe276lRoIQuLTxm5tbWtj7HhLDL/0AUnzaedc5xJ/7vAHCjv2msNK5CI37iOHnc0vi+ss7c7hbwymdzIJ7jR+eG2Xr5hU8gdSYBVHdyzs4+YqWhDxSrJgOSVkfzEos=
---



# OpenFOAM

**英文**: Open Field Operation and Manipulation

**缩写**: OpenFOAM

## 定义

OpenFOAM 是基于 C++ 的开源计算流体力学（CFD）工具箱，采用[[有限体积法]]离散求解偏微分控制方程。由 OpenCFD Ltd 自 2004 年起维护，以 GNU GPL 许可发布。其架构以一系列协同工作的 C++ 库组成，用于构建两大类可执行程序：**Solvers**（求解器）和 **Utilities**（前后处理工具）。

**本地环境**：通过 Conda 安装 v2412，运行于 WSL2 Ubuntu，工作目录 `H:\OpenFoam\`（映射 `/mnt/h/OpenFoam`）。

## 核心架构

OpenFOAM 由四个关键系统构成：

| 系统 | 组件 | 功能 |
|------|------|------|
| **时间管理** | `foam::Time` | 控制时间步进、数据输出间隔、模拟起止时间，作为顶级对象注册表 |
| **有限体积网格** | `fvMesh` | 离散化计算域为单元-面-点集合，处理网格拓扑与连接性 |
| **字典系统** | `dictionary` | 分层配置机制，贯穿整个 OpenFOAM；工具 `foamDictionary` 可命令行操作字典 |
| **物理场** | `GeometricField` | 存储与管理网格关联的物理变量（速度 U、压力 p、温度 T 等） |

### 求解器分类

OpenFOAM v12 起引入**求解器模块**架构，`foamRun` 替代传统独立求解器。按物理类型划分：

| 类别 | 典型求解器/模块 | 应用 |
|------|----------------|------|
| **不可压缩流** | `simpleFoam`（稳态）、`pimpleFoam`（瞬态）、`incompressibleFluid` 模块 | 低速空气动力学、翼型绕流、方腔流 |
| **可压缩流** | `rhoSimpleFoam`、`rhoPimpleFoam`、`shockFluid` 模块 | 高速气动、激波捕获、跨音速/超音速 |
| **多相流（VOF）** | `interFoam`、`compressibleVoF` 模块 | 自由表面流、出入水仿真、液舱晃荡 |
| **多相流（Euler）** | `multiphaseEulerFoam` | 分散相、颗粒流、气泡柱 |
| **传热与燃烧** | `buoyantBoussinesqPimpleFoam`、`fireFoam`、`XiFluid` 模块 | 自然对流、火焰传播 |
| **化学反应** | `reactingFoam`、`chemFoam` | 多组分输运、反应流 |
| **声学** | `sonicFoam`、`rhoCentralFoam` | 气动噪声 |
| **固体力学** | `solidDisplacementFoam` | 线弹性变形、热应力 |
| **电磁学** | `mhdFoam` | 磁流体动力学 |

### 网格工具

| 工具 | 功能 |
|------|------|
| `blockMesh` | 结构化六面体网格生成，适合规则几何快速建模 |
| `snappyHexMesh` | 基于 STL 表面网格的六面体占优网格，自动贴合复杂 CAD 几何，支持局部加密与边界层 |
| `surfaceCheck` / `surfaceClean` | STL 几何检查与修复 |
| `mesh转换工具` | 支持 ANSYS / STAR-CD / CFX 网格导入 |

### Case 目录结构

每个 OpenFOAM 算例包含三个核心目录：

```
case/
├── system/
│   ├── controlDict      # 时间控制（startTime/endTime/deltaT）
│   ├── fvSchemes        # 离散格式（ddtSchemes/gradSchemes/divSchemes）
│   └── fvSolution       # 求解器设置（SIMPLE/PIMPLE 参数、残差控制）
├── constant/
│   ├── polyMesh/        # blockMesh 生成的网格
│   ├── transportProperties  # 物性参数（ν 等）
│   └── turbulenceProperties # 湍流模型选择
└── 0/                   # 初始/边界条件
    ├── U                 # 速度场
    ├── p                 # 压力场
    └── k / omega / nut  # 湍流变量
```

## 气动仿真典型工作流

```
1. 几何建模 (OpenVSP/CATIA) → 导出 STL
       ↓
2. 网格生成
   ├── blockMesh: 背景网格
   └── snappyHexMesh: 贴合几何 + 边界层
       ↓
3. 边界条件设置 (0/ 目录)
   ├── 速度入口 (patch/inlet, fixedValue)
   ├── 压力出口 (patch/outlet, zeroGradient)
   ├── 翼型壁面 (wall, noSlip)
   └── 远场 (symmetryPlane / freestream)
       ↓
4. 物理模型选择 (constant/)
   ├── 湍流模型: kOmegaSST（推荐气动仿真）
   ├── 物性: 空气 ν = 1.5e-5 m²/s
   └── 参考量: Aref / lRef / Uref
       ↓
5. 求解
   ├── simpleFoam: 稳态 RANS（定迎角巡航）
   └── pimpleFoam: 瞬态 URANS/DES（大迎角分离流）
       ↓
6. 后处理
   ├── forceCoeffs: 升力/阻力/力矩系数
   ├── paraFoam / ParaView: 流场可视化
   └── sample: 提取特定位置数据（Cp 分布、边界层剖面）
```

## 翼型气动仿真关键设置

### `system/controlDict` — 力系数输出

```
functions
{
    forceCoeffs1
    {
        type            forceCoeffs;
        libs            ("libforces.so");
        patches         (wing);
        rho             rhoInf;  rhoInf 1.225;
        liftDir         (0 1 0);
        dragDir         (1 0 0);
        CofR            (0.25 0 0);  // 1/4 弦长处
        pitchAxis       (0 0 1);
        magUInf         10;
        lRef            1;           // 弦长
        Aref            1;           // 参考面积
    }
}
```

### `system/fvSolution` — 残差控制

```
SIMPLE
{
    residualControl
    {
        p       1e-5;
        U       1e-5;
        "(k|omega)" 1e-5;
    }
}
```

## 并行计算

OpenFOAM 通过 MPI 实现并行，支持 HPC 集群和单机多核。核心步骤：

```bash
decomposePar              # 划分计算域
mpirun -np 8 solver -parallel  # 8 核并行求解
reconstructPar            # 合并结果
```

## 优势与局限

| 维度 | 评价 |
|------|------|
| **可定制性** | 极高——源码开放，C++ 架构允许修改方程项和物理模型 |
| **成本** | 零许可费，对学术界友好 |
| **学习曲线** | 极陡——需手写 10+ 个字典文件，任一格式错误导致求解崩溃 |
| **前后处理** | 依赖 ParaView、Gmsh 等第三方工具；正在改善 |
| **社区生态** | 庞大活跃——CFD-Online、TopCFD.cn、r/CFD、ChatCFD 论文等 |

## 相关概念

- 前置：[[计算流体力学]]、[[有限体积法]]
- 同类：[[ANSYS Fluent]]、[[STAR-CCM+]]、[[SU2]]
- 工具链：[[OpenVSP气动仿真与OpenFOAM对接]]
- 底层方法：[[雷诺平均Navier-Stokes]]、[[大涡模拟]]、[[流体体积法]]
- 网格：[[结构化网格]]、[[非结构化网格]]、[[边界层网格]]
- 无量纲数：[[雷诺数]]、[[弗劳德数]]、[[韦伯数]]
- 跨介质应用：[[多相流]]、[[流固耦合]]、[[入水冲击载荷]]
- 安装：[[OpenFOAM安装记录]]

## 参考资料

- OpenFOAM 12 User Guide: openfoam.com/documentation
- TopCFD.cn 中文教程：https://www.topcfd.cn
- CFD-Online 论坛：https://www.cfd-online.com
- ChatCFD：DeepSeek + OpenFOAM AI 辅助框架（CSDN 论文）

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*

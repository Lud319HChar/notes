# NX Open 对象模型

> **概念笔记** | Session → Part → Feature → Body → Face 完整层级树

---

## 一、为什么需要理解对象模型

NX 中的每一个几何元素（一个面、一条边、一个特征、一个实体）在 API 中都是对象。你要操作它们，必须先知道：

> **它在哪一层？通过哪条路径访问它？**

对象模型就是这张"地图"。

---

## 二、完整层级图

```
NXOpen.Session                           ← 整个 NX 进程（全局唯一）
├── .Parts                                ← 所有打开的 .prt 文件集合
│   ├── .Work                             ← 当前工作部件（最常用）
│   │   ├── .Features                     ← 特征集合（块、孔、拉伸...）
│   │   │   ├── BlockFeature
│   │   │   ├── CylinderFeature
│   │   │   ├── ExtrudeFeature
│   │   │   └── ...
│   │   ├── .Bodies                       ← 实体/片体集合
│   │   │   ├── Body (Solid)
│   │   │   │   ├── .Faces                ← 面集合
│   │   │   │   │   ├── Face (Planar)
│   │   │   │   │   ├── Face (Cylindrical)
│   │   │   │   │   └── ...
│   │   │   │   ├── .Edges                ← 边集合
│   │   │   │   │   ├── Edge (Linear)
│   │   │   │   │   ├── Edge (Circular)
│   │   │   │   │   └── ...
│   │   │   │   └── .Vertices             ← 顶点集合
│   │   │   └── Body (Sheet)
│   │   ├── .Expressions                  ← 表达式集合（参数化核心）
│   │   ├── .Layers                       ← 图层
│   │   ├── .Views                        ← 建模视图
│   │   ├── .CAMSetup                     ← CAM 设置（如果进入过 Manufacturing）
│   │   └── .Annotations                  ← 注释/PMI
│   ├── .Display                          ← 当前显示部件
│   └── [其他打开的部件]
├── .ListingWindow                        ← 信息输出窗口
├── .UpdateManager                        ← 更新管理器
├── .CAMSession                           ← CAM 会话（全局）
│   ├── .CAMSetups                        ← CAM 设置集合
│   │   └── CAMSetup
│   │       ├── .Operations               ← 操作集合
│   │       ├── .ToolCarriers             ← 刀具集合
│   │       └── .Programs                 ← 程序组
└── .Information                          ← 信息查询
```

---

## 三、核心访问路径速查

| 你想获取       | 代码路径                                          |
| :--------- | :-------------------------------------------- |
| 所有特征       | `workPart.Features`                           |
| 所有实体       | `workPart.Bodies`                             |
| 实体的体积      | `body.GetMassProperties().Volume`             |
| 实体的所有面     | `body.Faces`                                  |
| 表达式"p0"的值  | `workPart.Expressions.FindObject("p0").Value` |
| 当前 MCS     | `camSetup.MachineCoordinateSystem`            |
| 所有 CAM 操作  | `camSetup.Operations`                         |
| 信息窗口       | `theSession.ListingWindow`                    |
| 新建 .prt 文件 | `theSession.Parts.NewFile(templatePath)`      |

---

## 四、Part 模型：Work vs Display

| 属性 | `Parts.Work` | `Parts.Display` |
|:--|:--|:--|
| 含义 | 当前工作部件（可编辑） | 当前显示部件（正在看的） |
| 什么时候一样 | 单零件模式 | 单零件模式 |
| 什么时候不一样 | 装配体 Context Edit 时 | 装配体中双击子零件进入编辑时 |
| 默认该用哪个 | **绝大多数情况用 Work** | 只在明确需要 Display 时用 |

---

## 五、Body 模型的子类型

| 类型 | API 类 | 判定方式 | 典型来源 |
|:--|:--|:--|:--|
| 实体 | `Body.IsSolidBody == True` | 闭合体积 | 块、拉伸（实体）、旋转（实体） |
| 片体 | `Body.IsSheetBody == True` | 开放曲面 | 缝合不闭合的曲面、IGES 导入 |
| 小面体 | `Body.IsFacetedBody == True` | 三角面片 | STL 导入、扫描数据 |
| Convergent | `Body.IsConvergentBody == True` | 混合精确+小面 | 拓扑优化结果、3D 打印模型 |

---

## 六、Feature 模型的 Builder 生命周期

每个 Feature 创建都走同样的 Builder 四步生命周期：

```python
# 1. CREATE：创建 Builder（进入"草稿"状态）
builder = workPart.Features.CreateBlockFeatureBuilder(None)

# 2. SET：设置所有属性
builder.Dimensions.X.Value = 100.0
builder.Dimensions.Y.Value = 50.0
builder.Dimensions.Z.Value = 30.0

# 3. COMMIT：提交特征（写入模型树，不可逆）
feature = builder.CommitFeature()

# 4. DESTROY：销毁 Builder（释放内存，必须执行）
builder.Destroy()
```

> ⚠️ **Destroy 绝对不能漏**，否则会造成内存泄漏，多次运行脚本后 NX 可能崩溃。

---

## 七、常见遍历模式

```python
# 遍历所有特征
for feat in workPart.Features:
    print(feat.GetFeatureName(), feat.FeatureType)

# 遍历所有实体
for body in workPart.Bodies:
    if body.IsSolidBody:
        print(body.JournalIdentifier)

# 遍历实体所有面
for face in body.Faces:
    print(face.FaceType)  # Planar / Cylindrical / Conical / ...
```

---

## 八、相关笔记

- [[UG二次开发 MOC]]
- [[NX Open API 总览]]
- [[特征创建 API]]
- [[Python NX Open 基础模板]]

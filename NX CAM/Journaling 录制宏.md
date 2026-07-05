# Journaling 录制宏

> **流程笔记** | 录制 → 清洗 → 改造 三步法（学校教学内容核心）

---

## 一、什么是 Journaling

Journaling（录制宏/日志脚本）是 NX 内置的操作录制功能。在 NX 中手动执行建模/装配/CAM 等操作时，系统在后台自动记录每一步对应的 NX Open API 调用，停止录制后自动生成可运行的 Python（或 VB.NET）脚本。

**核心价值**：不需要从零查 API 文档，直接"操作一遍 → 得到代码"。

---

## 二、完整操作流程

### Step 1：切换录制语言为 Python

> NX 默认录制语言是 VB.NET，**必须先改**，否则生成的是 VB 代码。

```
File → Preferences → User Interface（或 Ctrl + 2）
→ Journal 区域
→ Journal Language → 选 Python
→ OK
```

![设置](设置路径示意：File-Preferences-User Interface-Journal-Python)

### Step 2：打开 Developer 选项卡

```
右键 Ribbon 栏空白处 → 勾选 Developer
```

### Step 3：开始录制

```
Developer 选项卡 → Journal → Record
→ 指定文件名（.py）和保存路径
→ 点击 OK → 状态栏出现红色录制提示
```

### Step 4：执行目标操作

**录制铁律**：
- ❌ 不要晃动鼠标
- ❌ 不要旋转/缩放视图
- ❌ 不要中途切其他命令
- ✅ 只点击命令按钮 + 精确选择几何体
- ✅ 直奔目的，一气呵成

> **只有带绿色方块标记的命令才能被录制**，不带标记的操作不会生成任何代码。

### Step 5：停止录制

```
Developer → Journal → Stop Recording
→ 自动弹出 Journal Editor，显示生成的代码
```

---

## 三、代码清洗（最关键步骤）

录制生成的代码**100% 需要清洗**后才能运行，以下是清洗清单：

### 必删 3 类

| 删除 | 关键特征 | 原因 |
|:--|:--|:--|
| 视图标记 | `Mark` 字样 | 录制操作标记 |
| 缩放记录 | `scaleABOUT` | 滚轮缩放 |
| 旋转记录 | `rotmatrix` | 视图旋转 |

### 建议删除

| 删除 | 原因 |
|:--|:--|
| 未操作的默认值 | 对话框参数你没动，但默认值全记录了 |
| 多余的表达式定义 | 自动生成的中间变量 |
| 重复的 `GetSession()` / `Parts.Work` | 只保留一份即可 |

### 清洗前后对比

**清洗前（录制原始）**：
```python
markId1 = session.SetUndoMark(...)
workPart.ModelingViews.WorkView.Rotate(0.0, 0.0)
workPart.ModelingViews.WorkView.ZoomAboutPoint(1.0, ...)
blockBuilder = workPart.Features.CreateBlockFeatureBuilder(None)
blockBuilder.Type = ...  # 默认值
blockBuilder.BooleanOption.Type = ...  # 默认值
blockBuilder.Dimensions.X.Value = 100.0
blockBuilder.Dimensions.Y.Value = 50.0
blockBuilder.Dimensions.Z.Value = 30.0
blockBuilder.Dimensions.X.RightHandSide = "100"  # 冗余
blockBuilder.Dimensions.Y.RightHandSide = "50"   # 冗余
# 50 行冗余……
block = blockBuilder.CommitFeature()
blockBuilder.Destroy()
nErrs1 = session.UpdateManager.DoUpdate(markId1)
```

**清洗后**：
```python
import NXOpen

def main():
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    blockBuilder = workPart.Features.CreateBlockFeatureBuilder(None)
    blockBuilder.Dimensions.X.Value = 100.0
    blockBuilder.Dimensions.Y.Value = 50.0
    blockBuilder.Dimensions.Z.Value = 30.0
    block = blockBuilder.CommitFeature()
    blockBuilder.Destroy()

if __name__ == '__main__':
    main()
```

---

## 四、参数化改造

录制得到的代码是"写死的单次操作"，要变成真正的自动化工具：

### 硬编码 → 变量

```python
# 录制出的：写死的值
blockBuilder.Dimensions.X.Value = 100.0

# 改造后：参数化
length = 100.0
width = 50.0
height = 30.0
blockBuilder.Dimensions.X.Value = length
blockBuilder.Dimensions.Y.Value = width
blockBuilder.Dimensions.Z.Value = height
```

### 单次 → 批量循环

```python
sizes = [(100, 50, 30), (80, 40, 20), (60, 30, 15)]
for i, (l, w, h) in enumerate(sizes):
    blockBuilder = workPart.Features.CreateBlockFeatureBuilder(None)
    blockBuilder.Dimensions.X.Value = l
    blockBuilder.Dimensions.Y.Value = w
    blockBuilder.Dimensions.Z.Value = h
    blockBuilder.SetOriginAndLengths(
        NXOpen.Point3d(i * 150.0, 0.0, 0.0),
        NXOpen.Point3d(i * 150.0 + l, w, h)
    )
    blockBuilder.CommitFeature()
    blockBuilder.Destroy()
```

### 写死的面选择 → 从 UI 控件获取

```python
# 录制出的：写死对象引用
face1 = workPart.Faces.FindObject("HANDLE R-12345")

# 改造后：从 Block UI SelectObject 控件获取
scCollector = self.selection_block.GetSelectedObjects()
selected_faces = [obj for obj in scCollector 
                  if isinstance(obj, NXOpen.Face)]
```

---

## 五、录制能录什么 / 不能录什么

| 可录制 | 不可录制 |
|:--|:--|
| 创建实体特征（块、圆柱、拉伸……） | 自定义对话框逻辑 |
| 草图绘制 | 条件判断 / 循环 |
| 布尔运算 | 外部文件读写 |
| 特征操作（孔、倒角、拔模……） | 与 Teamcenter 交互 |
| 表达式创建与修改 | 自定义算法计算 |
| 导出操作（STEP、JT、PDF） | Block UI 回调函数 |
| 装配约束 | 错误处理 try/except |

> **核心认知**：录制是"拐棍"，不是"轮椅"。它帮你快速定位 API 调用，但最终脚本必须手动改造。

---

## 六、相关笔记

- [[UG二次开发 MOC]]
- [[NX Open API 总览]]
- [[Python NX Open 基础模板]]
- [[UG二次开发常见错误清单]]
- [[NX Open CAM API]]

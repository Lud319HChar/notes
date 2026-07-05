# Block UI Styler

> **工具笔记** | 自定义 NX 对话框设计：.dlx + .py 文件对

---

## 一、什么是 Block UI Styler

Block UI Styler 是 NX 内置的对话框可视化设计工具。通过拖拽控件（文本框、按钮、下拉列表、选择面/体等）即可生成对话框布局，系统自动生成对应的 `.dlx`（布局 XML）和 `.py`（代码骨架）文件对。

> **类比**：Block UI Styler 之于 NX，如同 Visual Studio 窗体设计器之于 Windows 桌面程序。

---

## 二、打开方式

```
菜单栏 → Developer（需先激活该选项卡）
→ Block UI Styler
或
Resource Bar（左侧资源栏）→ Block UI Styler 图标
```

---

## 三、核心控件速查表

| 控件类型 | NX 内名称 | 典型用途 | 代码中获取数据的方式 |
|:--|:--|:--|:--|
| 字符串输入 | `String` | 输入零件名、路径、备注 | `self.string_block.GetValue()` |
| 数值输入 | `Double` / `Integer` | 参数输入（长宽高、角度） | `self.double_block.GetValue()` |
| 面选择 | `Select Object` | 选择加工面、参考面 | `self.selection_block.GetSelectedObjects()` |
| 体选择 | `Body Collector` | 选择目标实体 | 同 Select Object |
| 下拉列表 | `Enumeration` | 加工策略、材料类型 | `self.enum_block.GetSelectedItem()` |
| 切换开关 | `Toggle` | 开/关选项 | `self.toggle_block.GetValue()` |
| 按钮 | `Button` | 执行操作 | 回调函数 |
| 列表 | `List Box` | 显示多个选项或结果 | `self.list_block.InsertItem()` |
| 分组框 | `Group` | 逻辑分组、UI 组织 | 仅布局，无代码接口 |
| 标签 | `Label` | 文字说明 | 仅布局 |

---

## 四、.dlx + .py 文件对结构

以"参数化块生成器"为例，设计一个对话框输入长、宽、高：

### .dlx（由 Block UI Styler 自动生成，不可手写）

```xml
<!-- 自动生成，包含控件布局和属性定义 -->
<!-- 只读，不要去手动编辑 -->
```

### .py（包含自动生成骨架 + 手动填充业务逻辑）

```python
import NXOpen
import NXOpen.BlockStyler

class ParametricBlockDialog:
    def __init__(self):
        self.theSession = NXOpen.Session.GetSession()
        self.theUI = NXOpen.UI.GetUI()
        self.theDlxFileName = "parametric_block.dlx"
        self.theDialog = self.theUI.CreateDialog(self.theDlxFileName)
        
        # 注册控件（名称与 .dlx 中的 Block ID 对应）
        self.length_block = self.theDialog.TopBlock.FindBlock("length_double")
        self.width_block = self.theDialog.TopBlock.FindBlock("width_double")
        self.height_block = self.theDialog.TopBlock.FindBlock("height_double")
        self.create_button = self.theDialog.TopBlock.FindBlock("create_button")
    
    def Show(self):
        """启动对话框"""
        self.theDialog.AddApplyHandler(self.ApplyCallback)
        self.theDialog.AddOkHandler(self.OkCallback)
        self.theDialog.AddCancelHandler(self.CancelCallback)
        self.theDialog.Show()
    
    def ApplyCallback(self):
        """点击 Apply 时的逻辑"""
        length = self.length_block.GetValue()
        width = self.width_block.GetValue()
        height = self.height_block.GetValue()
        self._create_block(length, width, height)
    
    def OkCallback(self):
        """点击 OK 时执行 Apply 然后关闭"""
        self.ApplyCallback()
        self.theDialog.PerformApply()
        return 0
    
    def CancelCallback(self):
        """点击 Cancel"""
        return 0
    
    def _create_block(self, l, w, h):
        """核心业务逻辑：创建长方体"""
        workPart = self.theSession.Parts.Work
        blockBuilder = workPart.Features.CreateBlockFeatureBuilder(None)
        blockBuilder.Dimensions.X.Value = l
        blockBuilder.Dimensions.Y.Value = w
        blockBuilder.Dimensions.Z.Value = h
        blockBuilder.CommitFeature()
        blockBuilder.Destroy()
        self.theSession.UpdateManager.DoUpdate()

# 入口
if __name__ == '__main__':
    dialog = ParametricBlockDialog()
    dialog.Show()
```

---

## 五、关键回调函数

| 回调 | 触发时机 | 返回值含义 |
|:--|:--|:--|
| `ApplyCallback` | 点击 Apply 按钮 | 无返回值 |
| `OkCallback` | 点击 OK 按钮 | 返回 0 继续关闭，非 0 拒绝关闭 |
| `CancelCallback` | 点击 Cancel 按钮 | 返回 0 确认关闭 |
| `UpdateCallback` | 控件值变化时刷新其他控件 | 无返回值 |
| `FilterCallback` | 选择对象时过滤可选类型 | 返回 0 允许选择，非 0 拒绝 |

---

## 六、部署到 NX 菜单

添加自定义菜单/工具栏按钮：

```
1. 创建 .men 文件（菜单定义）
2. 创建 .btn 文件（按钮图标与动作）
3. 放置到 %UGII_USER_DIR%\startup\ 或 %UGII_SITE_DIR%\startup\
```

示例 `.btn` 文件内容：
```
TITLE 参数化块生成器
VERSION 1.0
BITMAP block.bmp
ACTION parametric_block.py
```

---

## 七、常见坑

| 坑 | 应对 |
|:--|:--|
| 中文路径导致 .dlx 加载失败 | .dlx 和 .py 路径中避免中文和空格 |
| Block ID 改名后代码找不到控件 | 改了 .dlx 后必须同步更新 .py 中的 `FindBlock()` 参数 |
| Apply 后模型不刷新 | 在 `_create_block` 末尾加 `DoUpdate()` |
| 对话框大小不合适 | 在 Block UI Styler 中设置 `Dialog → Resize → Allow Resize = True` |

---

## 八、相关笔记

- [[UG二次开发 MOC]]
- [[Python NX Open 基础模板]]
- [[特征创建 API]]
- [[表达式与参数化]]

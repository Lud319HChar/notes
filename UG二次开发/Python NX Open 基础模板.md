# Python NX Open 基础模板

> **模板笔记** | 可复用的代码骨架，所有 NX Python 脚本的起点

---

## 一、最小可运行模板

```python
import NXOpen
import NXOpen.UF

def main():
    """NX Open Python 脚本入口"""
    # 1. 全局会话对象
    theSession = NXOpen.Session.GetSession()
    
    # 2. 当前工作部件
    workPart = theSession.Parts.Work
    if workPart is None:
        NXOpen.UF.UFSession.GetUFSession().Ui.DisplayMessage(
            "请先打开或新建一个部件", 1)
        return
    
    # === 在此填充业务逻辑 ===
    # ...
    
    # 3. 提交更新
    theSession.UpdateManager.DoUpdate()

if __name__ == '__main__':
    main()
```

---

## 二、信息输出模板（替代 print）

NX 中 `print()` 不会在界面显示，必须用以下三种方式：

| 方式 | 场景 | 代码 |
|:--|:--|:--|
| **Listing Window** | 大量文本输出、可复制 | `theSession.ListingWindow.Open()` + `WriteFullline()` |
| **Message Box** | 简单提示、提醒 | `UFUi.DisplayMessage("消息", 1)` |
| **NX 状态栏** | 进度提示 | `theSession.SetUndoMark(...)` 不推荐 |

```python
# Listing Window 输出模板
listingWindow = theSession.ListingWindow
listingWindow.Open()
listingWindow.WriteFullline("=== 批量创建结果 ===")
for i in range(5):
    listingWindow.WriteFullline(f"零件 {i}: 创建成功")
listingWindow.Close()
```

---

## 三、批量文件处理模板

```python
import NXOpen
import os

def main():
    theSession = NXOpen.Session.GetSession()
    
    # 待处理的文件目录
    source_dir = r"D:\Parts"
    output_dir = r"D:\STP_Output"
    os.makedirs(output_dir, exist_ok=True)
    
    prt_files = [f for f in os.listdir(source_dir) if f.endswith('.prt')]
    
    for prt_file in prt_files:
        prt_path = os.path.join(source_dir, prt_file)
        
        # 打开零件
        basePart, _ = theSession.Parts.OpenBase(prt_path)
        workPart = theSession.Parts.Work
        
        # === 执行操作（如导出 STEP）===
        stp_path = os.path.join(output_dir, prt_file.replace('.prt', '.stp'))
        export_step_203(workPart, stp_path)
        
        # 保存并关闭
        basePart.Close(NXOpen.BasePart.CloseWholeTree.True, 
                       NXOpen.BasePart.CloseModified.CloseModified, None)
    
    NXOpen.UF.UFSession.GetUFSession().Ui.DisplayMessage(
        f"批量处理完成：{len(prt_files)} 个零件", 1)

def export_step_203(workPart, filepath):
    """导出 STEP AP203"""
    stepCreator = workPart.StepCreator
    # ... STEP 导出逻辑（可从 Journaling 录制获取）

if __name__ == '__main__':
    main()
```

---

## 四、遍历特征模板

```python
import NXOpen

def traverse_features():
    theSession = NXOpen.Session.GetSession()
    workPart = theSession.Parts.Work
    listingWindow = theSession.ListingWindow
    listingWindow.Open()
    
    listingWindow.WriteFullline(f"{'序号':<6}{'特征名':<30}{'类型':<25}")
    listingWindow.WriteFullline("-" * 61)
    
    for i, feat in enumerate(workPart.Features):
        name = feat.GetFeatureName()
        feat_type = feat.FeatureType
        listingWindow.WriteFullline(f"{i:<6}{name:<30}{feat_type:<25}")
    
    listingWindow.WriteFullline(f"\n共 {len(workPart.Features)} 个特征")
    listingWindow.Close()

if __name__ == '__main__':
    traverse_features()
```

---

## 五、获取几何属性模板

```python
import NXOpen

def get_body_properties():
    """遍历所有实体，获取体积和质量"""
    theSession = NXOpen.Session.GetSession()
    workPart = theSession.Parts.Work
    listingWindow = theSession.ListingWindow
    listingWindow.Open()
    
    for body in workPart.Bodies:
        if body.IsSolidBody:
            mp = body.GetMassProperties()
            listingWindow.WriteFullline(f"实体: {body.JournalIdentifier}")
            listingWindow.WriteFullline(f"  体积: {mp.Volume:.3f} mm³")
            listingWindow.WriteFullline(f"  质量: {mp.Mass:.3f} kg")
            listingWindow.WriteFullline(f"  表面积: {mp.SurfaceArea:.3f} mm²")
    
    listingWindow.Close()

if __name__ == '__main__':
    get_body_properties()
```

---

## 六、错误处理模板

```python
import NXOpen
import traceback

def main():
    try:
        theSession = NXOpen.Session.GetSession()
        workPart = theSession.Parts.Work
        
        if workPart is None:
            raise RuntimeError("没有打开的工作部件")
        
        # === 业务逻辑 ===
        # ...
        
        theSession.UpdateManager.DoUpdate()
    
    except Exception as e:
        error_msg = f"脚本执行失败:\n{str(e)}\n\n{traceback.format_exc()}"
        # 写入 Listing Window 便于排查
        theSession = NXOpen.Session.GetSession()
        theSession.ListingWindow.Open()
        theSession.ListingWindow.WriteFullline(error_msg)
        theSession.ListingWindow.Close()
        
        # 弹窗提示
        NXOpen.UF.UFSession.GetUFSession().Ui.DisplayMessage(
            f"错误: {str(e)}", 1)

if __name__ == '__main__':
    main()
```

---

## 七、【试改】互动模板

将以下代码保存为 `.py` 在 NX 中运行（Journal → Play），然后修改参数观察变化：

```python
import NXOpen

def main():
    """【试改】创建不同尺寸的长方体阵列"""
    theSession = NXOpen.Session.GetSession()
    workPart = theSession.Parts.Work
    
    # 🔧 试改 1：修改下面的尺寸列表
    sizes = [(100, 50, 30), (80, 40, 20), (60, 30, 15)]
    
    # 🔧 试改 2：修改间距
    spacing = 150.0
    
    for i, (l, w, h) in enumerate(sizes):
        blockBuilder = workPart.Features.CreateBlockFeatureBuilder(None)
        blockBuilder.Dimensions.X.Value = l
        blockBuilder.Dimensions.Y.Value = w
        blockBuilder.Dimensions.Z.Value = h
        blockBuilder.SetOriginAndLengths(
            NXOpen.Point3d(i * spacing, 0.0, 0.0),
            NXOpen.Point3d(i * spacing + l, w, h)
        )
        blockBuilder.CommitFeature()
        blockBuilder.Destroy()
    
    theSession.UpdateManager.DoUpdate()

if __name__ == '__main__':
    main()
```

---

## 八、相关笔记

- [[UG二次开发 MOC]]
- [[NX Open API 总览]]
- [[Journaling 录制宏]]
- [[特征创建 API]]
- [[表达式与参数化]]

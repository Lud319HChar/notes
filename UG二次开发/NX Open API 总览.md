# NX Open API 总览

> **概念笔记** | NX Open 架构、五语言对比、Session-Parts-Features 三层模型

---

## 一、NX Open 是什么

NX Open 是 Siemens NX 的官方应用程序编程接口，允许开发者通过编程方式访问和操控 NX 的全部功能。支持五种编程语言，底层统一调用 UFUNC C 引擎。

---

## 二、五语言对比

| 语言 | 执行效率 | 学习曲线 | 典型应用 | 推荐度 |
|:--|:--|:--|:--|:--|
| **Python** | 中 | 最低 | 自动化脚本、数据处理、快速原型 | ⭐⭐⭐⭐⭐ 入门首选 |
| **C++** | 最高 | 高 | 高性能插件、实时 UI、复杂算法 | ⭐⭐⭐ 专业开发 |
| **C#** | 高 | 中 | Windows 平台、Block UI 对话框 | ⭐⭐⭐ .NET 生态 |
| **VB.NET** | 中高 | 中 | 遗留系统维护、Journaling 默认语言 | ⭐⭐ 逐步淘汰 |
| **Java** | 中 | 中 | 跨平台应用 | ⭐⭐ 小众场景 |

> **学校为何教 Python**：Python 语法简洁、无需编译、NX 10 起原生支持，且录制宏可直接导出 Python 代码——最适合机械/制造背景工程师入门。

---

## 三、三层核心对象模型

```
NXOpen.Session (会话层)      ← 唯一的全局入口，管理整个 NX 进程
  ├─ .Parts (部件集合)         ← 管理所有打开的 .prt 文件
  │   ├─ .Work (当前工作部件)
  │   └─ .Display (当前显示部件)
  ├─ .ListingWindow (信息窗口)
  ├─ .UpdateManager (更新管理器)
  └─ .CAMSession (CAM 会话)

NXOpen.Part (部件层)         ← 一个 .prt 文件
  ├─ .Features (特征集合)     ← 块、孔、拉伸、旋转等
  ├─ .Bodies (实体集合)       ← 实体、片体
  ├─ .Expressions (表达式)    ← 参数化驱动
  ├─ .Layers (图层)
  └─ .CAMSetup (CAM 设置)

NXOpen.Features (特征层)     ← 具体的建模特征
  ├─ BlockFeatureBuilder
  ├─ CylinderBuilder
  ├─ ExtrudeBuilder
  └─ ...
```

---

## 四、Python 脚本最小骨架

```python
import NXOpen
import NXOpen.UF

def main():
    # 1. 获取全局会话对象（单例，永远只有一个）
    theSession = NXOpen.Session.GetSession()
    
    # 2. 获取当前工作部件
    workPart = theSession.Parts.Work
    
    # 3. 执行具体操作（创建、修改、查询……）
    # ...
    
    # 4. 提交更新
    theSession.UpdateManager.DoUpdate()

if __name__ == '__main__':
    main()
```

---

## 五、关键设计模式：Builder 模式

NX Open 中创建/修改特征全部使用 **FeatureBuilder** 模式：

```
1. 创建 Builder：CreateXxxFeatureBuilder(None)
2. 设置属性：builder.Dimensions.X.Value = 100.0
3. 提交特征：builder.CommitFeature()
4. 销毁 Builder：builder.Destroy()
```

> **为什么是 Builder 而非直接 new**：因为 NX 特征创建是事务性的——Builder 是"草稿"，Commit 是"确认"，Destroy 是"放弃"。这允许用户在最终确认前预览和回滚。

---

## 六、关键字快速索引

| 你想做的事 | 查这个 |
|:--|:--|
| 获取当前打开的零件 | `theSession.Parts.Work` |
| 创建新零件 | `theSession.Parts.NewFile()` |
| 遍历所有特征 | `workPart.Features` |
| 获取实体体积 | `body.GetMassProperties()` |
| 写信息到 Listing Window | `theSession.ListingWindow.WriteFullline()` |
| 弹出消息框 | `NXOpen.UF.UFSession.GetUFSession().Ui.DisplayMessage()` |
| 选择面/边/体 | `ScCollector` + `Block UI` |
| 读表达式值 | `workPart.Expressions.FindObject("p0")` |

---

## 七、相关笔记

- [[UG二次开发 MOC]]
- [[NX Open 对象模型]]
- [[Python NX Open 基础模板]]
- [[Journaling 录制宏]]
- [[UG二次开发概述]]

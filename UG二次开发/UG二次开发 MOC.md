# UG二次开发 MOC

> **MOC 入口** | 需求 → 功能 → 产出物可追溯链路
> 
> 创建：2026-06-08 | 最后更新：2026-06-08

---

## 一、知识地图（12 篇原子笔记）

```
UG二次开发 MOC
  ├─ 【概念层】─────────────────────────
  │   ├─ [[NX Open API 总览]]           —— API 架构、语言选择、Session 模型
  │   ├─ [[NX Open 对象模型]]           —— 对象层级树：Session→Part→Feature→Body→Face
  │   └─ [[UG二次开发概述]]            —— 什么是二次开发、三类开发方式对比
  │
  ├─ 【工具与流程层】───────────────────
  │   ├─ [[Journaling 录制宏]]          —— 录制→清洗→改造 三步法（学校教学内容）
  │   ├─ [[Block UI Styler]]            —— 自定义对话框设计
  │   └─ [[NX 版本升级 API 迁移]]       —— API Deprecation 管理
  │
  ├─ 【编程参考层】───────────────────
  │   ├─ [[Python NX Open 基础模板]]     —— 可复用的代码骨架
  │   ├─ [[特征创建 API]]               —— Block/Cylinder/Extrude 等 FeatureBuilder 模式
  │   ├─ [[表达式与参数化]]             —— Expression 读写、参数驱动建模
  │   └─ [[NX Open CAM API]]            —— CAM 会话、刀具库、FBM 特征加工
  │
  └─ 【避坑与路线】───────────────────
      ├─ [[UG二次开发常见错误清单]]     —— 录制语言错误、版本问题、权限等
      └─ [[UG二次开发学习路线]]         —— 阶段式路线图
```

---

## 二、需求 → 功能 → 产出物追溯链路

### 需求 1：批量导出 STEP 文件
- **功能**：[[Journaling 录制宏]] → 录制单次导出操作 → 获取 API 调用链
- **改造**：[[Python NX Open 基础模板]] → 添加循环 + 文件路径变量
- **产出物**：`batch_export_step.py`
- **验证标准**：脚本导出 50 个零件的时间 vs 手动导出 50 个的时间，误差 < 1%

### 需求 2：为产品族创建参数化模板
- **功能**：[[表达式与参数化]] → Expression 读取与写入
- **功能**：[[Block UI Styler]] → 自定义参数输入对话框
- **产出物**：`prt_template.prt` + `parametric_dialog.dlx` + `parametric_dialog.py`
- **验证标准**：修改 5 组参数后模型自动更新，关键尺寸测量值与理论值偏差 < 0.001mm

### 需求 3：自动生成 CAM 刀路（FBM）
- **功能**：[[NX Open CAM API]] → 特征识别 → 自动创建操作 → 生成刀轨
- **改造**：[[Journaling 录制宏]] → 录制单次 FBM 操作 → 套用批量循环
- **产出物**：`batch_fbm.py` + 标准刀具库模板
- **验证标准**：50 个孔类特征的识别率和加工策略匹配率 ≥ 95%

### 需求 4：开发自定义检查工具
- **功能**：[[特征创建 API]] → 遍历模型特征树 → 提取属性值
- **功能**：[[Block UI Styler]] → 检查结果展示对话框
- **产出物**：`custom_checker.dlx` + `custom_checker.py`
- **验证标准**：检查逻辑准确率 100%，假阳性率 < 5%

### 需求 5：视图/布局自动化（UFUNC）
- **功能**：[[UG二次开发概述]] → UG NX 二次开发概述 → UFUNC C API 视图控制
- **产出物**：`view_setup.c` / `view_setup.py`
- **验证标准**：批量设置 20 个零件视图的着色模式 + 适配，零失败

---

## 三、能力栈总览

| 层级 | 技术 | 典型产出 |
|:--|:--|:--|
| **API 层** | NX Open (Python / C++ / C# / VB.NET / Java) | `.py` / `.dll` 功能脚本 |
| **录制入门层** | Journaling（录制宏） | 原始 `.py` 脚本（需清洗） |
| **UI 层** | Block UI Styler | `.dlx` + `.py` 文件对 |
| **底层 C API 层** | UFUNC (User Function) | `.dll` 动态库（C/C++） |
| **集成层** | Teamcenter API / REST | 接口脚本与 PLM 集成 |
| **知识管理层** | Machining Knowledge Database | 刀具库 + 特征工艺模板 |

---

## 四、相关笔记

- [[NX Open API 总览]]
- [[Journaling 录制宏]]
- [[Python NX Open 基础模板]]
- [[UG二次开发概述]]
- [[UG二次开发学习路线]]

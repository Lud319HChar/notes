# NXUG二次开发

> **整理自：https://www.ugapi.com/thread-5962-1.html (UG API 中文论坛)**
>
> 本文整理 UG NX 二次开发的完整框架，涵盖 UFUNC（C API）、NX Open（多语言封装）和 Journaling（录制宏）三类开发方式，附论坛实测代码与工程实践要点。

---

## 一、什么是 NXUG 二次开发

UG NX（原 Unigraphics，现 Siemens NX）提供三层应用程序编程接口，允许开发者通过编程扩展软件功能：

| 层次 | 技术 | 语言 | 适用场景 |
|:--|:--|:--|:--|
| **底层 C API** | UFUNC (User Function) | C / C++ | 底层几何操作、视图控制、高性能计算 |
| **高层封装 API** | NX Open | Python / C++ / C# / VB.NET / Java | 自动化脚本、自定义功能、UI 工具 |
| **零代码入门** | Journaling (录制宏) | Python / VB.NET | 学习 API、快速原型、简单批处理 |

三者调用关系：

```
NX Open Python/C++/C#  ← 高层封装，推荐新人入门
        ↓
    UFUNC C API        ← 底层引擎，所有 API 最终调用
```

---

## 二、UFUNC C API：视图控制实战

以下代码来自 UG API 论坛实测，演示 **UFUNC 核心操作：视图旋转、着色模式切换、视图适配**。

> 来源：https://www.ugapi.com/thread-5962-1.html

### 完整代码

```c
#include <uf_view.h>
#include <uf_disp.h>
#include <uf_layout.h>
#include <uf_csys.h>
#include <uf_obj.h>
#include <uf_vec.h>
#include <uf_mtx.h>

tag_t view_tag = NULL_TAG;

// 定义视图方向：X 轴和 Y 轴方向向量
double x[3] = {1, 0, 0};
double y[3] = {0, 1, 0};

// 旋转视图到指定方向
double rp4[6] = {x[0], x[1], x[2], y[0], y[1], y[2]};
uc6434("", 4, view_tag, rp4);

// 查询当前视图的显示属性
UF_VIEW_visualization_t view_data;
UF_VIEW_ask_visualization(view_tag, &view_data);

// 设置着色模式为全着色
view_data.display_mode = UF_VIEW_FULLY_SHADED;
UF_VIEW_set_visualization(view_tag, &view_data);

// 视图适配（缩放因子 0.5）
UF_VIEW_fit_view(view_tag, 0.5);
```

### 代码逐段解析

| 代码块 | 作用 | API 函数 |
|:--|:--|:--|
| `#include <uf_xxx.h>` | 引入 UFUNC 头文件 | 视图/显示/坐标系/对象操作 |
| `double x[3]`, `y[3]` | 定义目标视图方向（看向 X 轴方向） | — |
| `uc6434()` | 旋转视图到指定方向 | 旧版视图旋转函数 |
| `UF_VIEW_ask_visualization()` | 获取当前视图的显示配置 | 查询着色模式、线框模式等 |
| `UF_VIEW_FULLY_SHADED` | 设置为全着色渲染 | 显示模式枚举值 |
| `UF_VIEW_set_visualization()` | 应用新的显示配置 | 使着色设置生效 |
| `UF_VIEW_fit_view()` | 视图自动适配到窗口 | 缩放因子 0.5 = 留白边距 |

### 视图显示模式枚举

| 枚举值 | 显示效果 |
|:--|:--|
| `UF_VIEW_WIREFRAME` | 线框模式 |
| `UF_VIEW_HIDDEN_LINE` | 隐藏线可见（灰色虚线） |
| `UF_VIEW_ANALYZE` | 分析模式 |
| `UF_VIEW_FULLY_SHADED` | 全着色模式 |
| `UF_VIEW_SHADED_WITH_EDGES` | 带边着色 |
| `UF_VIEW_STUDIO` | 工作室渲染（真实材质） |

---

## 三、UFUNC 核心头文件清单

```c
#include <uf.h>           // UFUNC 初始化/终止（UF_initialize / UF_terminate）
#include <uf_part.h>      // 部件操作（打开、保存、关闭）
#include <uf_modl.h>      // 建模特征（块、圆柱、拉伸、旋转……）
#include <uf_obj.h>       // 对象操作（设置名称、遍历、属性读写）
#include <uf_view.h>      // 视图控制（旋转、缩放、着色）
#include <uf_disp.h>      // 显示参数控制
#include <uf_layout.h>    // 布局管理（多视图布局）
#include <uf_csys.h>      // 坐标系创建与变换
#include <uf_vec.h>       // 向量运算
#include <uf_mtx.h>       // 矩阵运算
#include <uf_curve.h>     // 曲线创建与编辑
#include <uf_ui.h>        // 用户界面（点构造器、类选择器）
#include <uf_assem.h>     // 装配操作
```

---

## 四、Journaling 录制宏

见 [[Journaling 录制宏]]（完整流程笔记）。

录制是学校教学的核心方法，原因有三：
1. 零文档入门——手动操作即自动出代码
2. 直接对应——每个 GUI 步骤可追溯对应的 API 调用
3. 可运行——清洗后即可 Play，立即看到效果

---

## 五、Python NX Open 入门

见 [[Python NX Open 基础模板]]（代码骨架）和 [[特征创建 API]]（各特征 Builder 速查）。

Python 路径的核心优势：
- 无需编译，改完即跑
- 语法简洁，适合机械/制造背景工程师
- 与 Journaling 录制无缝衔接（录制直接导出 Python）

---

## 六、开发环境配置

### NX Open C/C++ 编译环境

- Windows：Visual Studio（版本需与 NX 编译环境匹配）
- 头文件目录：`%UGII_ROOT_DIR%\ugopen\`
- 库文件目录：`%UGII_ROOT_DIR%\ugopen\`
- 链接库：`libugopenint.lib` `libufun.lib` `libnxopenuicpp.lib`

### NX Open Python 环境

- NX 自带独立 Python 环境，无需额外安装
- 符号命名冲突风险：避免 `import NXOpen` 和 `from NXOpen import *` 同时使用
- 资源释放：Builder 对象必须调用 `Destroy()`

---

## 七、实战经验

### 录制 - 清洗 - 改造三步法

1. **录制**：Developer → Journal → Record → 做完操作 → Stop
2. **清洗**：删除 Mark 标记 / scaleABOUT 缩放 / rotmatrix 旋转 / 未操作默认值
3. **改造**：硬编码 → 变量 → 循环 → 错误处理 → Block UI 对话框

### UFUNC 视图操作常见坑

| 坑 | 解决 |
|:--|:--|
| `view_tag` 为 `NULL_TAG` 时操作失败 | 先用 `uc6434` 或其他方式获取有效 `view_tag` |
| 旋转矩阵方向不对导致视图异常 | 验证 `x` 和 `y` 向量正交（点积为 0） |
| `UF_VIEW_set_visualization` 后视图不刷新 | 调用 `UF_DISP_refresh()` 或 `UF_VIEW_fit_view()` |
| 编译报 `undefined reference to UF_xxx` | 检查链接库是否包含 `libufun.lib` |

---

## 八、相关笔记

- [[UG二次开发 MOC]] — 顶层入口
- [[UG二次开发概述]] — 三类开发方式对比、适用场景
- [[NX Open API 总览]] — API 架构、语言选择
- [[Journaling 录制宏]] — 录制→清洗→改造 完整流程
- [[Python NX Open 基础模板]] — 可复用代码骨架
- [[特征创建 API]] — FeatureBuilder 速查
- [[NX Open CAM API]] — CAM 自动化
- [[NX 版本升级 API 迁移]] — 版本兼容性
- [[UG二次开发常见错误清单]] — 错误速查
- [[UG二次开发学习路线]] — 阶段式学习路径

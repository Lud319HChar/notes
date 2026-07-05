# UG二次开发概述

> **概念笔记** | 什么是UG二次开发、三类开发方式、适用场景

---

## 一、定义

UG二次开发是指在 Siemens NX（原 Unigraphics）平台上，通过其提供的应用程序编程接口（API），编写程序来扩展、定制或自动化 NX 功能，以满足企业特定的设计和制造需求。

本质上是把**人工重复操作 → 程序化自动执行**。

---

## 二、三类开发方式对比

| 开发方式 | 语言 | 执行方式 | 门槛 | 适用场景 |
|:--|:--|:--|:--|:--|
| **Journaling（录制宏）** | Python / VB.NET | NX 内 Play 运行 | 最低 | 学习 API、快速原型、简单批处理 |
| **NX Open** | Python / C++ / C# / VB.NET / Java | NX 内运行 / 外部调用 | 中 | 自动化脚本、自定义功能、UI 工具 |
| **UFUNC（User Function）** | C / C++ | 编译为 .dll，NX 加载 | 最高 | 底层几何操作、高性能计算、复杂算法 |

### 选型决策

```
需求判定
  ├─ 只是自动重复已有 GUI 操作？
  │   └─ Journaling 录制 → 清洗 → 运行
  ├─ 需要循环/条件判断/文件读写/UI？
  │   └─ NX Open Python（推荐入门）
  ├─ 需要高性能或底层几何算法？
  │   └─ NX Open C++ / UFUNC C
  └─ 需要与 Teamcenter 深度集成？
      └─ Teamcenter API + NX Open
```

---

## 三、UFUNC（User Function）简介

UFUNC 是 NX 最早的 C 语言 API，提供最底层的几何和系统操作接口。**所有高层 API（NX Open Python/C++等）底层最终都调用 UFUNC**。

### UFUNC 典型头文件

```c
#include <uf.h>          // 核心初始化/终止
#include <uf_part.h>     // 部件操作
#include <uf_modl.h>     // 建模特征
#include <uf_obj.h>      // 对象操作
#include <uf_view.h>     // 视图控制
#include <uf_disp.h>     // 显示控制
#include <uf_csys.h>     // 坐标系
#include <uf_mtx.h>      // 矩阵运算
#include <uf_vec.h>      // 向量运算
```

### UFUNC 代码示例：设置视图着色并适配

来源：https://www.ugapi.com/thread-5962-1.html

```c
#include <uf_view.h>
#include <uf_disp.h>

tag_t view_tag = NULL_TAG;
double x[3] = {1, 0, 0};
double y[3] = {0, 1, 0};

// 旋转视图到指定方向（X轴方向，Y轴方向）
double rp4[6] = {x[0], x[1], x[2], y[0], y[1], y[2]};
uc6434("", 4, view_tag, rp4);

// 查询视图显示属性
UF_VIEW_visualization_t view_data;
UF_VIEW_ask_visualization(view_tag, &view_data);

// 设置为着色显示模式
view_data.display_mode = UF_VIEW_FULLY_SHADED;
UF_VIEW_set_visualization(view_tag, &view_data);

// 视图适配（缩放因子 0.5）
UF_VIEW_fit_view(view_tag, 0.5);
```

### UFUNC 关键函数表

| 函数 | 功能 | 所属头文件 |
|:--|:--|:--|
| `UF_initialize()` | 初始化 UFUNC 环境 | `uf.h` |
| `UF_terminate()` | 终止 UFUNC 环境 | `uf.h` |
| `UF_PART_open()` | 打开部件文件 | `uf_part.h` |
| `UF_PART_save()` | 保存部件 | `uf_part.h` |
| `UF_UI_point_construct()` | 点构造器 | `uf_ui.h` |
| `UF_MODL_create_block1()` | 创建长方体 | `uf_modl.h` |
| `UF_MODL_create_cylinder1()` | 创建圆柱体 | `uf_modl.h` |
| `UF_OBJ_set_name()` | 设置对象名称 | `uf_obj.h` |
| `UF_OBJ_cycle_objs_in_part()` | 遍历部件中所有对象 | `uf_obj.h` |
| `UF_CSYS_create_matrix()` | 创建矩阵 | `uf_csys.h` |
| `UF_VIEW_ask_visualization()` | 查询视图显示属性 | `uf_view.h` |
| `UF_VIEW_set_visualization()` | 设置视图显示属性 | `uf_view.h` |
| `UF_VIEW_fit_view()` | 视图适配 | `uf_view.h` |
| `UF_DISP_set_display()` | 设置显示参数 | `uf_disp.h` |

---

## 四、三种 API 的调用链关系

```
用户脚本层
  ├─ NX Open Python   ← 推O荐入门，语法简洁
  ├─ NX Open C++      ← 高性能需求
  ├─ NX Open C#       ← Windows 生态
  ├─ NX Open Java     ← 跨平台
  └─ NX Open VB.NET   ← 遗留系统

  ↓ 底层统一调用 ↓

UFUNC C API            ← 所有高层 API 的最终执行引擎
```

> **关键认知**：NX Open Python 实质上是对 UFUNC C API 的 Python 封装。部分冷门 UFUNC 函数没有 Python 封装，此时需要直接调用 `NXOpen.UF` 命名空间下的对应函数。

---

## 五、NX 二次开发资料来源

| 类型 | 资源 | 地址 |
|:--|:--|:--|
| 官方文档 | NX Open Python Reference | `https://docs.sw.siemens.com/` 选对应 NX 版本 |
| 官方文档 | UFUNC C Reference | 随 NX 安装目录 `\UGOPEN\` |
| 论坛 | UG API 中文论坛 | `https://www.ugapi.com/` |
| GitHub | NX Open Python Tutorials | `github.com/j-eggi/NXOpen_Python_tutorials` |
| 书籍 | 《UG NX Open 二次开发实例教程》 | — |
| 安装目录 | 自带示例代码 | `%UGII_ROOT_DIR%\ugopen\SampleNXOpenApplications\` |

---

## 六、相关笔记

- [[UG二次开发 MOC]]
- [[NX Open API 总览]]
- [[Journaling 录制宏]]
- [[UG二次开发学习路线]]

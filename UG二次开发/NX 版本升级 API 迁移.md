# NX 版本升级 API 迁移

> **避坑笔记** | API Deprecation 检查方法、版本差异对照

---

## 一、核心问题

NX 每年发布多个版本，西门子会弃用（Deprecate）部分旧 API 并引入新 API。你的脚本在某版本能跑，升级后可能报 `AttributeError` 或 `MethodNotFound`。

**这不是你的代码有问题，是 API 变了。**

---

## 二、Deprecation 检查三步法

### Step 1：查看 NX 安装目录下的 Deprecation 清单

```
%UGII_ROOT_DIR%\ugopen\NXOpenDeprecated.htm
```

这个 HTML 文件列出了当前版本所有被标记为弃用的 API，以及推荐的替代 API。

### Step 2：在官方文档中核对版本对应关系

```
https://docs.sw.siemens.com/
→ 选择你使用的 NX 版本号
→ 搜索你使用的 API 函数名
→ 如果文档写 "Deprecated since NX 19xx"，说明该停用了
```

### Step 3：用代码自检

```python
import NXOpen

def check_api_availability():
    """检查关键 API 是否可用"""
    theSession = NXOpen.Session.GetSession()
    listingWindow = theSession.ListingWindow
    listingWindow.Open()
    
    # 关键 API 清单
    checks = [
        ("GetSession", lambda: NXOpen.Session.GetSession()),
        ("Parts.Work", lambda: theSession.Parts.Work),
        ("Features", lambda: theSession.Parts.Work.Features),
        ("BlockFeatureBuilder", lambda: theSession.Parts.Work.Features
            .CreateBlockFeatureBuilder(None)),
    ]
    
    for name, check_fn in checks:
        try:
            check_fn()
            listingWindow.WriteFullline(f"[OK] {name}")
        except Exception as e:
            listingWindow.WriteFullline(f"[FAIL] {name}: {e}")
    
    listingWindow.Close()

if __name__ == '__main__':
    check_api_availability()
```

---

## 三、常见版本差异（持续更新）

| 弃用 API | 出现版本 | 替代 API | 影响范围 |
|:--|:--|:--|:--|
| `workPart.Features.FindObject()` | NX 1847+ | 大部分功能移入 `workPart.Features` 方法 | 特征查找 |
| 旧 `BlockFeatureBuilder` 参数 | NX 1926+ | 使用新 Builder 属性路径 | 块创建 |
| `UF_CURVE_create_line()` | NX 12+ | `UF_CURVE_create_line_2()` | 曲线创建 |
| 旧 Journaling 代码（VB） | 逐步淘汰 | 全面推荐 Python | 录制宏 |

---

## 四、脚本兼容性最佳实践

### 方案 A：条件判断（适合跨版本小脚本）

```python
def get_block_builder(workPart):
    """兼容不同版本创建 BlockBuilder"""
    try:
        # 新版本 API（NX 1926+）
        return workPart.Features.CreateBlockFeatureBuilder(None)
    except AttributeError:
        # 旧版本 API 回退
        return workPart.Features.CreateBlockFeatureBuilder()
```

### 方案 B：版本号判断（适合大批量脚本库）

```python
def get_nx_version():
    """获取 NX 版本号"""
    session = NXOpen.Session.GetSession()
    return session.GetEnvironmentVariableValue("UGII_MAJOR_VERSION")

nx_version = get_nx_version()

if nx_version >= "1926":
    # 新版本逻辑
    ...
else:
    # 旧版本逻辑
    ...
```

### 方案 C：回归测试（企业部署推荐）

建立标准测试零件 + 测试脚本，每次 NX 升级后跑一遍：

```python
def regression_test():
    """升级后回归测试"""
    tests = [
        ("创建长方体", test_create_block),
        ("创建圆柱体", test_create_cylinder),
        ("读取表达式", test_read_expression),
        ("FBM 特征识别", test_fbm_find_features),
        ("导出 STEP", test_export_step),
    ]
    
    session = NXOpen.Session.GetSession()
    listingWindow = session.ListingWindow
    listingWindow.Open()
    
    for test_name, test_fn in tests:
        try:
            test_fn()
            listingWindow.WriteFullline(f"[PASS] {test_name}")
        except Exception as e:
            listingWindow.WriteFullline(f"[FAIL] {test_name}: {str(e)}")
    
    listingWindow.Close()
```

---

## 五、关键目录速查

| 路径 | 内容 |
|:--|:--|
| `%UGII_ROOT_DIR%\ugopen\` | NX Open 头文件、库文件、示例 |
| `%UGII_ROOT_DIR%\ugopen\NXOpenDeprecated.htm` | 弃用 API 清单 |
| `%UGII_ROOT_DIR%\ugopen\SampleNXOpenApplications\` | 官方示例代码 |
| `%UGII_USER_DIR%\startup\` | 用户自定义菜单/按钮/脚本 |

---

## 六、相关笔记

- [[UG二次开发 MOC]]
- [[NX Open API 总览]]
- [[UG二次开发常见错误清单]]

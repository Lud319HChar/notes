# UG二次开发常见错误清单

> **避坑笔记** | 错误速查与解决，按频率从高到低排列

---

## 一、环境配置类

### 1. 录制语言忘记切 Python

**现象**：Journaling 生成的代码是 VB.NET 语法，不是 Python。

**原因**：NX 默认录制语言是 VB.NET。

**解决**：
```
File → Preferences → User Interface → Journal → Journal Language → Python
```
> 这是每个新安装 NX 的**第一件事**，必须立即改。

### 2. NX 内嵌 Python 版本与系统 Python 不一致

**现象**：`import numpy` 报 `ModuleNotFoundError`。

**原因**：NX 自带独立的 Python 环境（如 NX 12 自带 Python 2.7，NX 1926+ 自带 Python 3.x），与系统安装的 Python 隔离。

**解决**：
- **短期**：在 NX 脚本中只 `import NXOpen` + Python 标准库（`os`, `sys`, `json`, `csv` 等）
- **长期**：如需 numpy/pandas，在 NX 安装目录的 Python 下用 pip 安装：
  ```
  %UGII_ROOT_DIR%\python\python.exe -m pip install numpy
  ```

### 3. Developer 选项卡看不到

**解决**：右键 Ribbon 栏空白处 → 勾选 Developer。

---

## 二、代码逻辑类

### 4. 忘记 `Destroy()` Builder

**现象**：多次运行脚本后 NX 越来越卡，最终崩溃。

**原因**：每次 `CreateXxxBuilder()` 创建的对象没调用 `Destroy()` 释放。

**规范**：
```python
builder = workPart.Features.CreateBlockFeatureBuilder(None)
# ... 设置属性 ...
builder.CommitFeature()
builder.Destroy()  # ← 这一行绝对不能漏
```

### 5. 忘记 `DoUpdate()`

**现象**：修改表达式或特征参数后，模型显示没变化。

**解决**：在操作末尾加：
```python
theSession.UpdateManager.DoUpdate()
```

### 6. print() 不显示任何东西

**现象**：脚本里的 `print("hello")` 在 NX 中看不到输出。

**解决**：NX 不使用标准输出流，改用：
```python
# 弹窗提示（适合单条消息）
NXOpen.UF.UFSession.GetUFSession().Ui.DisplayMessage("hello", 1)

# 大量文本输出
listingWindow = theSession.ListingWindow
listingWindow.Open()
listingWindow.WriteFullline("hello")
# ... 更多行 ...
listingWindow.Close()
```

### 7. 录制代码直接 Play 报错

**现象**：录制后立刻 Play，出现各种 `AttributeError`。

**解决**：录制代码**必须清洗**后才能运行。见 [[Journaling 录制宏#三、代码清洗]]

---

## 三、路径与权限类

### 8. 脚本路径含中文或空格

**现象**：Play 脚本时报 `FileNotFoundError` 或乱码提示。

**解决**：脚本文件名和路径全部用**英文+数字+下划线**。
- ✅ `D:\scripts\export_step.py`
- ❌ `D:\我的脚本\导出STEP.py`

### 9. 保存/导出时提示"拒绝访问"

**现象**：脚本中写文件（SaveAs / Export）时报权限错误。

**解决**：
- 输出路径避开系统保护目录（`C:\Windows`, `C:\Program Files`）
- 用用户目录或明确的 `D:\Output\`

---

## 四、CAM 特有

### 10. 未进入 Manufacturing 应用就调用 CAM API

**现象**：CAM 相关代码报 `NullReferenceError`。

**解决**：在 CAM 代码前确保已切换应用：
```python
if session.ApplicationName != "UG_APP_MANUFACTURING":
    session.ApplicationSwitchImmediate("UG_APP_MANUFACTURING")
```

### 11. 刀具库为空导致 FBM 无法匹配

**现象**：FBM 特征识别成功，但"创建特征工艺"失败。

**解决**：必须先建立刀具库和特征工艺模板，见 [[NX Open CAM API#七、制造知识库]]

---

## 五、版本相关

### 12. 升级 NX 后旧脚本报错

见 [[NX 版本升级 API 迁移]]

---

## 六、排查优先级

遇到脚本报错时按此顺序排查：

```
1. 检查环境配置（录制语言 / Python 版本 / Developer 选项卡）
2. 检查代码是否有 Destroy / DoUpdate / 路径中文
3. 检查当前是否在正确的 NX 应用环境（Modeling vs Manufacturing）
4. 用 Listing Window 输出中间变量，定位具体出错行
5. 查 NX 版本对应文档，确认 API 未被弃用
```

---

## 七、相关笔记

- [[UG二次开发 MOC]]
- [[Journaling 录制宏]]
- [[NX 版本升级 API 迁移]]
- [[Python NX Open 基础模板]]

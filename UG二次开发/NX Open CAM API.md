# NX Open CAM API

> **参考笔记** | CAM 会话、操作创建、刀具库、FBM 特征加工自动化

---

## 一、CAM 环境初始化

CAM 操作必须在 Manufacturing 应用环境中进行，且需获取 CAMSession：

```python
import NXOpen
import NXOpen.CAM

def init_cam():
    """初始化 CAM 环境"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    # 如果未进入 Manufacturing 应用，先进入
    if session.ApplicationName != "UG_APP_MANUFACTURING":
        session.ApplicationSwitchImmediate("UG_APP_MANUFACTURING")
    
    # 获取 CAM 会话和设置
    camSession = NXOpen.CAM.CAMSession.GetCAMSession()
    camSetup = camSession.CAMSetups.FindWithName("Setup")
    
    return camSession, camSetup
```

---

## 二、CAM 对象层级

```
CAMSession
├── CAMSetups (CAM 设置集合)
│   └── CAMSetup
│       ├── MachineCoordinateSystem (MCS)
│       ├── PartGeometry (零件几何体)
│       ├── BlankGeometry (毛坯几何体)
│       ├── Operations (操作集合)
│       │   ├── PlanarMilling
│       │   ├── CavityMilling
│       │   ├── Drilling
│       │   └── ...
│       ├── ToolCarriers (刀具集合)
│       │   ├── EndMill
│       │   ├── BallMill
│       │   ├── Drill
│       │   └── ...
│       └── Programs (程序组)
```

---

## 三、创建 CAM 操作（以 CavityMilling 为例）

```python
def create_cavity_milling(camSetup, tool):
    """创建型腔铣操作"""
    
    # 创建操作 Builder
    opBuilder = camSetup.CAMOperationCollection.CreateCavityMillingBuilder()
    
    # 设置几何体
    opBuilder.Geometry.Part = camSetup.PartGeometry
    opBuilder.Geometry.Blank = camSetup.BlankGeometry
    
    # 设置刀具
    opBuilder.Tool = tool
    
    # 设置切削参数
    opBuilder.Stepover.DistanceBuilder.Value = 10.0  # 步距
    opBuilder.DepthPerCut.Value = 2.0  # 每刀深度
    
    # 提交操作
    operation = opBuilder.Commit()
    opBuilder.Destroy()
    
    return operation
```

---

## 四、创建刀具

```python
def create_endmill(camSetup, name="ENDMILL_D10", diameter=10.0, 
                   length=75.0, flute_length=30.0):
    """创建立铣刀"""
    
    toolBuilder = camSetup.CAMToolCollection.CreateEndMillBuilder()
    toolBuilder.ToolNumber = 1
    toolBuilder.Name = name
    
    # 刀具参数
    toolBuilder.TlDiameterBuilder.Value = diameter
    toolBuilder.TlLengthBuilder.Value = length
    toolBuilder.TlFluteLengthBuilder.Value = flute_length
    toolBuilder.TlNumFlutesBuilder.Value = 4
    
    tool = toolBuilder.Commit()
    toolBuilder.Destroy()
    
    return tool


def create_drill(camSetup, name="DRILL_D8", diameter=8.0):
    """创建钻头"""
    
    toolBuilder = camSetup.CAMToolCollection.CreateDrillBuilder()
    toolBuilder.Name = name
    toolBuilder.TlDiameterBuilder.Value = diameter
    
    tool = toolBuilder.Commit()
    toolBuilder.Destroy()
    
    return tool
```

---

## 五、FBM 特征识别（基于特征的加工）

FBM 是 NX CAM 的核心 AI 辅助功能——自动识别零件几何特征并匹配加工策略。

```python
def run_fbm():
    """执行基于特征的加工"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    camSession = NXOpen.CAM.CAMSession.GetCAMSession()
    camSetup = camSession.CAMSetups.FindWithName("Setup")
    
    # 1. 查找特征
    finder = camSetup.MachiningFeatureNavigator
    features = finder.GetFeatures()
    
    # 2. 特征分组（同类特征编组）
    feature_groups = {}
    for feat in features:
        feat_type = feat.Type
        if feat_type not in feature_groups:
            feature_groups[feat_type] = []
        feature_groups[feat_type].append(feat)
    
    # 3. 为每组特征创建特征工艺
    for feat_type, feat_list in feature_groups.items():
        # 创建特征工艺（系统自动匹配刀具+策略）
        fp_builder = camSetup.CreateFeatureProcessBuilder(feat_list)
        fp_builder.Commit()
        fp_builder.Destroy()
    
    session.UpdateManager.DoUpdate()
```

---

## 六、生成刀轨与后处理

```python
def generate_and_post(operation, postprocessor_path=None):
    """生成刀轨并输出 NC 代码"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    # 1. 生成刀轨
    operation.GenerateToolPath()
    
    # 2. 验证刀轨（可选）
    # verify_builder = operation.CreateToolPathVerifyBuilder()
    # verify_builder.Verify()
    # verify_builder.Destroy()
    
    # 3. 后处理输出 NC 代码
    if postprocessor_path:
        post_builder = operation.CreatePostBuilder(postprocessor_path)
        post_builder.OutputFile = r"D:\NC_Output\output.nc"
        post_builder.Post()
        post_builder.Destroy()
```

---

## 七、制造知识库 (Machining Knowledge)

CAM 自动化的核心是知识库的质量。知识库决定了 FBM 能匹配什么策略和刀具。

| 知识库组件 | 作用 | 配置路径 |
|:--|:--|:--|
| 刀具库 (Tool Library) | 定义所有可用刀具 | `%UGII_CAM_LIBRARY_TOOL_DIR%` |
| 特征工艺模板 | 定义特征类型→加工策略映射 | NX 界面 CAM → 知识库管理器 |
| 切削参数库 | 材料→切削速度/进给量 | 知识库 → 切削数据 |
| Rule-Based Suggestion | 企业自定义加工规则 | AI MMS 面板保存自定义建议 |

---

## 八、CAM 操作类型速查

| 操作类型 | API Builder | 适用工艺 |
|:--|:--|:--|
| 平面铣 | `CreatePlanarMillingBuilder()` | 2.5 轴平面加工 |
| 型腔铣 | `CreateCavityMillingBuilder()` | 3 轴粗加工 |
| 等高轮廓铣 | `CreateZLevelMillingBuilder()` | 陡峭侧壁半精/精加工 |
| 固定轴曲面铣 | `CreateFixedContourBuilder()` | 3 轴曲面精加工 |
| 可变轴曲面铣 | `CreateVariableContourBuilder()` | 5 轴联动 |
| 钻孔 | `CreateDrillingBuilder()` | 孔加工（钻/铰/攻丝） |
| 特征工艺 | `CreateFeatureProcessBuilder()` | FBM 自动编程 |

---

## 九、相关笔记

- [[UG二次开发 MOC]]
- [[Journaling 录制宏]]
- [[特征创建 API]]
- [[表达式与参数化]]

# 特征创建 API

> **参考笔记** | Block/Cylinder/Extrude/Revolve/Hole 等 FeatureBuilder 模式

---

## 一、通用 Builder 四步模式

所有特征创建都遵循同一套 Builder 生命周期：

```python
# 1. CREATE
builder = workPart.Features.CreateXxxFeatureBuilder(None)

# 2. SET（每个特征的属性不同，见下方各节）
builder.SomeProperty = value

# 3. COMMIT
feature = builder.CommitFeature()

# 4. DESTROY
builder.Destroy()
```

---

## 二、BlockFeature（长方体）

```python
import NXOpen

def create_block(length=100.0, width=50.0, height=30.0, 
                 origin=NXOpen.Point3d(0.0, 0.0, 0.0)):
    """创建长方体"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    builder = workPart.Features.CreateBlockFeatureBuilder(None)
    builder.Type = NXOpen.Features.BlockFeatureBuilder.Types.OriginAndEdgeLengths
    builder.Dimensions.X.Value = length
    builder.Dimensions.Y.Value = width
    builder.Dimensions.Z.Value = height
    builder.SetOriginAndLengths(origin, 
        NXOpen.Point3d(origin.X + length, origin.Y + width, origin.Z + height))
    builder.BooleanOption.Type = NXOpen.GeometricUtilities.BooleanOperation.BooleanType.Create
    
    feature = builder.CommitFeature()
    builder.Destroy()
    session.UpdateManager.DoUpdate()
    return feature
```

| 属性 | API | 说明 |
|:--|:--|:--|
| 类型 | `builder.Type` | `OriginAndEdgeLengths` / `TwoPointsAndHeight` |
| 尺寸 X | `builder.Dimensions.X.Value` | 长度（X 方向） |
| 尺寸 Y | `builder.Dimensions.Y.Value` | 宽度（Y 方向） |
| 尺寸 Z | `builder.Dimensions.Z.Value` | 高度（Z 方向） |
| 原点 | `builder.SetOriginAndLengths()` | 原点 + 对角点 |
| 布尔 | `builder.BooleanOption.Type` | `Create` / `Unite` / `Subtract` / `Intersect` |

---

## 三、CylinderFeature（圆柱体）

```python
def create_cylinder(diameter=50.0, height=100.0, 
                    origin=NXOpen.Point3d(0.0, 0.0, 0.0),
                    direction=NXOpen.Vector3d(0.0, 0.0, 1.0)):
    """创建圆柱体（轴+直径+高度）"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    builder = workPart.Features.CreateCylinderBuilder(None)
    builder.Type = NXOpen.Features.CylinderBuilder.Types.AxisDiameterAndHeight
    builder.Axis.Point = origin
    builder.Axis.Direction = direction
    builder.Diameter.Value = diameter
    builder.Height.Value = height
    builder.BooleanOption.Type = NXOpen.GeometricUtilities.BooleanOperation.BooleanType.Create
    
    feature = builder.CommitFeature()
    builder.Destroy()
    session.UpdateManager.DoUpdate()
    return feature
```

---

## 四、ExtrudeFeature（拉伸）

```python
def create_extrude(sketch_feature, start_distance=0.0, end_distance=50.0, 
                   direction=NXOpen.Vector3d(0.0, 0.0, 1.0)):
    """从草图拉伸创建实体"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    builder = workPart.Features.CreateExtrudeBuilder(None)
    
    # 选择拉伸截面（草图的曲线）
    section = builder.Section
    for curve in sketch_feature.GetAllGeometry():
        section.AddToSection(curve, None, None)
    
    builder.Limits.StartExtend.Value = start_distance
    builder.Limits.EndExtend.Value = end_distance
    builder.Direction = direction
    builder.BooleanOption.Type = NXOpen.GeometricUtilities.BooleanOperation.BooleanType.Create
    
    feature = builder.CommitFeature()
    builder.Destroy()
    session.UpdateManager.DoUpdate()
    return feature
```

---

## 五、RevolveFeature（旋转）

```python
def create_revolve(section_curves, axis_point, axis_direction, 
                   start_angle=0.0, end_angle=360.0):
    """旋转创建实体（角度单位：度）"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    builder = workPart.Features.CreateRevolveBuilder(None)
    
    # 添加截面曲线
    section = builder.Section
    for curve in section_curves:
        section.AddToSection(curve, None, None)
    
    # 设置旋转轴
    builder.Axis.Point = axis_point
    builder.Axis.Direction = axis_direction
    
    builder.Limits.StartAngle.Value = start_angle
    builder.Limits.EndAngle.Value = end_angle
    
    feature = builder.CommitFeature()
    builder.Destroy()
    session.UpdateManager.DoUpdate()
    return feature
```

---

## 六、HoleFeature（孔）

```python
def create_hole(diameter=10.0, depth=20.0, 
                placement_face=None):
    """在指定面上创建简单孔"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    builder = workPart.Features.CreateHolePackageBuilder(None)
    builder.Type = NXOpen.Features.HolePackageBuilder.HoleTypes.Simple
    builder.Diameter.Value = diameter
    builder.DepthLimitOption = NXOpen.Features.HolePackageBuilder.DepthOptions.Value
    builder.DistanceTolerance.Value = depth
    
    if placement_face:
        builder.PlacementFace.Face = placement_face
    
    feature = builder.CommitFeature()
    builder.Destroy()
    session.UpdateManager.DoUpdate()
    return feature
```

---

## 七、Edge Blend（倒圆角）+ Chamfer（倒斜角）

```python
def create_edge_blend(edges, radius=5.0):
    """对指定边集创建倒圆角"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    builder = workPart.Features.CreateEdgeBlendBuilder(None)
    builder.AddChainset(edges, str(radius))
    
    feature = builder.CommitFeature()
    builder.Destroy()
    session.UpdateManager.DoUpdate()
    return feature

def create_chamfer(edges, distance1=2.0, distance2=2.0):
    """对指定边集创建倒斜角（对称）"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    builder = workPart.Features.CreateChamferBuilder(None)
    option = builder.CreateSymmetricChamferOption()
    option.Distance = distance1
    builder.AddChainset(edges, option)
    
    feature = builder.CommitFeature()
    builder.Destroy()
    session.UpdateManager.DoUpdate()
    return feature
```

---

## 八、【试改】综合练习

```python
import NXOpen

def main():
    """【试改】创建零件族：不同尺寸的块+孔"""
    session = NXOpen.Session.GetSession()
    workPart = session.Parts.Work
    
    # 🔧 试改 1：修改零件规格
    specs = [
        {"name": "base",    "l": 200, "w": 150, "h": 30, "hole_d": 12, "hole_n": 2},
        {"name": "medium",  "l": 150, "w": 100, "h": 25, "hole_d": 10, "hole_n": 3},
        {"name": "small",   "l": 100, "w": 80,  "h": 20, "hole_d": 8,  "hole_n": 2},
    ]
    
    for i, spec in enumerate(specs):
        offset = i * 250.0
        origin = NXOpen.Point3d(offset, 0.0, 0.0)
        
        # 创建长方体底座
        bb = workPart.Features.CreateBlockFeatureBuilder(None)
        bb.SetOriginAndLengths(origin,
            NXOpen.Point3d(origin.X + spec["l"], origin.Y + spec["w"], origin.Z + spec["h"]))
        bb.CommitFeature()
        bb.Destroy()
    
    session.UpdateManager.DoUpdate()

if __name__ == '__main__':
    main()
```

---

## 九、相关笔记

- [[UG二次开发 MOC]]
- [[NX Open API 总览]]
- [[NX Open 对象模型]]
- [[Python NX Open 基础模板]]
- [[表达式与参数化]]

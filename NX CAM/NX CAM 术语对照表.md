---
tags: [NX_CAM, 术语表, 参考]
created: 2026-06-01
---

# NX CAM 术语对照表

## 核心术语

| 英文 | 中文 | 说明 |
|------|------|------|
| CAM (Computer-Aided Manufacturing) | 计算机辅助制造 | 使用软件生成 CNC 加工程序的技术 |
| Operation | 工序 | NX CAM 中独立的加工动作单元，包含策略、几何、刀具、参数 |
| Toolpath | 刀轨 | 刀具在加工过程中的运动轨迹 |
| MCS (Machine Coordinate System) | [[MCS 加工坐标系|加工坐标系]] | 加工基准坐标系，刀轨输出参考系 |
| WCS (Work Coordinate System) | [[WCS 工作坐标系|工作坐标系]] | 建模辅助坐标系 |
| Part | [[几何体定义 Part Blank Check Trim#Part（零件几何体）|零件/部件]] | 加工完成后的目标形状 |
| Blank | [[几何体定义 Part Blank Check Trim#Blank（毛坯几何体）|毛坯/毛料]] | 加工前的原始工件形状 |
| IPW (In-Process Workpiece) | [[型腔铣 Cavity Mill#IPW 过程工件|过程工件]] | 上道工序加工后的残留工件形状 |
| Stock | 余量 | 在 Part 表面之外预留的待切削材料厚度 |
| Tolerance (Intol / Outol) | [[加工方法 Machining Method#Intol - Outol（内外公差）|公差（内公差/外公差）]] | 刀轨逼近曲面的允许偏差 |
| Stepover | [[切削参数 步距切深进给转速#Stepover（步距 - 行距）|步距/行距]] | 相邻刀轨之间的水平间距 |
| Depth of Cut (DOC) | [[切削参数 步距切深进给转速#Depth of Cut（切深）|切深]] | 每层切削的 Z 向深度 |
| Feed / Feed Rate | [[切削参数 步距切深进给转速#Feed Rate（进给率）|进给/进给率]] | 刀具移动速度 (mm/min) |
| Speed / Spindle Speed | [[切削参数 步距切深进给转速#Spindle Speed（主轴转速）|转速/主轴转速]] | 刀具旋转速度 (rpm) |
| Roughing | 粗加工 | 快速移除大量材料，留较大余量 |
| Finishing | 精加工 | 达到最终尺寸与表面质量，余量为零或极小 |
| Semi-Finishing | 半精加工 | 粗加工之后、精加工之前，使余量更均匀 |
| Engage | [[进退刀 Engage Retract|进刀]] | 刀具进入材料的过程 |
| Retract | [[进退刀 Engage Retract|退刀]] | 刀具退出材料的过程 |
| Non-Cutting Moves | [[进退刀 Engage Retract|非切削移动]] | 进刀/退刀/转移等非切削阶段的运动 |
| Gouge | 过切 | 刀具切入零件设计表面内部，造成不可修复的损坏 |
| Collision | 碰撞 | 刀具（含刀柄/刀夹）与工件/夹具发生意外接触 |
| Post Processor | 后处理器 | 将内部刀轨格式转换为特定机床可识别的 NC 代码的程序 |
| NC Code | NC 代码 | 由 G 代码/M 代码组成的文本文件，机床控制器直接执行 |
| CLSF (Cutter Location Source File) | 刀位源文件 | NX CAM 内部刀轨的中间格式，独立于机床，后处理前生成 |
| Scallop | 残留/残脊 | 刀具走刀后在表面留下的鱼鳞状未切削痕迹，其高度即为 Scallop Height |
| Helical Entry | 螺旋进刀 | 以螺旋轨迹进入材料，避免垂直扎刀 |
| Zig-Zag | 往复走刀 | 刀具来回切削，每行反向 |
| Plunge | 垂直下刀 | 刀具沿刀轴方向直接扎入材料 |

---

## 加工策略术语

| 英文 | 中文 | 说明 |
|------|------|------|
| Cavity Mill | [[型腔铣 Cavity Mill|型腔铣]] | 粗加工层切削策略 |
| Planar Mill | [[平面铣 Planar Mill|平面铣]] | 2.5 轴平面加工策略 |
| Z-Level Milling | [[等高轮廓铣 Z-Level Milling|等高轮廓铣]] | 陡峭区域精加工策略 |
| Fixed Contour | [[固定轴曲面轮廓铣 Fixed Contour|固定轴曲面轮廓铣]] | 自由曲面精加工策略 |
| Planar Profile | 平面轮廓铣 | 沿边界轮廓走刀的精加工策略 |
| Clearance Plane | [[MCS 加工坐标系#Z 轴方向与安全平面|安全平面]] | 工序间转移的安全高度参考面 |
| Check Geometry | [[几何体定义 Part Blank Check Trim#Check（检查几何体）|检查几何体]] | 需避让的几何元素（夹具等） |
| Trim Boundary | [[几何体定义 Part Blank Check Trim#Trim Boundaries（修剪边界）|修剪边界]] | 限制刀轨范围的边界线 |
| Drive Method | [[固定轴曲面轮廓铣 Fixed Contour#驱动方法表格|驱动方法]] | 固定轴曲面铣中定义刀轨投影源的方式 |
| Flow Cut | 清根驱动 | 沿零件根部走刀去除残留的驱动方法 |
| Area Milling | 区域铣削驱动 | 自动识别加工区域的驱动方法 |
| Surface Area | 曲面区域驱动 | 沿曲面 UV 方向分布刀轨的驱动方法 |
| IPW | 过程工件 | 上道工序加工后的残留形状，用作下道工序毛坯 |
| Tool Holder | 刀柄 | 刀具夹持部分 |
| Fixture Offset | 夹具偏置 | MCS 映射到机床 G54~G59 的寄存器编号 |
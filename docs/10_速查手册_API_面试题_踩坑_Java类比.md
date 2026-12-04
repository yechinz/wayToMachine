# 10 · 速查手册：API / 面试题 / 踩坑 / Java 类比

> 用途：全程随手查、面试前突击、现场排错。来源：`../path/机器视觉学习路线图.md` `§4.2`（`:334-357`）、`§6`（`:636-725`）、`§7`（`:729-796`）、`§8`（`:813-838`）。  
> 配套：[`00 总览`](./00_学习手册总览_路线与使用方法.md) · [`01 ToDoList`](./01_ToDoList拆解_48周动手任务清单.md) · [`02 ToStudyList`](./02_ToStudyList拆解_知识体系与自测清单.md) · 手册 `03`–`09`。



---

> **怎么读本手册（30 秒）**
>
> - **它是什么**：随手查 / 面试前突击 / 现场排错的速查表，**不是用来背的，也不是教材**。按 §0 的状态表直接跳到对应节，不要顺读。
> - **代号与行号**：`S-xx` / `T-xx` / `W` / `P0–P2` / `P1–P7` 见 [`02` §1 代号词典](./02_ToStudyList拆解_知识体系与自测清单.md)；全库 `:nnn` 一律指 `../path/机器视觉学习路线图.md` 的行号， **看不懂可跳过**。
> - **版本口径**：本手册 API 以本机 `cv2.__doc__` 为准；4.x 旧教程里的 contrib / 返回值说法按 `12` 号手册当兼容性阅读处理。

## 0. 一页纸使用说明

| 你现在的状态      | 翻到                    |
| ----------- | --------------------- |
| 写代码忘了函数签名   | §1 API 速查 + §1.9 最小脚本 |
| 报错看不懂       | §7 排错速查               |
| 面试前一晚       | §3 二十题标准回答 + §5 公式    |
| 参数怎么调都不对    | §2 二十个坑（多半是打光/标定问题）   |
| Java 思维转不过来 | §4 对照表                |
| 忘了这周该做什么    | 回 `01` 号清单对应周         |

---

## 1. OpenCV API 速查（按工业使用频率，`:336-352`）

| 模块  | 函数                                                            | 关键参数 / 易错点                                                                        |
| --- | ------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| 基础  | `imread/imwrite/imshow`                                       | BGR；中文路径用 `imencode/imdecode`；`imshow` 必须配 `waitKey`                              |
| 色彩  | `cvtColor`                                                    | `COLOR_BGR2GRAY` / `BGR2HSV` / `BGR2LAB`；matplotlib 显示要转 RGB                      |
| 通道  | `split/merge`、ROI 切片                                          | 切片是**视图**，要独立就 `.copy()`                                                          |
| 阈值  | `threshold`                                                   | 加 `THRESH_OTSU` 自动求阈值；暗目标用 `THRESH_BINARY_INV`                                    |
| 阈值  | `adaptiveThreshold`                                           | `blockSize` 必须奇数；光照不均首选                                                           |
| 颜色  | `inRange`                                                     | HSV 的 H 范围 0–179；红色需两段合并                                                          |
| 形态学 | `getStructuringElement` + `morphologyEx`                      | 核尺寸 ≈ 目标短边；开去噪、闭连线、顶帽提亮、黑帽提暗                                                      |
| 滤波  | `GaussianBlur` / `medianBlur` / `bilateralFilter`             | 核必须奇数；椒盐→中值、高斯→高斯、保边→双边（慢）                                                        |
| 边缘  | `Sobel` / `Canny` / `Laplacian`                               | Canny 前先高斯；双阈值比例 2:1~3:1                                                          |
| 轮廓  | `findContours`                                                | **统一写 `[-2]` 兼容 3.x/4.x/5.x**；`RETR_EXTERNAL` 只取外圈，`RETR_TREE` 保层级                |
| 轮廓  | `contourArea/arcLength/approxPolyDP/minAreaRect/boundingRect` | `minAreaRect` 角度随版本变化，用 `boxPoints` 自己算                                           |
| 连通域 | `connectedComponentsWithStats`                                | `stats[i]` = `[x,y,w,h,area]`；索引 0 是背景                                            |
| 几何  | `warpAffine/warpPerspective/getRotationMatrix2D/warpPolar`    | 仿射 3 点、透视 4 点；`warpPolar` 拉直环形件                                                   |
| 模板  | `matchTemplate` + `minMaxLoc`                                 | `TM_CCOEFF_NORMED` 取最大值；`TM_SQDIFF*` 取最小值                                         |
| 特征  | `ORB_create/SIFT_create/BFMatcher/findHomography`             | 5.0 主包自带 SIFT（旧教程「需 contrib」已过时，见 `12` §3）；`findHomography(..., cv2.RANSAC, 3.0)` |
| 标定  | `findChessboardCorners/cornerSubPix/calibrateCamera`          | 15–30 张不同姿态；RMS < 0.5px                                                           |
| 校正  | `initUndistortRectifyMap` + `remap`                           | 实时视频预生成映射表，别每帧 `undistort`                                                        |
| 拟合  | `fitLine/fitEllipse/HoughLinesP/HoughCircles`                 | `fitEllipse` 至少 5 点；`DIST_HUBER` 抗离群                                              |
| 坐标  | `estimateAffine2D` / `transform`                              | 九点标定；看最大残差 < 0.1mm                                                                |
| 视频  | `VideoCapture/VideoWriter`                                    | FPS 与算法 FPS 解耦；`Queue(maxsize=1)` 丢旧帧                                             |
| DNN | `dnn.readNetFromONNX` / `blobFromImage`                       | NCHW + RGB + 归一化，三样对齐                                                             |
| 其他  | `LUT/equalizeHist/dft`                                        | LUT 代替逐像素循环；dft 陷波去周期纹理                                                           |

### 1.9 最小可运行脚本（复制即用）

```python
# cheat_sheet.py —— 12 行串起最常用的链路
import cv2
import numpy as np

img = np.full((240, 320, 3), 190, np.uint8)
cv2.circle(img, (160, 120), 30, 40, -1)                    # 暗"缺陷"
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
_, bw = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
bw = cv2.morphologyEx(bw, cv2.MORPH_OPEN, k)
n, labels, stats, cents = cv2.connectedComponentsWithStats(bw, 8)
cnts = cv2.findContours(bw, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[-2]
edges = cv2.Canny(blur, 50, 150)
print("连通域:", n - 1, "轮廓:", len(cnts),
      "最大面积:", int(stats[1:, cv2.CC_STAT_AREA].max()) if n > 1 else 0,
      "边缘像素:", int((edges > 0).sum()))
```

**提速三件套（`:354-357`）**：① ROI 只处理关心区域；② 降采样粗定位再回原图精定位；③ `LUT` / `cv2.setNumThreads()` / 多进程。

---

## 2. 二十个坑：一页纸（`:729-796`）

### 认知类（1–8）

| # | 坑              | 对策                    |
| - | -------------- | --------------------- |
| 1 | 只看不写，收藏夹吃灰     | 每周有可运行产出，否则=没学        |
| 2 | 用"完美网图"练手      | 从第一天起用自己拍的图           |
| 3 | 迷信 DL、瞧不起传统    | 传统 1ms、可解释、免样本；能传统就传统 |
| 4 | 跳过打光直接调算法      | 先 2 小时调光，胜过 2 天调参     |
| 5 | 不做标定就谈精度       | 精度必须带标定 + GR\&R       |
| 6 | 炫技忽视节拍 CT      | 先满足 100ms，再谈精度        |
| 7 | 只看漏检率          | 过杀高会被工人关掉             |
| 8 | 以为 OpenCV = 视觉 | 值钱的是选型、评估、现场、成本       |

### 技术类（9–16）

| #  | 坑         | 对策                          |
| -- | --------- | --------------------------- |
| 9  | 不学 C#     | 项目 P7 必做，70% 现场软件是 C#       |
| 10 | 不学 C++    | 看懂、能改、能调用即可                 |
| 11 | 忽视光学/机械基础 | 景深、畸变、远心、安装刚度               |
| 12 | 不做工程化     | 参数外置、日志、异常、配置               |
| 13 | 不积累样本库    | 每项目存图、按类整理                  |
| 14 | 不做性能优化    | numpy 向量化 / ROI / 降采样 / 多进程 |
| 15 | 不用版本管理    | 调参前先 commit，写清"改了什么、为什么"    |
| 16 | 不写文档      | 每项目一页纸：目标/方案/参数/结果/坑        |

### 职业类（17–20）

| #  | 坑            | 对策          |
| -- | ------------ | ----------- |
| 17 | 不问"为什么"      | 每个参数都要能解释   |
| 18 | 不与工艺/电气/机械沟通 | 视觉是系统的一部分   |
| 19 | 盲目报班         | 先自学 3 个月    |
| 20 | 不关注行业        | 选 1–2 个行业深耕 |

---

## 3. 二十道高频面试题：标准回答要点（`:815-836`）

> 每题控制在 2 分钟内；**先给结论，再补一个数字或场景**。

| #  | 问题                        | 回答要点                                               |
| -- | ------------------------- | -------------------------------------------------- |
| 1  | 工业视觉有哪几类任务                | 定位 `(x,y,θ)`、测量 mm、检测 OK/NG、识别 字符串/类别              |
| 2  | 怎么按精度选相机                  | `mm/px = FOV/像素数`；稳定精度取 3–5 像素；反推所需分辨率             |
| 3  | 镜头焦距怎么算                   | `f = WD × 靶面 / FOV`，选接近的标准焦距；例题 300×7.2/100≈21.6mm |
| 4  | 景深受什么影响                   | 光圈 F 数、放大倍率、允许弥散圆；**倍率越大景深越浅**                     |
| 5  | 远心镜头作用                    | 无透视误差、畸变极小，尺寸测量首选；贵、需精密支架                          |
| 6  | 全局 vs 卷帘快门                | 卷帘逐行曝光，运动物体果冻变形；飞拍必须全局快门                           |
| 7  | 什么时候用背光                   | 轮廓尺寸、缺料、孔位；黑白分明、边缘最锐利                              |
| 8  | 同轴光解决什么                   | 镜面/金属/玻璃反光，让表面划痕与细节可见                              |
| 9  | 偏振片怎么用                    | 镜头前 + 光源前各一片，消塑料/玻璃反光                              |
| 10 | 相机标定原理                    | 张正友：多姿态棋盘格 → 求内参 K + 畸变系数；重投影误差评价                  |
| 11 | 重投影误差合格线                  | **< 0.5 px**；> 1 px 多半是标定板不平、图像模糊、姿态不够             |
| 12 | 九点标定原理与误差                 | 9 组对应点求 2×3 仿射；误差来自畸变、点位分布、机械重复定位、Z 高度变化           |
| 13 | eye-in-hand / eye-to-hand | 相机装末端（求相机↔法兰）/ 固定机架（求相机↔基座）；`calibrateHandEye`     |
| 14 | 亚像素怎么实现                   | 灰度插值/矩/`cornerSubPix`；或沿法线找梯度极值 + 抛物线插值            |
| 15 | 模板匹配原理与局限                 | NCC 归一化互相关；怕旋转、缩放、光照、遮挡；替代：特征点单应性 / 形状匹配           |
| 16 | Canny 五步                  | 高斯去噪 → 梯度幅值方向 → NMS → 双阈值 → 滞后连接                   |
| 17 | Otsu 原理                   | 遍历阈值，最大化类间方差 `w0·w1·(μ0−μ1)²`；双峰直方图最有效             |
| 18 | 开/闭运算作用                   | 开=先腐后膨去亮噪点；闭=先膨后腐连断线填孔                             |
| 19 | 传统缺陷检测方法                  | Blob、黄金模板差分、顶帽/黑帽、频域陷波、光度立体、颜色统计                   |
| 20 | 过杀率与漏检率权衡                 | 此消彼长；产线更怕漏检（客诉召回），但过杀高会被弃用；**阈值是商务问题，写进验收标准**      |

**加分题（`:838`）速记**：

- YOLO loss ≈ 分类损失 + 框回归（CIoU 完整交并比损失 / DFL 分布焦点损失）+ 置信度；anchor-free（无锚框）直接预测中心/边界偏移，省掉锚框超参。
- PatchCore 只用良品：建正常特征记忆库，推理看最近邻距离，因为 NG 样本稀少且形态不可枚举。
- ONNX 部署流程：训练 → 导出（固定/动态 batch、opset）→ ORT/OpenVINO/TensorRT → NCHW/RGB/归一化对齐 → 计时验收。
- 节拍优化顺序：ROI → 降采样 → LUT/向量化 → 多线程 → 硬件。
- 防呆：校验规则（格式/日期/MES 比对）、心跳超时判 NG、参数版本可回退。

---

## 4. Java → Python / C# 对照速查

| Java 习惯                              | Python / OpenCV                                | C# / OpenCvSharp                |
| ------------------------------------ | ---------------------------------------------- | ------------------------------- |
| `BufferedImage.getRGB(x,y)`          | `img[y, x]`（**先行后列**）                          | `Mat.At<Vec3b>(y, x)`           |
| `byte[]` 溢出回绕                        | `uint8` 回绕；`cv2.add` 饱和                        | `byte` 溢出回绕，需 `checked` 或 clamp |
| `Arrays.copyOfRange`                 | `arr[y1:y2, x1:x2].copy()`                     | `new Mat(mat, rect)` 注意释放       |
| `List<Handler>` + 策略模式               | `Pipeline` + `Detector` 插件（见 `09` §1.2）        | `List<IDetector>`               |
| `@ConfigurationProperties` / profile | `configs/*.yaml` + `load_cfg()`                | `appsettings.json`              |
| 订单状态枚举 + 迁移表                         | `Enum` + `TRANSITIONS` 显式表（见 `09` §2）          | 同左，`switch` 表达式                 |
| `CompletableFuture` / 线程池            | `threading.Thread` + `queue.Queue`             | `Task` / `Channel<T>`           |
| Hystrix / Sentinel 超时熔断              | `socket.settimeout` + 重连 + 超时判 NG              | `CancellationTokenSource`       |
| 审计日志 + 附件表                           | SQLite `inspection` 表 + NG 图路径                 | EF Core + 文件表                   |
| `try/finally` 释放连接                   | `with` / `try...finally`                       | **`using` 释放 Mat，否则内存泄漏**       |
| 单元测试 + 固定夹具                          | `tests/run_regression.py` + `data/regression/` | xUnit + 固定图片集                   |

> 集合/流对照：`list` ≈ `ArrayList`；`dict` ≈ `HashMap`；`np.ndarray` 向量化 ≈ `IntStream` 但**在 C 层批量执行**；生成器 ≈ `Stream` 惰性求值。  
> 类型差异：Python 动态类型，靠 `shape/dtype` 自检；C# 泛型 `DenseTensor<float>` 形状必须和 ONNX 输入完全一致。

---

## 5. 公式速查（`:268-292`、`:324-328`、`:381-389`、`:450-453`）

```
镜头选型   f = WD × 靶面 / FOV
           β = 靶面 / FOV
           单像素精度 = FOV宽 / 水平像素数
           稳定测量精度 ≈ 3~5 像素 × 单像素精度
景深       DOF ≈ 2 · N · c · (1+β) / β²      (c ≈ 2×像元尺寸)
曝光上限   t ≤ 允许模糊量 / 运动速度        例 0.1mm / 200mm/s = 0.5ms
测量链路   图像 → 畸变校正 → 亚像素边缘 → 拟合 → 像素距离 × 像素当量 → mm
Otsu       σ²_between(t) = w0·w1·(μ0−μ1)²
九点标定   [X Y]ᵀ = M · [u v 1]ᵀ            M 为 2×3 仿射，残差 < 0.1mm
标定质量   重投影误差 < 0.5 px
漏检率     Escape  = FN / (TP+FN)            不良品被判 OK
过杀率     Overkill= FP / (FP+TN)            良品被判 NG
GR&R       同一工件测 30 次，标准差 ≤ 公差带 10%
工业指标   召回 > 99%，过杀 < 1%（以客户验收标准为准）
```

---

## 6. 命令速查

```bash
# 环境
conda activate industrial_vision
python -c "import cv2,numpy; print(cv2.__version__, numpy.__version__)"
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple opencv-python==5.0.0.93 PySide6 pyyaml

# 训练 / 导出（无 GPU 用小配置）
pip install ultralytics onnxruntime anomalib
python src/algo/dl/yolo_demo.py
python src/algo/dl/export_infer.py

# 回归 / 压测
python tests/run_regression.py
python tests/stress_8h.py --seconds 60        # 先跑 60 秒，再跑 8 小时

# 参数版本（调参前必做）
git add -A && git commit -m "P3: min_area 50->80，因低角度打光后噪点变大"
```

---

## 7. 排错速查（报错 → 原因 → 处置）

| 现象 / 报错                                                       | 最可能原因                                              | 处置                                                                                                          |
| ------------------------------------------------------------- | -------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `!_src.empty() in function 'cvtColor'`                        | `imread` 返回 None（路径/中文/格式）                         | 用 `imdecode(np.fromfile(...))`，见 `03` §3.4                                                                  |
| `AttributeError: module 'cv2' has no attribute 'SIFT_create'` | **5.0 主包自带 SIFT**；出现该报错多为装了 `headless` / 旧版包，或多包共存 | 先 `pip list` 确认只装一个 opencv 包且版本 5.0.0.93，再 `print(cv2.__file__)` 看实际导入路径；旧教程「重装 contrib」在 5.0 已不适用（`12` §3） |
| `findContours` 解包报错                                           | 3.x/4.x/5.x 返回值数量不同                                | 统一 `cv2.findContours(...)[-2]`                                                                              |
| `adaptiveThreshold` 断言失败                                      | `blockSize` 为偶数或 ≤1                                | 取奇数 ≥3                                                                                                      |
| 阈值后一片白/一片黑                                                    | 阈值方向反了 / 光照不均                                      | 换 `_INV`；改自适应阈值；**先查打光**                                                                                    |
| 检测框到处都是                                                       | 差分前没对齐 / 开运算没做                                     | 特征对齐 + 形态学去噪                                                                                                |
| 测量值整体偏 2%                                                     | 像素当量用理论值                                           | 标准件实测（`06` §4）                                                                                              |
| 视野边缘误差大                                                       | 未畸变校正 / 标定板只拍中心                                    | 覆盖全视野重标 + `remap`                                                                                           |
| C# 与 Python 推理结果不一致                                           | NCHW / RGB / 归一化三样没对齐                              | 逐项对照（`08` §6.2）                                                                                             |
| 运行几小时后内存上涨                                                    | `Mat` 未释放 / 队列积压 / 日志无限存图                          | `using`、`Queue(maxsize=1)`、日志轮转                                                                             |
| 界面假死、掉线不恢复                                                    | 用 `sleep` 等 PLC 信号                                 | 状态机 + 超时 + 重连（`09` §2）                                                                                      |
| 算法 2 秒、节拍要求 100ms                                             | 逐像素循环 / 全图处理                                       | ROI → 降采样 → LUT → 多线程                                                                                       |

---

## 8. 回到执行

| 想做的事         | 打开                                                                                                                                                                                                                                                                         |
| ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 看这周该勾哪些任务    | [`01 ToDoList 拆解`](./01_ToDoList拆解_48周动手任务清单.md)                                                                                                                                                                                                                           |
| 给知识点打分、找薄弱项  | [`02 ToStudyList 拆解`](./02_ToStudyList拆解_知识体系与自测清单.md)                                                                                                                                                                                                                     |
| 按周系统学习       | [`03`](./03_学习手册_阶段0_环境与工具链.md) → [`04`](./04_学习手册_阶段1上_像素阈值滤波形态学.md) → [`05`](./05_学习手册_阶段1中_边缘轮廓模板匹配与特征.md) → [`06`](./06_学习手册_阶段1下_标定几何变换与尺寸测量P2.md) → [`07`](./07_学习手册_阶段2_成像打光缺陷检测与定位识别.md) → [`08`](./08_学习手册_阶段3_深度学习与部署.md) → [`09`](./09_学习手册_阶段4_系统集成与完整视觉软件.md) |
| 周复盘 / 季度回顾模板 | [`00 总览 §8`](./00_学习手册总览_路线与使用方法.md)                                                                                                                                                                                                                                       |

> 最后一条：**这本速查手册不是用来背的，是用来"卡住时 30 秒内定位问题"的。** 真正的掌握来自 `01` 号清单里那些被勾掉的 `[x]`。

---

## 9. Q\&A 补充 · `cap.read()` 的 `ret` 是什么（Q07 / 2026-11-12）

> **为什么放在末尾**：本节按 `13` 号 Q\&A 规则追加。不插进 §1 API 速查表，是为了不挤偏本手册已有的行号引用（`docs/10:34/220` 等）。  
> **路径约定（重要）**：本节形如 `videoio.hpp:1025`、`cap.cpp:551` 的行号，指的是 **本地源码仓库** `E:/Proj/pythonProject/opencv-5.x`，不是路线图行号；全库裸 `:nnn` 才指 `../path/机器视觉学习路线图.md`。  
> **实测环境**：conda `industrial_vision` → `opencv-python 5.0.0.93` / Python 3.11.17 / NumPy 2.4.6，无摄像头，用 `VideoWriter` 合成的临时 AVI 做可复现实验。


### 9.1 结论先行（30 秒）

`ret` 是 **return value** 的缩写，一个 `bool`。`cap.read()` 一次返回 **两个值**：

| 位置 | 习惯命名 | 类型 | 含义 |
|---|---|---|---|
| 第 1 个 | `ret` / `ok` / `success` | `bool` | 本次**是否真的拿到一帧非空图像** |
| 第 2 个 | `frame` | `np.ndarray` 或 `None` | 这一帧的 BGR 像素数组，形状 `(H, W, 3)`，`uint8` |

`ret, frame = cap.read()` 不是 OpenCV 专有语法，就是 **Python 的元组解包**：`read()` 返回 `(retval, image)`，证据是 `cv2.VideoCapture.read.__doc__` 首行 `read([, image]) -> retval, image`。

**一句话作用**：`ret` 是「这一帧能不能用」的开关。不检查它，视频读完或相机掉线的那一刻，程序就会把 `None` 传给 `cv2.cvtColor` 直接崩溃。

### 9.2 三个作用：为什么每个循环都要写 `if not ret: break`

| # | 场景 | `ret` 在管什么 | 不检查会怎样 |
|---|---|---|---|
| 1 | 视频文件读到末尾（EOF） | 循环的正常终止条件 | 无限循环处理 `None`，或抛出 `-215` 断言错误 |
| 2 | 工业相机断线 / 瞬时坏帧 | 采集链路的健康信号 | 缺陷检测静默跑空帧，可能漏检、误发 OK 信号给 PLC |
| 3 | 设备根本没打开 | 兜底：仍返回 `(False, None)`，**不抛异常** | 以为在采集，实际一帧没拿到，排查半天 |

官方标准写法见本地 `../path`：先 `isOpened()`，再 `ret, frame = cap.read()`，紧跟 `if not ret: break`，之后才做 `cvtColor` / `imshow`。

### 9.3 底层原理：`ret` 判的其实不是 `grab()` 成功

头文件注释（`videoio.hpp:1014-1025`）说得很直白：`read()` = `grab()` + `retrieve()` 的组合；返回 `false` 的两种典型原因是**相机已断开**或**文件里没有更多帧**，此时返回空图像。

关键在实现（`cap.cpp:551-561`）：

```cpp
bool VideoCapture::read(OutputArray image)
{
    CV_INSTRUMENT_REGION();
    if (grab())
    {
        retrieve(image);      // 注意：retrieve() 的返回值被丢弃了
    } else {
        image.release();
    }
    return !image.empty();    // ← ret 的真实来源
}
```

**推导一步一步来**：

1. `grab()` 只负责「从设备/解码器抢下一帧」，成功与否看 `cap.cpp:524-533`。
2. `retrieve()` 负责「解码并写进 `image`」，它自己也返回 `bool`（`cap.cpp:535-548`），但 `read()` **没接这个返回值**。
3. 所以 `read()` 最后返回的是 `!image.empty()` —— **判定对象是「最终图像是否非空」，不是「抓取动作是否成功」**。
4. 结论：日常把 `ret` 理解成「成功拿到一帧」没问题，但精确到源码，它是「拿到了一张非空图」。这也是多通道 / 特殊后端下可能出现 `grab=True` 却 `read=False` 的原因。

> 顺带对齐 `11` 号四层阅读法：这口井是「官网教程说 false → 头文件注释解释为什么 → 实现揭示真实判据」的典型例子，光看文档看不到第 3 步。

### 9.4 本机 5.0.0 实测（可复现）

用 `VideoWriter` 写 3 帧纯色 AVI，再连续读 6 次；另测不存在的摄像头 `VideoCapture(9999)`。

| # | 场景 | `ret` | `frame` |
|---|---|---|---|
| 1 | 读第 1–3 帧 | `True` | `ndarray(48, 64, 3)`，均值 0 / 60 / 120 |
| 2 | 第 4 次（EOF） | `False` | **`None`** |
| 3 | 继续读第 5、6 次 | `False` | `None`（不会自动重绕） |
| 4 | 设备不存在，`isOpened()=False` | `False` | `None`，**不抛异常** |
| 5 | 拿到 `frame=None` 直接 `cvtColor` | — | `error: (-215:Assertion failed) !_src.empty() in function 'cv::cvtColor'` |
| 6 | EOF 后 `cap.set(cv2.CAP_PROP_POS_FRAMES, 0)` | 返回 `True`，但下次 `read()` 仍 `False` | `None` |
| 7 | EOF 后 `cap.open(path)` 重新打开 | `True` | 正常帧 |
| 8 | `cap.setExceptionMode(True)` 后失败 | 抛 `cv2.error`（`cap.cpp:530`） | — |

**最容易踩的一条**：`ret=False` 时 Python 侧拿到的是 **`None`**，不是形状 `(0,0,3)` 的空数组、更不是全零图。因为 C++ 的空 `cv::Mat` 经绑定转换后变成 `None`。所以 `frame.shape`、`frame.copy()` 也都会 `AttributeError`。

### 9.5 两套可直接复制的写法

**A. 读视频文件 —— `False` 就是正常结束，退出即可**（对应 `01` 号 T1-24「无摄像头时读 mp4 保证可复现」）

```python
import cv2

cap = cv2.VideoCapture("data/raw/inspect.mp4")
if not cap.isOpened():                 # 先查设备/文件是否打开
    raise RuntimeError("打不开视频文件")

while True:
    ret, frame = cap.read()
    if not ret:
        break                          # EOF，正常收尾
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # ... 你的检测逻辑

cap.release()
```

**B. 工业相机 —— 一次 `False` 不等于断线，要容错 + 重连**（对应 `09` 号 §3 采集线程、W41–44 的 8 小时压测）

```python
MISS_LIMIT = 5                         # 连续失败多少帧才判掉线
miss = 0
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        miss += 1
        if miss < MISS_LIMIT:
            continue                   # 容忍偶发坏帧
        cap.release()
        cap = cv2.VideoCapture(0)      # 关键：重新 open
        if not cap.isOpened():         # seek(POS_FRAMES,0) 对相机无意义
            raise RuntimeError("相机断线，重连失败 → 通知上位机 / PLC 停机")
        miss = 0
        continue
    miss = 0
    # ... 处理 frame
```

> **顺带（Q07 附带发现）**：`09` 号 §3 `:293-296` 的 `AsyncCapture._loop` 里是 `ok, frame = self.cap.read(); if not ok: self.stopped = True; break` —— `ok` 就是 `ret`，但**一帧失败就永久停线程、且不重连**。产线相机瞬时掉帧会静默停采集，与 W41–44 的 8 小时压测要求不符，建议按上面的 B 改。已在 `09` §11 加交叉引用。

### 9.6 5.0 的另一种风格：用异常代替返回值

`videoio.hpp:1067` 有 `CV_WRAP void setExceptionMode(bool enable)`，本机实测 `cv2.VideoCapture.setExceptionMode` 可用：

```python
cap = cv2.VideoCapture(0)
cap.setExceptionMode(True)   # 之后失败不再返回 False，而是抛 cv2.error
ret, frame = cap.read()      # 失败时直接抛异常（报在 cap.cpp:530）
```

这更接近 Java 的 `try/catch` 习惯。**但本项目现有代码（`09` 号）统一用 `ret` 判断，不要两种风格混用**；想用就得整条采集链路一起改。

### 9.7 Java → Python 对照

| OpenCV Python | Java 里的对应物 | 差别 |
|---|---|---|
| `ret, frame = cap.read()` | `Optional<Mat> r = cap.read(); if (r.isPresent())` | Python 一次调用把「状态 + 数据」打包成元组返回 |
| `ret == False` | `BufferedReader.readLine() == null` | 都是「流结束」的信号，但 OpenCV 额外给个显式 bool |
| `ret` 作循环条件 | `Iterator.hasNext()` | `hasNext()` 先问再取；`read()` 是取完顺带告诉你成没成 |
| `frame is None` | 方法返回 `null` | Java 里 `null` 调方法报 NPE；Python 里传 `None` 给 cv2 报 `-215` 断言 |
| `setExceptionMode(True)` | 抛受检异常 + `try/catch` | 把错误从「返回值」挪到「控制流」 |

### 9.8 反常识 / 易错点清单

| # | 坑 | 正解 |
|---|---|---|
| 1 | 「`ret` 就是 `grab()` 的返回值」 | 错。是 `!image.empty()`，`retrieve()` 的返回值被丢掉了（`cap.cpp:551-561`） |
| 2 | 「`ret=False` 时 `frame` 是空数组或全黑图」 | 是 `None`。判断要用 `if not ret`，别用 `frame.size == 0` |
| 3 | 「打不开摄像头 `read()` 会报错」 | 不会，照样 `(False, None)`；循环前必须 `isOpened()` |
| 4 | 「EOF 后 `set(POS_FRAMES, 0)` 能重播」 | 实测返回 `True` 但读不回来，必须 `release()` + `open()` |
| 5 | 「`ret=True` 说明这帧画面没问题」 | 它只保证拿到非空图；过曝、模糊、运动拖影一律不管，那是检测算法的事 |
| 6 | 「视频文件和相机可以共用一套失败处理」 | 文件 EOF 该正常退出；相机才要容错重连，别把视频写成无限循环播放 |

### 9.9 自测题（S-27 增补，答案全在本节）

| 题 | 问什么 | 答案位置 |
|---|---|---|
| 1 | `ret` 是 `grab()` 的返回值吗？源码到底判的是什么？ | §9.3 |
| 2 | `ret=False` 时 `frame` 是什么？直接传给 `cvtColor` 报什么错？ | §9.4 |
| 3 | 视频 EOF 后想重播，`set(CAP_PROP_POS_FRAMES, 0)` 够不够？ | §9.4 / §9.5 |
| 4 | 相机掉线为什么不能一帧 `False` 就停机？ | §9.5 B |
| 5 | 视频文件与工业相机的失败处理为什么不能共用一套？ | §9.8 #6 |

**过关线**：按 `02` §1 的 1–5 分自评，**≥4 分**＝能不看文档讲清「ret 判的是非空图」「frame 是 None」「-215 断言」「重开而非 seek」四点。

**关联编号**：`S-27`（VideoCapture / 帧率 / 缓冲 / 抓图，`02` §6）、`T1-21` / `T1-24`（`01` §W6）、`W6` 视频与相机、`09` §3 采集并发与节拍优化；交叉引用见 `09` §11、`02` §16，台账见 `13` §4 Q07。


---

## 10. Q&A 补充 · `VideoWriter` / `fourcc` 写法在 4.x 与 5.x 是否一致（Q10 / 2026-11-14）

> **怎么读本节**：这是 API 语义 + 版本对照 + 踩坑卡，不用顺读。想直接抄代码去 §10.7；只想确认「旧代码能不能照跑」看 §10.1 与 §10.3。
> 全库 `:nnn` 指路线图行号；本节形如 `videoio.hpp:1152`、`gen2.py:1264` 的 `文件:行` 一律指本地 `E:\Proj\pythonProject\opencv-5.x` 仓库（**5.1-dev 源码**），不是路线图，也不是 5.0.0 wheel。

### 10.1 结论先行

**一样。这 4 行在 4.x 与 5.0.0 上可以一字不改照抄，官方迁移指南没有为 `VideoWriter` 或 `fourcc` 列出任何变更。**

```python
fourcc = cv.VideoWriter_fourcc(*'XVID')
out = cv.VideoWriter('output.avi', fourcc, 20.0, (640, 480))
```

本机 `opencv-python 5.0.0.93` 原样实测：`fourcc = 1145656920`（`0x44495658` 即小端 `b'XVID'`）、`out.isOpened() == True`、后端 `FFMPEG`、写 5 帧得到 22616 字节，回读 `(480, 640, 3)` / `FPS=20.0`。官方教程原文就是这两行（`../path`）。

但「写法一样」不等于「整段流程一样」—— §10.4 有一条真实差异会打到官方教程的上下文代码。

### 10.2 这 4 行逐行拆（含最容易误会的 `*`）

| 片段 | 是什么 | 证据 / 说明 |
|---|---|---|
| `*'XVID'` | **Python 星号解包**，把 4 字符串拆成 `'X','V','I','D'` 四个实参，与 OpenCV 无关 | `cv2.VideoWriter_fourcc.__doc__` 首行 `VideoWriter_fourcc(c1, c2, c3, c4) -> retval`；写成 `VideoWriter_fourcc('X','V','I','D')` 完全等价（实测同为 1145656920） |
| `VideoWriter_fourcc` | FourCC（4 字符编码器标识）拼成一个 `int` | `videoio.hpp:1268` 的 `CV_WRAP static int fourcc(char c1, char c2, char c3, char c4)`；头文件里**没有**这个全局函数（grep 0 命中），它是 Python 绑定生成的别名，见 §10.3 |
| `'output.avi'` | 输出文件名；扩展名决定容器（`.avi` / `.mp4` / `.mkv`） | `videoio.hpp:1152` 构造声明；容器与编码器要匹配，`.avi` 配 `XVID`/`MJPG`，`.mp4` 常配 `mp4v` |
| `20.0` | **声明的播放帧率**，不是采集帧率、也不是写入速度 | 实测写 5 帧 → `CAP_PROP_FPS=20.0`、帧数 5、时长 0.25 秒，与实际耗时无关 |
| `(640, 480)` | `frameSize`，顺序是 **(宽, 高)** | 与 NumPy `shape` 的 `(高, 宽)` 相反，同 `09` 号 Q09 的 `dsize` 坑；对应帧必须是 `(480, 640, 3)` |

### 10.3 版本对照：为什么「一样」

| 对照项 | OpenCV 4.x | OpenCV 5.x / 本机 5.0.0 | 是否影响写法 |
|---|---|---|---|
| `VideoWriter` 构造签名 | `CV_WRAP VideoWriter(const String& filename, int fourcc, double fps, Size frameSize, bool isColor = true)` 等 **5 个重载**（含 `apiPreference`、`params` 两个版本） | `videoio.hpp:1152 / 1159 / 1166 / 1171` **逐字一致的 5 个重载** | 否 |
| `fourcc` 源头 | 类内静态方法 `CV_WRAP static int fourcc(char c1, … c4)`，**无全局函数** | `videoio.hpp:1268` 同一声明，头文件里 grep `VideoWriter_fourcc` **0 命中** | 否 |
| `cv2.VideoWriter_fourcc` 全局名 | 绑定生成器导出的 `类名_静态方法名` 别名 | `gen2.py:1264` `g_name = "_".join(chain(classes, (name,)))` → `VideoWriter_fourcc`；`:1279` 注释 **"Exports static function with internal name (backward compatibility)"** | 否，但见下方「IDE 标红」 |
| 官方迁移指南 §7 Video I/O | — | **只列 1 条**：`VideoCapture::get()` 不支持属性由 `0` 改 `-1`（[#21337](https://github.com/opencv/opencv/wiki/OpenCV-4-to-5-migration)）。**全文未提 VideoWriter / fourcc** | 不在这 4 行里 |
| 关键字参数 | 支持不稳定（4.2.0 有公开报错 `TypeError: function takes exactly 2 arguments (3 given)`） | 本机实测 `cv2.VideoWriter(filename=…, fourcc=…, fps=…, frameSize=…)` **可用** | 纯增益；**跨版本代码一律用位置参数** |
| `setExceptionMode` | `VideoCapture` 有（4.x 头文件中为成员方法，非构造参数） | `videoio.hpp:1067` 同；**`VideoWriter` 没有**（实测 `hasattr(cv2.VideoWriter,'setExceptionMode') == False`） | 否 |

**反常识点 / IDE 标红的原因**：`gen2.py:1277` 会把这个全局别名加进 `typing_stubs_generator.add_ignored_function_name(g_name)`，即**主动从类型提示里删掉**。实测本机 `cv2/__init__.pyi` 里搜不到 `VideoWriter_fourcc`，但运行时 `hasattr(cv2, 'VideoWriter_fourcc') == True`。所以 PyCharm / mypy 可能给 `cv2.VideoWriter_fourcc` 画红线，运行却完全正常。

> 新项目想要「静态检查也干净」，写 `cv2.VideoWriter.fourcc(*'XVID')`（实测与全局名返回同一个 `int`，类内静态方法两边都有）。
> 但要跟 4.x / 老教程保持一致，就继续用 `cv2.VideoWriter_fourcc` —— 它是官方明确保留的向后兼容名，没被废弃。

### 10.4 唯一会打到这段流程的版本差异：`cap.get()` 返回 `-1`

官方教程在写这两行**之前**是这样拿尺寸的（`py_video_display.markdown:135-136`）：

```python
frame_width  = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
fourcc = cv.VideoWriter_fourcc(*'XVID')
out = cv.VideoWriter('output.avi', fourcc, 20.0, (frame_width, frame_height))
```

迁移指南 §7：4.x 里后端不支持的属性返回 `0`，5.0 改为 **`-1`**（因为 `0` 本身是合法值，无法区分）。本机实测 `VideoCapture(9999)` 未打开时 `FRAME_WIDTH / FRAME_HEIGHT / FPS / AUTOFOCUS / BRIGHTNESS` **全部 `-1.0`**；把 `(-1, -1)` 传给 `VideoWriter` 得到 `isOpened() == False`。

| 版本 | 相机没打开时 `frame_width` | 后果 |
|---|---|---|
| 4.x | `0` | `frameSize=(0,0)`，写入器打不开 |
| 5.0 | **`-1`** | `frameSize=(-1,-1)`，实测 `isOpened() == False` |

**结论没变（都必须先 `isOpened()`），但判断语句要改**：官方建议用 `if val < 0:` 而不是 `== -1`，为将来更多特殊负值留余地。更稳的做法是**别用 `cap.get()` 推尺寸，直接从第一帧 `frame.shape` 取**（见 §10.7），这样既能避开 `-1`，也能避开相机上报分辨率与实际帧不一致。

### 10.5 本机 5.0.0 实测记录

| # | 实验 | 结果 |
|---|---|---|
| 1 | 用户原样 4 行 | `isOpened=True`、后端 `FFMPEG`、写 5 帧 22616 B、回读 `(480,640,3)` / `FPS=20.0` |
| 2 | `cv2.VideoWriter.fourcc(*'XVID')` vs 全局名 | 都是 `1145656920`，`==` 成立 |
| 3 | `cv2.VideoWriter_fourcc.__doc__` 首行 | `VideoWriter_fourcc(c1, c2, c3, c4) -> retval` |
| 4 | 命名参数构造 | OK，`isOpened=True` |
| 5 | `cv2.VideoWriter.open.__doc__` 首行 | `open(filename, fourcc, fps, frameSize[, isColor]) -> retval` |
| 6 | `cap.get()` 未打开设备 | 5 个属性全部 `-1.0` |
| 7 | `VideoWriter.get(FRAME_WIDTH / AUTOFOCUS)` | 均 `-1.0` |
| 8 | `frameSize=(-1,-1)` | `isOpened() == False` |
| 9 | 回读 `CAP_PROP_FOURCC` | `b'FMP4'`（**不是** `b'XVID'`）——fourcc 只是「请求」，实际编码器由 FFMPEG 后端决定 |
| 10 | 写 5 帧 @ `fps=20.0` | 帧数 5、时长 0.25 秒，与实际写入耗时无关 |
| 11 | `isColor=False` + 灰度帧 | 写入成功；回读仍是 `(480,640,3)`，解码器统一给 BGR |
| 12 | `VideoWriter` 有 `setExceptionMode` 吗 | `False`（只有 `VideoCapture` 有，`videoio.hpp:1067`） |

> 顺带纠正教程的过时信息：`py_video_display.markdown:119-122` 说 Windows 上只有 `DIVX` 可用。本机 5.0 wheel 自带 FFMPEG，**`XVID` 在 Windows 实测可用**；但回读编码变成 `FMP4`，说明后端做了映射。codec 可用性取决于 wheel 编译时带的后端，永远以 `out.isOpened()` 为准。

### 10.6 最大的坑：`write()` 的返回值不可信，失败是静默的

`cv2.VideoWriter.write.__doc__` 写 `write(image) -> retval`，本机实测它确实返回 `bool`——**但它对错误输入一律返回 `True`**：

| 传给 `out.write()` 的帧 | 实测 `write()` 返回 | 实际结果 |
|---|---|---|
| `(480,640,3)` 彩色（匹配） | `True` | 正常写入 |
| `(240,320,3)` 尺寸不匹配 | **`True`** | stderr 打 `FFmpeg: Failed to write frame`，**静默丢帧** |
| `(480,640)` 灰度（`isColor` 默认 True） | **`True`** | stderr 打 `expected 3 channels but got 1`，**静默丢帧** |
| `None`（接 `10` §9 的 Q07） | **`True`** | stderr 打 WARN，**静默丢帧** |

写 8 次（5 次合法 + 3 次非法）→ 回读只有 **5 帧**。官方教程 `:129` 的 note 只说 "frame writing will fail"，但 Python 层**不抛异常、返回值也不报错**，只有 stderr 一行 WARN。而 `VideoWriter` 又没有 `setExceptionMode`，所以没有任何官方开关能把它改成抛异常。

因此录制循环必须自己兜住三件事：① `out.isOpened()`；② 每帧 `if not ret: break`（Q07）；③ `frame.shape[:2] == (h, w)` 且通道数为 3（或建 writer 时 `isColor=False`）。这和读侧的 `ret` 正好相反：**读有 `ret` 可用，写没有可信的 `ret`**。

### 10.7 可直接复制的录制模板（4.x / 5.x 通用）

```python
import cv2

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("相机没打开")

# 关键：从真实帧推尺寸，不用 cap.get()（5.0 未打开/不支持时返回 -1）
ok, first = cap.read()
if not ok:
    cap.release()
    raise RuntimeError("第一帧就没拿到")
h, w = first.shape[:2]
size = (w, h)                      # frameSize 是 (宽, 高)，与 shape 相反

fourcc = cv2.VideoWriter_fourcc(*'XVID')       # 或 cv2.VideoWriter.fourcc(*'XVID')
out = cv2.VideoWriter('output.avi', fourcc, 20.0, size)
if not out.isOpened():             # codec/容器不匹配时这里是 False
    cap.release()
    raise RuntimeError("VideoWriter 打不开：换 codec 或改扩展名，如 MJPG + .avi")

def write_checked(frame):
    if frame is None or frame.shape[:2] != (h, w) or frame.ndim != 3:
        return False               # 自己校验，别信 write() 的返回值
    out.write(frame)
    return True

write_checked(first)
while True:
    ret, frame = cap.read()
    if not ret:                    # Q07：EOF / 断线，先判再处理
        break
    write_checked(frame)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
out.release()                      # 不 release 文件可能没写完、打不开
cv2.destroyAllWindows()
```

**接 Q09 的联动**：若先把 frame 长宽各缩一半（`(w//2, h//2)`），`frameSize` **必须同步改成缩小后的尺寸**，否则本节 §10.6 的静默丢帧会全部触发。实测 `frameSize=(320,240)` + 半尺寸帧 → 回读 `(240,320,3)` 正常；保持 `(640,480)` 则一帧都写不进。

### 10.8 Java / C# 类比

| OpenCV-Python | Java 类比 | 要点 |
|---|---|---|
| `VideoWriter_fourcc(*'XVID')` | 文件头 magic number，如 `0xCAFEBABE`；或 `ByteBuffer.putInt()` 拼 4 字节 | 只是个 `int` 标识，不是编码器对象；真正编码由后端（FFMPEG/MSMF）做 |
| `cv2.VideoWriter(...)` | `new BufferedOutputStream(new FileOutputStream(...))` 外面再包一层编码器 | 构造成功 ≠ 可用，必须查 `isOpened()` |
| `out.write(frame)` | `stream.write(bytes)` | 有缓冲、只写内存不保证落盘；错误帧被 WARN 后丢弃 |
| `out.release()` | `flush()` + `close()` | 不调用尾部帧/索引可能没写全，文件打不开 |
| `fps=20.0` | 视频文件头里的元数据字段 | 决定播放速度，不决定你写多快 |
| `cv2.VideoWriter.fourcc` vs `cv2.VideoWriter_fourcc` | `ClassName.staticMethod()` vs 为兼容旧代码留的顶层工具方法 | 官方推荐前者，类型提示里只留前者 |

### 10.9 易错点清单

1. **`frameSize` 是 (宽, 高)**，与 `frame.shape` 的 (高, 宽) 相反；写反不报错，只静默丢帧（§10.6）。
2. **别用 `cap.get()` 推尺寸**：5.0 不支持时返回 `-1`，且相机上报分辨率可能与实际帧不符；从第一帧 `shape` 取（§10.4）。
3. **必须查 `out.isOpened()`**：codec 在当前后端不可用时返回 False，之后 `write()` 全是无声丢弃。
4. **`write()` 返回值不可信**：尺寸错/灰度/`None` 全返回 `True`，只有 stderr WARN；自己校验 shape 与通道数。
5. **灰度要 `isColor=False`**，且回读仍会是 3 通道 BGR，别指望用 AVI 保存单通道原始数据。
6. **fourcc 只是请求**：实测写 `XVID` 回读 `FMP4`；`mp4v` + `.mp4`、`MJPG` + `.avi` 兼容性更稳（`01` 号 T1-23 就要求记录这个兼容性问题）。
7. **`fps` 是播放速率**：写 5 帧 @20fps 就是 0.25 秒视频；工业录制要按真实节拍对齐需另做丢帧/补帧（S-27）。
8. **必须 `release()`**：析构虽会调用，但长驻采集线程里不显式 release 会拿到不完整文件（`09` §3 采集线程同隐患）。
9. **版本口径**：本节 `文件:行` 指本地 5.1-dev 源码；5.0.0 wheel 报错里的 `cap_ffmpeg.cpp:219` 行号不能与源码混用。

### 10.10 自测题（答案出处 + 过关线）

| # | 题目 | 答案出处 | 答到什么算过 |
|---|---|---|---|
| 1 | `*'XVID'` 里的 `*` 是 OpenCV 语法吗？fourcc 返回什么类型？ | §10.2 | 答「Python 解包」+「`int`」+「4 字符小端拼成」 |
| 2 | `cv2.VideoWriter_fourcc` 在头文件里存在吗？为什么 IDE 可能标红？ | §10.3 | 答「头文件只有 `VideoWriter::fourcc`」+「绑定生成的向后兼容别名、被从 `.pyi` 移除」 |
| 3 | 4.x 与 5.0 的 `VideoWriter` 写法一样吗？官方迁移指南 §7 改了什么？ | §10.1 / §10.3 / §10.4 | 答「这 4 行一样」+「只改 `cap.get()` 不支持属性 0 → -1」 |
| 4 | `out.write(尺寸错的帧)` 会抛异常吗？返回 `False` 吗？怎么发现？ | §10.6 | 答「都不；返回 True、只打 stderr WARN、静默丢帧」+「自己校验 shape」 |
| 5 | 把 frame 缩一半后直接写原 `frameSize` 会怎样？ | §10.7 / `04` §10 | 答「同步改成 `(w//2,h//2)`，否则一帧写不进」 |

**过关线**：按 `02` §1 的 1–5 分自评，**≥4 分**＝能不看文档讲清「4 行写法一致」「`frameSize` 宽在前」「`get()` 变 -1」「`write()` 返回值不可信」四点。

**关联编号**：`S-27`（VideoCapture / VideoWriter / 帧率，`02` §6）、`T1-23`（`01` §W6，记录 mp4v 兼容性）、`W6` 视频与相机、`P2` 测量基线（缩放后不可测，见 `04` §10.6）。交叉引用：`10` §9（Q07 的 `ret`）、`04` §10（Q09 的缩放）、`12` §3 第 8 行与 §8、`02` §18、`13` §4 Q10。

## 11. Q&A 补充 · `cv.VIdeoWriter::fourcc(*'DIVX')` 为什么不对（Q12 / 2026-11-14）

> **怎么读本节**：这是「语言边界 + API 写法」排错卡，不用顺读。只想抄正确代码去 §11.1 与 §11.6；只想知道 `::` 从哪来去 §11.3；只想知道 `fourcc` 到底是什么去 §11.4。
> 全库 `:nnn` 指路线图行号；本节形如 `videoio.hpp:1268`、`gen2.py:1279` 的 `文件:行` 一律指本地 `E:\Proj\pythonProject\opencv-5.x` 仓库（**5.1-dev 源码**），不是路线图，也不是 5.0.0 wheel。
> 实测环境：conda `industrial_vision`，`opencv-python 5.0.0.93` / Python 3.11.17 / NumPy 2.4.6。签名一律以本机 `cv2.__doc__` 为准，源码只回答「为什么」。

### 11.1 结论先行

**不对，而且是 3 个独立错误叠加，不是「换一个版本就会好」。** 原句在本机逐字 `compile()`：

```
SyntaxError: invalid syntax   （offset 24，正好落在 `VIdeoWriter` 后面的 `::`）
```

正确写法（两种都对，任选其一，**4.x 与 5.x 通用**）：

```python
import cv2 as cv                                   # 或整篇统一用 cv2. 前缀

cap = cv.VideoCapture(0)
fourcc = cv.VideoWriter_fourcc(*'DIVX')           # ① 经典全局别名（老教程写法）
# 或： fourcc = cv.VideoWriter.fourcc(*'DIVX')    # ② 类内静态方法（官方推荐）
```

但**光改这一行还不够**：注释说「定义编码器并创建 VideoWriter 对象」，实际只算出了一个 `int`。必须再写 `out = cv.VideoWriter('output.avi', fourcc, 20.0, (w, h))` 才真正创建对象。完整可跑模板见 §11.6。

### 11.2 三个错误逐条拆

| # | 原句里的写法 | 实际性质 | 正确形式 | 本机实测 |
|---|---|---|---|---|
| 1 | `::` | C++ 作用域解析运算符（或 Java 方法引用），**Python 里访问成员一律用 `.`**。`::` 在 Python 只在下标切片里合法（`a[::2]`） | `cv.VideoWriter.fourcc(...)` 或 `cv.VideoWriter_fourcc(...)` | 即使把类名拼对，`cv.VideoWriter::fourcc(*'DIVX')` 仍报 `SyntaxError` offset 24；`cv::VideoWriter::fourcc(...)` 报 offset 12 |
| 2 | `VIdeoWriter` | 大小写拼错（第二个字母是大写 `I`）。**Python 区分大小写** | `VideoWriter` | `hasattr(cv, 'VIdeoWriter') = False`；访问报 `AttributeError: module 'cv2' has no attribute 'VIdeoWriter'` |
| 3 | 只有 `fourcc = ...` | 缺 `out = cv.VideoWriter(...)`；`fourcc` 只是编码标识整数，不会自己写帧 | 补第二行，并检查 `out.isOpened()` | `fourcc` 实测为 `int 1482049860`，没有 `write` 方法 |
| 4 | `cv.` 前缀 | 隐含前提 `import cv2 as cv`；只写 `import cv2` 时 `cv` 未定义 | `import cv2 as cv`，或把所有 `cv.` 改成 `cv2.` | 未定义别名时 `cv.VideoCapture(0)` 直接 `NameError`（Python 不会自动提供 `cv` 别名） |

注意错误顺序：**语法错误优先于属性错误**。所以 `::` 会先挡住，你根本看不到 `VIdeoWriter` 拼错这条 `AttributeError`——这容易让人以为「只错一处」。

### 11.3 `::` 从哪来：三语言对照

你多半是从 C++ 文档或源码里看到 `VideoWriter::fourcc` 才照搬的。本地仓库里确实全是这种写法：

- `modules/videoio/include/opencv2/videoio.hpp:1262-1267`（注释里写 `VideoWriter::fourcc`）、`:1268`（声明 `CV_WRAP static int fourcc(char c1, char c2, char c3, char c4);`）
- `modules/videoio/test/test_camera.cpp:98`：`cv::VideoWriter::fourcc('Y', '1', '6', ' ')`
- `modules/videoio/perf/perf_output.cpp:35`：`VideoWriter::fourcc('X', 'V', 'I', 'D')`

| 语义 | C++ | Java | Python |
|---|---|---|---|
| 调用类的静态方法 | `cv::VideoWriter::fourcc('D','I','V','X')` | `VideoWriter.fourcc('D','I','V','X')` | `cv.VideoWriter.fourcc('D','I','V','X')` |
| `::` 本身的含义 | 作用域解析（命名空间 / 类） | 方法引用，如 `String::valueOf` | **非法**（仅 `a[::2]` 切片语法里出现） |
| 访问对象成员 | `obj.method()` 或 `ptr->method()` | `obj.method()` | `obj.method()` |
| 顶层兼容别名 | 无 | 无（另写工具类） | 有：`cv.VideoWriter_fourcc`（绑定生成器自动导出） |

**Java 类比**：Java 的 `ClassName::staticMethod` 是「把方法当函数式接口对象传出去」，不是调用；真调用写 `ClassName.staticMethod()`。C++ 的 `::` 是「告诉编译器这个名字在哪个作用域」，也不是调用运算符。Python 里既没有作用域解析也没有方法引用的 `::`，**只有 `.`**。看到 `VideoWriter::fourcc` 就应当条件反射换成 `VideoWriter.fourcc`。

### 11.4 `fourcc` 到底是什么，`*` 能不能省

| 问题 | 结论 | 证据 |
|---|---|---|
| 返回值类型 | 一个 **`int`**，等于把 4 个字符按小端拼成 32 位整数 | 实测 `cv.VideoWriter.fourcc(*'DIVX') = 1482049860`，`hex = 0x58564944`，`int.from_bytes(b'DIVX','little')` 与之相等 |
| 是编码器对象吗 | **不是**。它只是 FourCC 编码标识，真正编码由 FFMPEG / MSMF 后端做 | `videoio.hpp:1262-1267` 注释「Concatenates 4 chars to a fourcc code」 |
| `*'DIVX'` 是什么 | **Python 星号解包**，把字符串拆成 4 个单字符实参，与 OpenCV 无关 | `(*'DIVX',)` 实测 `('D','I','V','X')`；`cv.VideoWriter_fourcc('D','I','V','X')` 返回同一个 int |
| `*` 能省吗 | **不能**。函数签名要 4 个参数 | 不写 `*` 传 `'DIVX'` → `TypeError: missing required argument 'c2'` |
| 参数个数 | 恰好 4 个单字符 | 少 1 个 → `missing required argument 'c4'`；多 1 个 → `takes at most 4 arguments (5 given)` |
| 官方签名 | `VideoWriter_fourcc(c1, c2, c3, c4) -> retval` / `fourcc(c1, c2, c3, c4) -> retval` | 本机 `cv2.VideoWriter_fourcc.__doc__`、`cv2.VideoWriter.fourcc.__doc__` 首行 |

顺带记住两个常见值：`DIVX = 1482049860`（`b'DIVX'`）、`XVID = 1145656920`（`b'XVID'`）。DIVX / XVID 只是**向后端提出请求**，本机实测写 DIVX 后回读 `CAP_PROP_FOURCC` 得到 `b'FMP4'`（FFMPEG 做了映射），所以判断能不能写只能看 `out.isOpened()`，不能看 fourcc 字符串。

### 11.5 两种正确写法的来源（接 Q10，不是版本差异）

| 写法 | 来源 | 4.x | 5.0.0 | 建议 |
|---|---|---|---|---|
| `cv.VideoWriter.fourcc` | 头文件类内静态方法 `CV_WRAP static int fourcc(...)`（`videoio.hpp:1268`），`CV_WRAP` 让绑定生成器导出成 Python 静态方法 | ✅ | ✅ | **新代码推荐**，与 C++ 文档一一对应、类型检查干净 |
| `cv.VideoWriter_fourcc` | 绑定生成器把 `类名_方法名` 拼成全局名（`gen2.py:1264` 的 `g_name`），`:1279` 注释写明「Exports static function with internal name (backward compatibility)」 | ✅ | ✅ | 跟老教程保持一致时用它，**没有被废弃** |
| 报错点 | `:1277` 又把这个全局名从类型提示里删掉，所以 5.0 wheel 的 `.pyi` 里搜不到 | — | — | IDE 可能画红线，但运行完全正常 |

本机实测 `cv.VideoWriter_fourcc(*'DIVX')`、`cv.VideoWriter.fourcc(*'DIVX')`、四字符位置参数**三者都是 `1482049860` 且 `==` 成立**。类内静态方法在 4.x 与 5.x 头文件里逐字一致，所以「用哪个」**不是版本问题**（Q10 §10.3 已证）。另外实测从实例上也能调 `out.fourcc(*'XVID')`（Python 静态方法绑定特性），值相同，但别依赖这种写法。

### 11.6 完整可跑模板（把 Q07 / Q09 / Q10 一起串起来）

```python
import cv2 as cv

cap = cv.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("相机 0 打不开：检查设备号 / 被别的程序占用 / 驱动")

ok, first = cap.read()                 # Q07：先拿第一帧
if not ok:
    raise RuntimeError("第一帧就没拿到")
h, w = first.shape[:2]                 # shape 是 (高, 宽)

fourcc = cv.VideoWriter.fourcc(*'DIVX')
out = cv.VideoWriter('output.avi', fourcc, 20.0, (w, h))   # frameSize 是 (宽, 高)
if not out.isOpened():
    raise RuntimeError("编码器与容器不匹配：试 'XVID'，或 'mp4v' 配 .mp4")

def write_checked(frame):
    # Q10：write() 对非法帧也返回 True 并静默丢帧，必须自己校验
    if frame is None or frame.shape[:2] != (h, w) or frame.ndim != 3:
        return False
    out.write(frame)
    return True

write_checked(first)                   # 别把第一帧丢了
while True:
    ret, frame = cap.read()
    if not ret:                        # Q07：ret=False 时 frame 是 None
        break
    write_checked(frame)
    if cv.waitKey(1) == ord('q'):
        break

cap.release(); out.release(); cv.destroyAllWindows()   # 不 release 文件可能打不开
```

**三个不能省的点**：① 尺寸从**第一帧 `shape`** 取，不要用 `cap.get(CAP_PROP_FRAME_WIDTH)`——5.0 在属性不支持时返回 `-1`（Q10 / 官方迁移指南 §7），实测把 `(-1,-1)` 传给 `VideoWriter` 得到 `isOpened()=False`；② `frameSize` 是 `(宽,高)`，与 `shape` 相反；③ 若按 Q09 把 frame 缩一半，`frameSize` 必须同步改成 `(w//2, h//2)`。

### 11.7 本机实测汇总（`cv2 5.0.0.93`）

| # | 检查 | 结果 |
|---|---|---|
| 1 | 用户原句 `compile()` | `SyntaxError: invalid syntax`，offset 24 |
| 2 | 类名拼对但仍带 `::` | 同样 `SyntaxError`，offset 24 |
| 3 | `cv::VideoWriter::fourcc(...)` | `SyntaxError`，offset 12 |
| 4 | `cv.VideoWriter.fourcc(*'DIVX')` / `cv.VideoWriter_fourcc(*'DIVX')` | 两条都 `compile` 通过 |
| 5 | `hasattr(cv, 'VIdeoWriter')` | `False`，访问报 `AttributeError` |
| 6 | `(*'DIVX',)` | `('D','I','V','X')`，4 个实参 |
| 7 | 全局名 / 类方法 / 位置参数 | 全部 `1482049860`，`==` 成立，类型 `int` |
| 8 | docstring 首行 | `VideoWriter_fourcc(c1, c2, c3, c4) -> retval` 与 `fourcc(c1, c2, c3, c4) -> retval` |
| 9 | 省略 `*` / 少 1 个 / 多 1 个参数 | 三条不同的 `TypeError`（见 §11.4） |
| 10 | `VideoWriter(p, DIVX, 20.0, (640,480))` | `isOpened=True`、后端 `FFMPEG`、写 5 帧得 22616 字节、回读 `(480,640,3)` / FPS 20.0 / 5 帧 / FOURCC `b'FMP4'` |
| 11 | 本机摄像头 0 | `isOpened=True`、640×480、30 FPS、`read()` 返回 `ret=True`（**机器相关，别照搬到别的工位**） |
| 12 | `frameSize=(-1,-1)` | `isOpened=False` |
| 13 | §11.6 模板端到端（合成 320×240 流模拟相机） | `frameSize=(320,240)`、写 6 帧回读 6 帧、文件 11158 字节 |
| 14 | 从实例调 `out.fourcc(*'XVID')` | 与类调用相等（`1145656920`） |

### 11.8 与前几轮的联动

| 轮次 | 本轮接住的点 | 落点 |
|---|---|---|
| Q07（`10` §9） | `ret` 先判，`ret=False` 时 `frame is None`；`None` 传给写入侧会静默丢帧 | §11.6 循环开头与 `write_checked` |
| Q09（`04` §10） | `shape` 是 (高,宽)、`dsize` / `frameSize` 是 (宽,高)；缩一半后尺寸同步 | §11.6 尺寸取值 |
| Q10（`10` §10） | 4 行写法 4.x/5.x 一致；`get()` 变 -1；`write()` 返回值不可信；`release()` | §11.5、§11.6、§11.7 |
| Q11（`03` §9） | 版本由 lock 决定，demo 开头加版本守卫；别在代码里试图「切版本」 | §11.1「不是换版本就能好」 |

### 11.9 易错点清单

1. **别把 C++ 源码里的 `VideoWriter::fourcc` 直接粘进 `.py`**；读源码用 `::`，写代码用 `.`。
2. `VideoWriter` 拼写与大小写（`VIdeoWriter` / `videoWriter` 都不行）。
3. `cv` 是别名，必须 `import cv2 as cv`；否则全篇改 `cv2.`。
4. `fourcc` 只是 `int`，**不是编码器对象**；必须再建 `VideoWriter` 并检查 `isOpened()`。
5. `*` 不能省，参数恰好 4 个单字符；写成 `'DIVX'` 会 `TypeError`。
6. DIVX / XVID 只是请求，后端会映射（本机回读 `b'FMP4'`）；教程里「Windows 只有 DIVX 可用」是老资料，一律以 `isOpened()` 为准。
7. `frameSize` 是 `(宽,高)`；从第一帧 `shape` 取，不要用 `cap.get()`（5.0 不支持时 `-1`）。
8. `write()` 返回 `True` **不代表写进去了**（Q10：尺寸错 / 灰度 / `None` 全静默丢帧），自己校验 `shape` / `ndim`。
9. 循环里先 `if not ret: break`，再处理 `frame`（Q07）。
10. 缩放后 `frameSize` 同步改（Q09）；不 `release()` 输出文件可能打不开。
11. 无 GUI 环境（headless）里 `waitKey` / `imshow` 会失败，纯录制脚本可去掉这两行。
12. 版本守卫与产物名带版本号（Q11），别因为「这行报错」就去换 4.x——它是语法错误，不是版本差异。

### 11.10 自测题（5 道）

| # | 题目 | 答案出处 | 答到什么算过 |
|---|---|---|---|
| 1 | `cv.VideoWriter::fourcc(*'DIVX')` 报什么错？为什么把类名拼对也没用？ | §11.2 / §11.3 | 答「`SyntaxError`，`::` 是 C++ 作用域解析 / Java 方法引用，Python 只用 `.`」+「`::` 只在切片合法」 |
| 2 | `fourcc` 返回的是什么？`*'DIVX'` 里的 `*` 属于 Python 还是 OpenCV？ | §11.4 | 答「4 字符小端拼成的 int，`1482049860`」+「`*` 是 Python 解包，省了会 `TypeError`」 |
| 3 | `cv.VideoWriter.fourcc` 与 `cv.VideoWriter_fourcc` 有什么区别？后者在 5.0 被废弃了吗？ | §11.5 / Q10 §10.3 | 答「类内静态方法 vs 绑定生成的向后兼容全局别名，值相等，4.x/5.x 都能用，未废弃；`.pyi` 缺失导致 IDE 标红」 |
| 4 | 为什么尺寸要从第一帧 `shape` 取，而不是 `cap.get()`？ | §11.6 / Q10 | 答「5.0 不支持时返回 -1，`(-1,-1)` 会让 `isOpened()=False`」+「`frameSize` 是 (宽,高)」 |
| 5 | `out.write(frame)` 返回 `True` 就代表写进去了吗？完整录制循环要哪三道检查？ | §11.6 / Q10 §10.6 | 答「不代表，非法帧也返回 True 并静默丢帧」+「`isOpened` / `ret` / 自己校验 shape 与 ndim」 |

**过关线**：按 `02` §1 的 1–5 分自评，**≥4 分**＝能不看文档讲清「`::` 是语言边界错误」「两种正确写法同源且 4/5 通用」「`fourcc` 只是 int」「必须自己校验写入」四点。

**关联编号**：`S-27`（VideoCapture / VideoWriter / 帧率，`02` §6，本轮细化见 `02` §20）、`T1-23`（`01` §W6）、`W6` 视频与相机、`P2` 测量基线（缩略图不可测，见 `04` §10.6）。交叉引用：`10` §9（Q07）、`10` §10（Q10）、`04` §10（Q09）、`03` §9（Q11）、`12` §10、`02` §20、`13` §4 Q12。

## 12. Q&A 补充 · FourCC 编码器本质、操作系统限制与工程选型（Q13 / 2026-11-14）

> **怎么读本节**：这是「概念 + 平台机制 + 选型」卡，不用顺读。只想抄跨平台代码去 §12.7；只想弄清「不同 OS 有没有限制」去 §12.3；只想知道该用哪个编码去 §12.6 与 §12.9。
> 全库 `:nnn` 指路线图行号；本节形如 `videoio.hpp:1130`、`cap_ffmpeg_impl.hpp:3374` 的 `文件:行` 一律指本地 `E:\Proj\pythonProject\opencv-5.x` 仓库（**5.1-dev 源码**），不是路线图，也不是 5.0.0 wheel。二者差异见 §12.8。
> 实测环境：conda `industrial_vision`，`opencv-python 5.0.0.93` / Python 3.11.17 / NumPy 2.4.6 / Windows。签名一律以本机 `cv2.__doc__` 为准。

### 12.1 结论先行

**`fourcc` 不是编码器，是一个 4 字节的「编码标识请求」。** 真正压缩由**后端**（FFMPEG / MSMF / AVFoundation）决定，所以你写 `DIVX` 拿到的不一定叫 DIVX。

**操作系统限制确实存在**，但机制不是教程里那句「Windows 只有 DIVX」。它分三层：

| 层 | 由谁决定 | 会不会随 OS 变 |
|---|---|---|
| ① 哪些视频后端被编进 wheel | 构建配置与 OS API | **会**（Windows 有 MSMF/DShow，macOS 有 AVFoundation，Linux 多为 FFMPEG/V4L2） |
| ② 该后端支持哪些编码器 | 后端实现与编码器库（含许可） | **会**（H.264 最典型） |
| ③ 容器与 fourcc tag 是否兼容 | 扩展名推出的封装格式 | 不随 OS 变，但会触发 tag 改写或失败 |

本机实测：`getBuildInformation()` 显示 **FFMPEG: YES (prebuilt binaries)**、avcodec 61.19.100、GStreamer NO、DirectShow YES、Media Foundation YES。`opencv-python` wheel **自带 FFmpeg 预编译库**，所以官方教程 `py_video_display.markdown:101` 那句「确保装了正确版本的 ffmpeg/gstreamer」和 `:115-122` 的「It is platform dependent / In Windows: DIVX (More to be tested)」是**依赖系统 ffmpeg 时代的老资料**；在今天的 pip wheel 上，`.avi` + `DIVX` / `XVID` / `MJPG` / `FFV1` 在三大平台基本一致。

**真正随 OS 变的是 H.264/H.265**：本机 FFMPEG 后端写 `avc1` 直接失败（`Failed to load OpenH264 library: openh264-2.5.0-win64.dll`），但 `.mp4` 会被 **Windows 系统自带的 MSMF 后端自动接管**，写成 H.264 成功。换到只有 FFMPEG 的 Linux 环境，同一个 `avc1` 就打不开。

**工程结论**：跨平台一律**显式指定 `CAP_FFMPEG` + `.avi` + `MJPG`（预览）或 `FFV1`（无损归档）**；要绝对可移植就用 `CAP_IMAGES` 写 PNG 序列；H.264 只在目标机器上验证后再用。

### 12.2 FourCC 是什么：三个概念必须分开

FourCC = **Four Character Code**，用 4 个 ASCII 字符（32 位）标识数据流的编码格式，源于 1980 年代 Amiga IFF，注册表见 fourcc.org。OpenCV 把它打包成一个小端 `int`（Q12 §11.4），宏定义就在 `cap_ffmpeg_impl.hpp:58`：`CV_FOURCC(c1,c2,c3,c4) = c1 + (c2<<8) + (c3<<16) + (c4<<24)`。

| 概念 | 例子 | 由谁决定 | 源码证据 |
|---|---|---|---|
| FourCC（编码标签） | `DIVX` / `XVID` / `mp4v` / `MJPG` / `FFV1` | 你传给 `VideoWriter` 的那个 `int` | `videoio.hpp:1130-1138` 的 `@param fourcc` |
| 容器（封装格式） | AVI / MP4 / MKV | **文件扩展名**，不是 fourcc | `cap_ffmpeg_impl.hpp:3374`：`fmt = av_guess_format(NULL, filename, NULL)`，注释「auto detect the output format from the name and fourcc code」 |
| 编码器（真正压缩） | MPEG-4 Part 2 / MJPEG / FFV1 / H.264 | 后端调用 `avcodec_find_encoder(codec_id)` 或系统 API | `cap_ffmpeg_impl.hpp:3666`；MSMF 走 `cap_msmf.cpp:2584-2610` 的 `FourCC2GUID` 白名单 |

`DIVX`（DivX）与 `XVID`（Xvid）历史上是两个 MPEG-4 Part 2 实现的商标/标签，OpenCV/FFMPEG 把三者（`DIVX` / `XVID` / `mp4v`）都归一到 `codec_id 12`（MPEG-4），所以本机实测三者**编码画质与文件体积完全一致**（§12.5），只是写进文件头的 tag 不同。

**Java 类比**：FourCC ≈ class 文件的 magic number `0xCAFEBABE` 或 HTTP 的 `Content-Type`（声明「里面是什么」）；容器 ≈ JAR / ZIP（把内容打包并加索引）；编码器 ≈ `GZIPOutputStream` 里的具体压缩算法；`av_guess_format` ≈ 按扩展名推断 MIME 类型。声明 ≠ 打包 ≠ 实现，三者错配时会警告或 fallback。

### 12.3 操作系统限制的三层机制（含源码证据）

**① 后端编译差异。** `videoio.hpp:1118-1122` 官方注释写得很直白：

```
-   On Linux FFMPEG is used to write videos;
-   On Windows FFMPEG or MSWF or DSHOW is used;
-   On MacOSX AVFoundation is used.
```

本机 `cv2.videoio_registry.getWriterBackends()` 实测返回 `(1900, 1800, 2300, 1400, 2000, 2200)`，对照 `videoio.hpp:92-121` 的枚举是 `FFMPEG / GSTREAMER / INTEL_MFX / MSMF / CAP_IMAGES / OPENCV_MJPEG`。注意**注册表列出 ≠ 可用**：`hasBackend(CAP_GSTREAMER)=False`（构建信息里 GStreamer 是 NO），`hasBackend(CAP_AVFOUNDATION)=False`。查询姿势：`cv2.getBuildInformation()` 看 Video I/O 段 + `cv2.videoio_registry.hasBackend(...)`。

**② 编码器可用性差异（含许可）。** FFMPEG 后端靠 `avcodec_find_encoder(codec_id)` 找编码器；本机 H.264 走 `libopenh264`，而 wheel 不带这个 DLL（Cisco 单独分发，涉及 H.264 专利授权），stderr 实测：

```
Failed to load OpenH264 library: openh264-2.5.0-win64.dll
Please check environment and/or download library: https://github.com/cisco/openh264/releases
[ERROR:0] global cap_ffmpeg_impl.hpp:3568 open Could not open codec libopenh264
```

MSMF 后端则把 fourcc 映射成 Windows Media Foundation 的 GUID（`cap_msmf.cpp:2584-2610` 有 `H264` / `H265` / `dv25` 等白名单），系统自带 H.264 编码器，所以在 `.mp4` 上成功。**这就是「同一个 fourcc，Windows 能写、Linux 不能」的根因——不是 API 不同，是后端和编码器库不同。**

**③ 容器与 tag 兼容性（不随 OS 变，但会改写你的请求）。** `videoio.hpp:1130-1138` 已预告：「FFMPEG backend with MP4 container natively uses other values as fourcc code ... so you may receive a warning message from OpenCV about fourcc code conversion」。本机实测 stderr：

```
OpenCV: FFMPEG: tag 0x58564944/'DIVX' is not supported with codec id 12 and format 'mp4 / MP4 (MPEG-4 Part 14)'
OpenCV: FFMPEG: fallback to use tag 0x7634706d/'mp4v'
```

源码就是 `cap_ffmpeg_impl.hpp:3452-3458` 的 `fprintf(stderr, ...)` + `av_codec_get_tag` 回退。所以 `.mp4` 里写 `DIVX` / `XVID` / `MJPG` 都会被换成 `mp4v`。

**④ 后端自动回退（最容易被忽略）。** `cap.cpp:715-720` 遍历 `videoio_registry::getAvailableBackends_Writer()`，条件是 `apiPreference == CAP_ANY || apiPreference == info.id`；`:740-800` 里只要某个后端 `isOpened()` 成功就 `return true`，失败就继续试下一个（连 `CAP_IMAGES` 都会试）。**默认 `CAP_ANY` 意味着你并不知道最终用的是哪个后端**，必须 `getBackendName()` 打印出来。调试开关：`cap.cpp:49-51` 的 `OPENCV_VIDEOIO_DEBUG` / `OPENCV_VIDEOWRITER_DEBUG` 环境变量能打开逐个后端的尝试日志（源码 5.1-dev 证据，wheel 5.0.0 未实测该开关）。

### 12.4 本机实测矩阵（12 种 fourcc × 3 种容器，`320×240`、20 FPS、写 2 帧）

| fourcc | `.avi` | `.mp4` | `.mkv` | 回读 FOURCC / 关键现象 |
|---|---|---|---|---|
| `DIVX` `XVID` `mp4v` | ✅ FFMPEG | ✅ FFMPEG | ✅ FFMPEG | 回读 `FMP4`；`.mp4` 里 tag 被换成 `mp4v` 并打警告 |
| `MJPG` | ✅ FFMPEG | ✅ FFMPEG | ✅ FFMPEG | 回读 `MJPG`；`.mp4` 同样被换 tag |
| `avc1` `H264` `X264` | ❌ 打不开 | ✅ **MSMF** | ❌ 打不开 | 回读 `h264`；FFMPEG 后端因缺 OpenH264 DLL 失败后由 MSMF 接管 |
| `WMV1` `WMV2` | ✅ FFMPEG | ⚠️ `isOpened=True` 但**回读 0 帧** | ✅ FFMPEG | `.mp4` 报 `Could not find tag for codec wmv1` / `moov atom not found` |
| `FFV1` | ✅ FFMPEG（无损） | ⚠️ 被 **MSMF 换成 H.264**（有损） | ✅ FFMPEG | 最危险：以为无损归档，实际有损 |
| `I420` | ✅ 原始视频 | ⚠️ 被 MSMF 换成 H.264 | ✅ 原始视频 | `.avi` 两帧就 236134 字节，未压缩 |
| `PIM1` | ✅ FFMPEG | ✅ FFMPEG | ✅ FFMPEG | 回读 `mpg1`；`.mp4` 被换成 `mp4v` tag |

**表格里最该记住的一行**：`isOpened()` 返回 `True` 不代表文件可读——`WMV1`/`WMV2` + `.mp4` 回读 0 帧。所以写完必须回读验证（§12.7）。

### 12.5 反常识点：你请求的编码 ≠ 实际写出的编码

| 你以为 | 实际（本机实测） | 后果 |
|---|---|---|
| `FFV1 + .mp4` 是无损归档 | MSMF 接管，写出 `h264`（4979 字节，与 `avc1` 完全一致） | 有损，工业缺陷复核录像不可用 |
| `DIVX` 与 `XVID` 是两个编码器 | 都归一到 MPEG-4 Part 2；同一张红蓝图回读误差完全相同（最大差 13 / 平均差 1.46）、文件同为 47288 字节 | md5 不同**只因文件头 tag 不同**，别用 md5 判断编码是否相同 |
| `avc1 + .avi` 应该能写 | FFMPEG 缺 OpenH264 失败，MSMF 又不接 `.avi` → `isOpened=False` | 容器与编码器要配对 |
| `DIVX` 写进去就是 DIVX | 回读 `CAP_PROP_FOURCC` 是 `b'FMP4'`；`CAP_PROP_CODEC_PIXEL_FORMAT` 是 `b'I420'` | fourcc 只是请求；内部还做了 BGR→YUV420 色度抽样 |

`CAP_PROP_CODEC_PIXEL_FORMAT` 实测：`DIVX` / `MJPG` → `b'I420'`，`FFV1` → `b'BGRA'`。**BGR 转 YUV420 会丢一半色度分辨率**，这对彩色缺陷检测是实打实的信息损失。

### 12.6 画质实测与工业选型（接 P2 项目）

造一张 320×240 红蓝相间的细密彩色格（色度抽样最容易丢信息），写入后回读逐像素比较：

| 编码 / 容器 | 文件大小 | 最大像素差 | 平均像素差 | 内部格式 | 结论 |
|---|---|---|---|---|---|
| `DIVX` `XVID` `mp4v` + `.avi` | 47288 B | 13 | 1.46 | `I420` | 有损，色度抽样 |
| `mp4v` + `.mp4` | 42390 B | 13 | 1.46 | `I420` | 同上 |
| `MJPG` + `.avi` | 21432 B | **68** | **28.85** | `I420` | 高频彩色格损失最大，别拿它存测量素材 |
| `FFV1` + `.avi` | 64472 B | **0** | **0.00** | `BGRA` | **无损** |

**给 P2 的硬结论**：标定基线、golden image、训练/复核素材**一律不要用 `DIVX` / `MJPG` 视频存**——用 PNG 图片序列，或 `FFV1 + .avi`（实测误差 0）；缩略图/预览/交付录像才用 MPEG-4。这和 `04` §10.6「缩略图不能做尺寸测量」是同一条原则：有损压缩与降采样都会破坏像素级证据。

**最可移植的方案 `CAP_IMAGES`（实测）**：

```python
w = cv2.VideoWriter('frame_%03d.png', cv2.CAP_IMAGES, 0, 20.0, (320, 240))
# 注意第二个参数是 apiPreference；fourcc 位置填 0
# 实测写出 frame_000.png / frame_001.png / frame_002.png，回读 (240, 320, 3)
```

不依赖任何编码器、无专利问题、跨平台一致、逐帧无损，缺点是文件多、没有时间戳索引。

**版本口径提醒（又一处「源码 ≠ wheel」实证）**：本地 5.1-dev `videoio.hpp:220-239` 新增了 `VIDEOWRITER_PROP_BITRATE / CRF / PRESET / GOP_SIZE / COLOR_SPACE / HW_ACCELERATION` 等一整批参数；但本机 `5.0.0.93` wheel 实测只有 `VIDEOWRITER_PROP_QUALITY` 与 `VIDEOWRITER_PROP_RAW_VIDEO`，前四个 `hasattr` 全是 `False`。而且传 `params=[QUALITY, 90]` 后 `get(QUALITY)` 仍是默认 `75.0`，stderr 报 `unsupported parameters in VideoWriter` —— **参数被静默忽略**。要调码率/CRF，5.0.0 上目前只能靠外部 FFmpeg 命令行，别照 5.1-dev 源码抄 `params`。

### 12.7 跨平台落地策略（可复制）

```python
import cv2, os

def open_writer(path, fourcc="MJPG", fps=20.0, frame_size=(640, 480),
                backend=cv2.CAP_FFMPEG):
    """显式指定后端，避免 CAP_ANY 自动回退带来的不确定性。"""
    w = cv2.VideoWriter(path, backend, cv2.VideoWriter_fourcc(*fourcc), fps, frame_size)
    if not w.isOpened():
        raise RuntimeError(f"打不开: {fourcc} / {os.path.splitext(path)[1]} / {backend}")
    print("backend =", w.getBackendName(), "| fourcc =", fourcc)
    return w

def verify(path, expected_min=1):
    """isOpened 也会骗人：写完必须回读。"""
    c = cv2.VideoCapture(path)
    n, tag = 0, None
    while True:
        ok, f = c.read()
        if not ok:
            break
        n += 1
        if tag is None:
            tag = int(c.get(cv2.CAP_PROP_FOURCC)).to_bytes(4, "little")
    c.release()
    print("frames =", n, "| 实际 fourcc =", tag)
    assert n >= expected_min, "文件写出来了但读不回来：容器或后端不匹配"
    return tag
```

| 目标 | 推荐组合 | 理由（实测 / 源码） |
|---|---|---|
| 教学 demo、通用预览 | `.avi` + `MJPG` 或 `DIVX`，显式 `CAP_FFMPEG` | 三平台 pip wheel 都自带 FFMPEG prebuilt；`.avi` 对 tag 最宽容 |
| 无损归档 / 训练素材 | `CAP_IMAGES` PNG 序列，或 `.avi` + `FFV1` | 实测误差 0；`FFV1` 内部 `BGRA` |
| 交付用 MP4 | `.mp4` + `mp4v`（别写 `DIVX`，会被换 tag） | `videoio.hpp:1130-1138` 已说明 MP4 用 ObjectType |
| H.264 交付 | `.mp4` + `avc1`，**在目标机器上验证** `isOpened()` 并回读 | Windows 靠 MSMF；Linux 靠系统 ffmpeg 是否带 libx264；FFMPEG 后端需外部 OpenH264 DLL |
| 明确不要用 | `.mp4` + `FFV1`；`WMV1`/`WMV2` + `.mp4`；中文路径 + MSMF | 见下 |

**显式指定后端的效果（本机实测 `avc1` + `.mp4`）**：`CAP_ANY` 自动 → MSMF / 4889 字节；强制 `CAP_FFMPEG` → `isOpened=False`（缺 OpenH264）；强制 `CAP_MSMF` → MSMF / 4889 字节。所以**跨平台代码不要依赖自动回退**，它会在不同机器上给出不同结果。

**一个中文用户专属坑**：本机实测 ASCII 路径 `h264_ascii.mp4` 由 MSMF 写出 4889 字节，而中文路径 `录像_测试.mp4` 在同样参数下 `isOpened=True` 却 **0 字节（文件根本没生成）**；FFMPEG 后端写中文路径的 `.avi` 正常。建议输出路径尽量用 ASCII，或写完立刻 `os.path.getsize()` + 回读校验。

### 12.8 版本与许可补充

- 官方迁移指南 §7「Video I/O module」**只列一条**变化（`VideoCapture.get()` 不支持属性 `0 → -1`），**未改 fourcc 语义**（Q10 §10.3）；本节所有差异都来自「构建 / 后端 / 编码器库」，不是 4.x→5.x API 变更。
- H.264 / H.265 有专利授权，`opencv-python` wheel 的 FFmpeg 构建不含 GPL 的 libx264，改用需外部下载的 Cisco OpenH264 DLL（本机 stderr 给出了官方 GitHub 地址）。**这是分发与许可造成的平台差异**，不是 API 差异；用 `opencv-python-headless` 或自行编译 OpenCV 时后端集合还会不同，一律以 `getBuildInformation()` 为准。
- 5.0.0 wheel 与本地 5.1-dev 源码的 `VIDEOWRITER_PROP_*` 差异见 §12.6；再次印证 `00` §10 与 `11` §3 的硬规则：**签名以本机 `cv2.__doc__` / `dir(cv2)` 为准，源码只回答「为什么」**。

### 12.9 常见 fourcc 速查（只列本机实测过的）

| fourcc | 编码 | 推荐容器 | 有损 | 本机 5.0.0 Windows |
|---|---|---|---|---|
| `DIVX` `XVID` `mp4v` | MPEG-4 Part 2 | `.avi` / `.mp4` / `.mkv` | 有损（YUV420） | ✅ |
| `MJPG` | Motion JPEG | `.avi` | 有损，高频彩色更糊 | ✅ |
| `FFV1` | FFV1 无损 | `.avi` / `.mkv` | **无损** | ✅ |
| `H264` `avc1` `X264` | H.264 / AVC | `.mp4` | 有损 | ⚠️ 仅 MSMF 接管 |
| `WMV1` `WMV2` | Windows Media Video | `.avi` / `.mkv` | 有损 | ✅（`.mp4` 不可用） |
| `PIM1` | MPEG-1 | `.avi` / `.mp4` / `.mkv` | 有损 | ✅ |
| `I420` | 原始 YUV420 | `.avi` / `.mkv` | 未压缩，体积巨大 | ✅ |
| `CAP_IMAGES` | 无（逐帧 PNG/JPG） | 文件名模式 `frame_%03d.png` | **无损**（PNG） | ✅ |

完整注册表在 fourcc.org；但**能不能用只由你机器上的后端决定**，查表没用，跑 `isOpened()` + 回读才算数。

### 12.10 易错点清单

1. 把 fourcc 当编码器对象；它只是 4 字节标识，真正压缩由后端做。
2. 把 fourcc 和容器混为一谈：**容器由扩展名决定**（`av_guess_format`），不是由 `DIVX` 决定。
3. 记成「Windows 只能 DIVX」——那是老教程；pip wheel 自带 FFMPEG prebuilt，`MJPG` / `FFV1` / `WMV1` 等都能用。
4. 以为 `.mp4` 里写 `DIVX` 就是 DIVX：会被 fallback 成 `mp4v` 并打 stderr 警告（`cap_ffmpeg_impl.hpp:3452`）。
5. 默认 `CAP_ANY` 会让 OpenCV 按注册表顺序自动回退，**你不知道最终用了哪个后端**；要打印 `getBackendName()` 或显式 `apiPreference`。
6. `isOpened()` 为真不等于文件可读：`WMV1`/`WMV2` + `.mp4` 实测回读 0 帧。写完必须回读。
7. `FFV1` + `.mp4` 被换成有损 H.264；无损归档只能用 `.avi`/`.mkv` 或 PNG 序列。
8. H.264 在 FFMPEG 后端需要外部 `openh264-*.dll`；Windows 的 MSMF 能兜底，Linux 未必。**跨平台代码不要依赖这个兜底**。
9. `CAP_PROP_CODEC_PIXEL_FORMAT` 显示内部是 `I420`，意味着 BGR→YUV420 色度抽样；彩色缺陷/测量素材别用有损视频存。
10. 中文路径 + MSMF 后端实测 `isOpened=True` 但 0 字节；输出路径用 ASCII 或写完校验大小。
11. 照 5.1-dev 源码抄 `VIDEOWRITER_PROP_CRF/BITRATE/PRESET` —— 5.0.0 wheel 里这些常量根本不存在（§12.6）。
12. 忘记 `release()`；以及接 Q10 的 `write()` 返回值不可信、接 Q07 的先判 `ret`、接 Q09 的缩放后 `frameSize` 同步。

**Java 类比补充**：后端自动回退 ≈ `ServiceLoader` 遍历 SPI provider，第一个能处理的胜出；`apiPreference` ≈ 显式指定 provider；`getBackendName()` ≈ 打印实际加载的实现类名。排查「为什么在这台机器上行为不同」时，先打后端名，就像 Java 里先确认到底加载了哪个 jar。

### 12.11 自测题（5 道）

| # | 题目 | 答案出处 | 答到什么算过 |
|---|---|---|---|
| 1 | FourCC、容器、编码器三者分别是什么？容器由什么决定？ | §12.2 | 答「4 字节标签 / 封装格式 / 压缩实现」+「容器由扩展名经 `av_guess_format` 推断」 |
| 2 | 「不同操作系统有限制吗」——限制来自哪三层？ | §12.3 / §12.1 | 答「编译进 wheel 的后端 / 后端编码器集合（含许可）/ 容器与 tag 兼容」+「不是简单按 OS 禁某个 fourcc」 |
| 3 | 为什么 `avc1` 在 Windows 的 `.mp4` 能写、`.avi` 不能？ | §12.3 / §12.4 / §12.7 | 答「FFMPEG 缺 OpenH264 DLL 失败 → MSMF 接管 `.mp4` 成功；`.avi` 无后端接」+「默认 `CAP_ANY` 自动回退」 |
| 4 | 存 golden image / 训练录像素材该选什么？为什么不能用 `DIVX`？ | §12.5 / §12.6 | 答「PNG 序列或 `FFV1 + .avi`，实测误差 0」+「`DIVX` 走 YUV420 色度抽样且有损，实测最大差 13」 |
| 5 | `isOpened()` 为真就万事大吉吗？写出一个反例和应对。 | §12.4 / §12.7 | 答「`WMV1 + .mp4` 回读 0 帧；中文路径 + MSMF 0 字节」+「写完 `getsize` + 回读一帧 + 打印后端名」 |

**过关线**：按 `02` §1 的 1–5 分自评，**≥4 分**＝能不看文档讲清「fourcc 只是请求」「容器由扩展名定」「限制来自后端与编码器库」「工业归档要用无损」四点。

**关联编号**：`S-27`（VideoCapture / VideoWriter / 帧率，`02` §6，本轮细化见 `02` §21）、`S-01`（包与后端构建）、`T1-23`（`01` §W6，记录编码兼容性）、`W6` 视频与相机、`P2` 测量基线（像素级证据不可有损，见 `04` §10.6）。交叉引用：`10` §9（Q07）、`10` §10（Q10）、`10` §11（Q12）、`03` §9（Q11）、`12` §11、`02` §21、`13` §4 Q13。

---

## 13. Q&A 补充 · `cv.VideoCapture(0)` 里的 0 是什么（Q14 / 2026-11-14）

> 用户问法：「`cap = cv.VideoCapture(0)` 中的参数 0 是什么意思，是默认选择当前电脑设备的监控器设备吗」。
> 本节顺序：先纠术语 → 拆「默认」的两层 → 给源码与实测证据 → 落到工业现场的设备绑定。

### 13.1 结论先行

| # | 结论 |
|---|---|
| 1 | `0` 是 **`int index` 重载的摄像头序号（0 起算）**，不是开关、不是布尔值、也不是「显示器」 |
| 2 | 官方原话：`@param index id of the video capturing device to open. To open default camera using default backend just pass 0.`（`videoio.hpp:862`） |
| 3 | 打开的是**视频采集设备（camera / capture device）**，**不是监控器 / 显示器（monitor）**。显示器是输出设备，归 `cv2.imshow()`；抓屏幕要用 PIL `ImageGrab`、`mss`、DXGI 等，`VideoCapture` 不做这件事 |
| 4 | 「默认」其实是**两层**：`index=0`（后端枚举到的第 0 个相机）+ `apiPreference=CAP_ANY`（按注册表顺序自动选后端）。合起来是「用第一个能打开第 0 号相机的后端，打开它枚举列表里的第 0 个设备」，**不是操作系统设置里的「默认摄像头」** |
| 5 | 网络监控摄像头（IPC / RTSP）不是 0，要传字符串 URL，走另一个重载 `VideoCapture(filename, apiPreference)` |

**术语澄清表**（「监控器」这个中文词有两种理解，都纠正一下）：

| 你说的 | 英文 | OpenCV 里对应 | 用 0 能拿到吗 |
|---|---|---|---|
| 显示器 / 监视器（屏幕） | monitor / display | `cv2.imshow()` 是**输出**；`VideoCapture` 完全不读屏幕 | ❌ 抓屏要用别的库 |
| USB / 内置摄像头 | webcam / camera | `VideoCapture(0)` | ✅ 本机实测 MSMF，640×480@30 |
| 网络监控摄像头 / IPC | IP camera | `VideoCapture("rtsp://...")` 字符串重载 | ❌ 用 URL |
| 工业相机（GigE / USB3 Vision） | industrial camera | 厂商 SDK / GenICam 按序列号；少数 UVC 相机才走 index | ⚠️ 不建议靠 0 |

### 13.2 「默认」拆两层：设备序号 + 后端自动回退

**第一层：`index=0` 是「第 0 个」**

官方教程原话（`../path`）：

> "Its argument can be either the device index or the name of a video file. A device index is just the number to specify which camera... So I simply pass 0 (or -1). You can select the second camera by passing 1 and so on."

各后端把 index 当作**自己枚举列表的下标**：

| 后端 | 源码 | index 的实现 |
|---|---|---|
| MSMF (Windows) | `cap_msmf.cpp:1229-1260` | `DeviceList.read(MF_DEVSOURCE_ATTRIBUTE_SOURCE_TYPE_VIDCAP_GUID)` 枚举 → `devices.activateSource(index)`；`index < 0` 直接返回 false（`:1232-1233`） |
| DSHOW (Windows) | `cap_dshow.cpp:245-248, 1335, 2196` | `VI.listDevices()` 得到列表 → `setup(deviceID)`，deviceID 就是列表下标 |
| V4L2 (Linux) | `cap_v4l.cpp:882-912` | `name = "/dev/video%d" % index`；`index < 0` 才循环找第一个存在的节点（`:886-905`） |

→ 所以 **0 是「后端枚举顺序的第 0 个」**，USB 插拔顺序、驱动重装、换后端都可能让它指向另一台物理相机。

**第二层：`apiPreference` 缺省 `CAP_ANY=0` 是按注册表顺序试**

`cap.cpp:378-410` 的逻辑（5.1-dev 源码，5.0.0 wheel 行为由实测验证）：

```cpp
if (apiPreference == CAP_ANY) {
    int backendID = (cameraNum / 100) * 100;   // 老式 domain_offset 兼容写法
    if (backendID) { cameraNum %= 100; apiPreference = backendID; }
}
const std::vector<VideoBackendInfo> backends =
    cv::videoio_registry::getAvailableBackends_CaptureByIndex();   // :390
for (...) if (apiPreference == CAP_ANY || apiPreference == info.id) {
    icap = backend->createCapture(cameraNum, parameters);          // :410
    if (icap->isOpened()) return true;                             // :416-419 第一个成功就返回
}
```

`getAvailableBackends_CaptureByIndex()` 只挑带 `MODE_CAPTURE_BY_INDEX` 的后端，顺序就是 `enabledBackends` 的编译/注册顺序（`videoio_registry.cpp:323-333`）。本机实测：

```
cv2.videoio_registry.getCameraBackends() = (1800 GStreamer, 1400 MSMF, 700 DSHOW, 1900 FFMPEG, 2500, 2600)
OPENCV_VIDEOIO_DEBUG=1 日志：
  VIDEOIO(GSTREAMER): trying capture cameraNum=0 ... → backend is not available
  VIDEOIO(MSMF):      trying capture cameraNum=0 ... → created, isOpened=1
```

→ `VideoCapture(0)` 在本机落到 **MSMF**，而不是「Windows 设置里的默认摄像头」。

### 13.3 证据链（签名以本机 `cv2.__doc__` 为准）

| 证据 | 内容 |
|---|---|
| `cv2.VideoCapture.open.__doc__`（本机 5.0.0 实测） | 同时存在 `open(index[, apiPreference]) -> retval`（"Opens a camera for video capturing"）与 `open(filename[, apiPreference]) -> retval`（"video file or capturing device or IP video stream"）**两个重载** |
| `videoio.hpp:862-869` | `index` = "id of the video capturing device to open"；构造 `VideoCapture(int index, int apiPreference = CAP_ANY)` |
| `videoio.hpp:863` | 明确写了「为向后兼容，`camera_id + domain_offset (CAP_*)` 在 `CAP_ANY` 下仍有效」 |
| `cap.cpp:378-386` | `backendID = (cameraNum / 100) * 100`、`cameraNum %= 100` 的解析过程 |
| `cap.cpp:481-484` | 全部后端失败时 `could not open camera %d`（`setExceptionMode(True)` 会把它抛成异常） |
| `py_video_display.markdown:18-22` | 官方教程：index 只是「指定哪台相机」的编号 |

### 13.4 本机实测矩阵（conda `industrial_vision` / OpenCV 5.0.0.93 / Windows）

| 调用 | `isOpened()` | `getBackendName()` | 说明 |
|---|---|---|---|
| `cv2.VideoCapture(0)` | True | MSMF | 第 0 号相机；`read()` → `ret=True`、`(480,640,3)`；W=640 / H=480 / FPS=30 |
| `cv2.VideoCapture('0')` | False | — | **走 filename 重载**，去找名为 `0` 的文件或流，找不到 |
| `cv2.VideoCapture(1)` | False | — | 本机只挂了 1 台相机 |
| `cv2.VideoCapture(2)` | False | — | 同上 |
| `cv2.VideoCapture(-1)` | False | — | 教程的 `-1`「自动找第一个」只在 V4L2 有效；MSMF `index < 0` 直接 false |
| `cv2.VideoCapture(0, cv2.CAP_MSMF)` | True | MSMF | 显式后端，结果稳定 |
| `cv2.VideoCapture(0, cv2.CAP_DSHOW)` | True | DSHOW | 同一个 0，换后端也能开 |
| `cv2.VideoCapture(cv2.CAP_DSHOW + 0)`（=700） | True | DSHOW | `domain_offset` 老写法生效（`cap.cpp:381-385`） |
| `cv2.VideoCapture(0, cv2.CAP_FFMPEG)` | False | — | stderr：`OpenCV should be configured with libavdevice to open a camera device`；**后端存在 ≠ 支持按 index 开相机**（但能开文件 / RTSP） |
| `setExceptionMode(True)` + `open(99, CAP_MSMF)` | — | — | 抛 `error: (-2) could not open camera 99 in function 'cv::VideoCapture::open'`（`cap.cpp:483`） |

**两个反常识实测**：

1. `VideoCapture(0)` 打开后 `read()` 拿到 `(480,640,3)`，但**像素均值 0.0（全黑帧）** —— `isOpened()` 加 `ret=True` 只说明链路通，不保证画面有效（接 Q07 / Q10 / Q13 的「静默失败」链条）。
2. `cv2.CAP_PROP_GUID` 实测 `get()` 返回 `1.0`（`get()` 只返回 double），**拿不到设备序列号**；想按身份绑定设备，OpenCV 的通用 index 接口本身不提供。

### 13.5 三个「0」别混

| 写法 | 数值 | 位置 | 语义 |
|---|---|---|---|
| `VideoCapture(0)` 的第一个参数 | 0 | 第 1 个参数 | **设备序号**（第 0 台相机） |
| `cv2.CAP_ANY` | 0 | 第 2 个参数 `apiPreference` | **后端偏好 = 自动回退** |
| `VideoCapture('0')` | 字符串 | 第 1 个参数 | **文件名 / URL 重载**，不是相机 |
| `VideoCapture(cv2.CAP_ANY)` | 0 | 第 1 个参数 | 恰好等于 `VideoCapture(0)`，但这是**数值巧合**——写的人以为在「让系统自动选设备」，其实只是又传了一次序号 0 |

### 13.6 工业现场：为什么不能把 0 硬编码成「1 号工位相机」

`index` 是**位置**，不是**身份**。上位机视觉项目（W33–W48）里常见翻车路径：

1. 产线 3 台 USB 相机按 `0/1/2` 写死 → 某次换 USB 口、驱动重装、系统更新后枚举顺序变化 → **1 号工位拿到 2 号工位的画面**，检测程序不报错，只是判错。
2. `CAP_ANY` 没固定后端 → 这台工控机走 MSMF、那台走 DSHOW，两者枚举顺序可能不同，分辨率 / 色彩 / 延迟表现也不同（接 Q13 的后端差异）。
3. 只查 `isOpened()` 不查首帧内容 → 黑帧、遮挡、镜头盖未摘照样开局（本机实测 mean=0.0）。

**建议的稳定绑定 SOP**：

| 步 | 动作 |
|---|---|
| 1 | **固定后端**：`cv2.VideoCapture(index, cv2.CAP_MSMF)`（Windows）/ `CAP_V4L2`（Linux）/ `CAP_AVFOUNDATION`（macOS），别留 `CAP_ANY` |
| 2 | **启动时探测**所有候选 index，打印 `getBackendName()`、回读 W/H/FPS、读一帧的 `shape` 与 `mean`，人工核对画面 |
| 3 | 把「工位 ↔ index ↔ 后端 ↔ 分辨率」写进**配置文件**并记日志；换硬件后重新走第 2 步，不靠记忆 |
| 4 | 工业相机（GigE / USB3 Vision）优先用**厂商 SDK / GenICam 按序列号**打开；网络相机用 **RTSP URL**（字符串重载） |
| 5 | 掉线重连按 [`09` 号 §11](./09_学习手册_阶段4_系统集成与完整视觉软件.md)：连续 N 帧失败才判掉线 → `release()` + `open()` → 仍失败通知上位机 / PLC |
| 6 | `set()` 分辨率 / FPS 后必须 `get()` 回读；真正生效值才算采集基线，接 P2 测量口径 |
| 7 | 用完 `release()`，否则下一个进程或另一个工位抢不到设备 |

### 13.7 可复制模板

```python
import cv2

def probe(max_index=5, backend=cv2.CAP_MSMF):
    """启动时先跑一遍，人工核对哪个 index 是哪台相机"""
    for i in range(max_index):
        c = cv2.VideoCapture(i, backend)          # 显式后端，别用 CAP_ANY
        if not c.isOpened():
            print(f"index={i}: 不可用")
        else:
            ret, f = c.read()                      # 接 Q07：先判 ret
            print(f"index={i}: backend={c.getBackendName()}, "
                  f"W={c.get(cv2.CAP_PROP_FRAME_WIDTH):.0f}, "
                  f"H={c.get(cv2.CAP_PROP_FRAME_HEIGHT):.0f}, "
                  f"FPS={c.get(cv2.CAP_PROP_FPS):.0f}, "
                  f"shape={None if f is None else f.shape}, "
                  f"mean={None if f is None else round(float(f.mean()), 1)}")
            # mean≈0 → 黑帧 / 未预热 / 镜头盖，必须人工确认
        c.release()                                # 必做，否则占用设备

def open_camera(index=0, backend=cv2.CAP_MSMF, width=640, height=480, fps=30):
    cap = cv2.VideoCapture(index, backend)
    if not cap.isOpened():
        raise RuntimeError(f"打不开 index={index} / backend={backend}：检查占用、权限、后端是否支持 by-index")
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)      # 只是「请求」
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    cap.set(cv2.CAP_PROP_FPS, fps)
    print("实际后端/参数 =", cap.getBackendName(),
          cap.get(cv2.CAP_PROP_FRAME_WIDTH),
          cap.get(cv2.CAP_PROP_FRAME_HEIGHT),
          cap.get(cv2.CAP_PROP_FPS))              # set 后必须 get 回读
    ret, frame = cap.read()
    if not ret or frame is None:
        cap.release()
        raise RuntimeError("链路通但首帧无效（预热 / 黑帧 / 被占用），重试或人工检查")
    return cap
```

### 13.8 Java 类比

| OpenCV | Java / 上位机类比 |
|---|---|
| `index` | `List<CaptureDeviceInfo>` 的**数组下标**：只有位置，没有身份；列表重排就错位 |
| `apiPreference=CAP_ANY` | `ServiceLoader` 遍历 SPI provider，第一个能连上的胜出 |
| `apiPreference=CAP_MSMF` | 显式指定 driver / provider，行为可复现 |
| `VideoCapture(int)` 与 `VideoCapture(String)` | Java **方法重载** `open(int)` 与 `open(String)`，传 `'0'` 是另一个方法 |
| `isOpened()` | `Connection.isValid()` / `Socket.isConnected()`：构造成功不等于可用 |
| `getBackendName()` | 打印实际加载的实现类名，排查「为什么这台机器不一样」的第一步 |
| `release()` | `close()` / `try-with-resources`，不关就占着设备句柄 |

### 13.9 易错点清单

1. 把 0 当成「显示器 / 监视器」：`VideoCapture` 只读采集设备，屏幕是 `imshow()` 的输出，抓屏另用库。
2. 把 0 当成「操作系统设置里的默认摄像头」：它是**后端枚举列表下标**，不由 OS 偏好决定。
3. 写 `VideoCapture('0')`：字符串走 filename 重载，实测 `isOpened()==False`。
4. 以为 `-1` 到哪都能「自动找第一个」：只有 V4L2 有此语义（`cap_v4l.cpp:886`）；MSMF `index < 0` 直接 false（`cap_msmf.cpp:1232`）。
5. `cv2.CAP_ANY` 也是 0，但它是**第二个参数**；`VideoCapture(cv2.CAP_ANY)` 与 `VideoCapture(0)` 相等只是巧合。
6. 不查 `isOpened()` 直接 `read()`：`ret=False`、`frame=None`，后续 `cvtColor` 触发 `-215` 断言（Q07）。
7. 把 `set(CAP_PROP_FRAME_WIDTH, ...)` 当成设置成功：它只是请求，且 5.0 不支持的属性返回 `-1`（Q10 / 迁移指南 §7）。
8. 以为「后端在注册表里」就能按 index 开相机：本机 `CAP_FFMPEG` 实测失败（缺 libavdevice），但它能开文件与 RTSP（Q13）。
9. 换后端后仍认为 0 是同一台物理相机：MSMF 与 DSHOW 的枚举顺序可能不同。
10. 多相机硬编码 `0/1/2` 上产线：USB 重插后工位错位，且程序不会报错。
11. `isOpened()==True` 加 `ret==True` 就认为画面有效：本机实测黑帧 `mean=0.0`，要做亮度 / 内容校验。
12. 忘 `release()`：设备被占，下一个进程 `isOpened()==False`；可用 `setExceptionMode(True)` 把打开失败变成异常（实测 `cap.cpp:483`）。

### 13.10 自测题（5 道）

| # | 题目 | 答案出处 | 答到什么算过 |
|---|---|---|---|
| 1 | `VideoCapture(0)` 的 0 是什么？它选的是显示器还是摄像头？ | §13.1 / §13.3 | 答「`int index` 重载的 0 起算设备序号」+「采集设备，显示器不归它管，IPC 要传 URL」 |
| 2 | 「默认」包含哪两层？为什么不是 OS 的默认摄像头设置？ | §13.2 | 答「index=0 加 apiPreference=CAP_ANY」+「按 `getAvailableBackends_CaptureByIndex()` 顺序回退，第一个成功即返回」 |
| 3 | `VideoCapture('0')`、`VideoCapture(-1)`、`VideoCapture(0, CAP_FFMPEG)` 分别会怎样？ | §13.4 / §13.5 | 答「filename 重载失败 / MSMF 下直接 false 而 V4L2 才自动找 / 缺 libavdevice 打不开」 |
| 4 | 产线 3 台相机为什么不能写死 0/1/2？给出至少 3 条稳定措施 | §13.6 | 答「index 是位置不是身份，枚举会变」+「固定后端、启动探测、配置映射、序列号或 RTSP、首帧校验」 |
| 5 | `isOpened()` 与 `ret` 都为真，画面就一定可用吗？ | §13.4 / §13.9 | 答「不一定，本机实测黑帧 mean=0.0」+「要做亮度 / 内容校验，链路通只是必要不充分条件」 |

**过关线**：按 `02` §1 的 1–5 分自评，**≥4 分**＝能不看文档讲清「0 是设备序号」「默认 = 序号 + 后端回退两层」「显示器和网络相机不走 0」「index 不是身份、产线要绑定」四点。

**关联编号**：`S-27`（VideoCapture / VideoWriter / 帧率，`02` §6，本轮细化见 `02` §22）、`S-01`（包与后端构建）、`W6` 视频与相机、`W33–W48` 系统集成（`09`）、`P2` 测量基线（分辨率回读口径，见 `04` §10.6）。交叉引用：`10` §9（Q07）、`10` §10（Q10）、`10` §11（Q12）、`10` §12（Q13）、`03` §9（Q11）、`09` §11、`12` §11、`13` §4 Q14。

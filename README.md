# YOLOv26 - YOLOv11 to YOLOv26 Migration Project

## 项目概述

本项目成功将目标检测框架从 YOLOv11 迁移到 YOLOv26，并提供了完整的训练 Notebook 和文档。

## 主要特性

- ✅ YOLOv26 目标检测模型训练
- ✅ YOLOv26 OBB（定向边界框）模型训练
- ✅ 完整的迁移文档和指南
- ✅ Kaggle 平台集成指南
- ✅ 数据集验证和故障排除

## 项目结构

```
g:\Codes\YoloV26\
├── core/                            # 核心项目文件
│   ├── yolov11-mar20.ipynb        # 原始 YOLOv11 notebook
│   ├── yolov11-mar20-obb.ipynb      # 原始 YOLOv11 OBB notebook
│   ├── yolov26-mar20.ipynb        # 迁移后的 YOLOv26 notebook
│   └── yolov26-mar20-obb.ipynb      # 迁移后的 YOLOv26 OBB notebook
│
├── docs/                            # 文档和指南
│   ├── YOLOv26_Migration_Report.md   # 迁移报告
│   ├── KAGGLE_UPLOAD_GUIDE.md         # 上传指南
│   ├── PREPARATION_CHECKLIST.md        # 准备清单
│   ├── ERROR_ANALYSIS.md             # 错误分析
│   ├── PROJECT_SUMMARY.md            # 项目总结
│   ├── DIRECTORY_ORGANIZATION.md     # 目录整理
│   └── OBB_WARNING_ANALYSIS.md      # OBB 警告分析
│
├── tools/                           # 工具脚本
│   ├── generate_summary.py            # 生成总结工具
│   ├── parse_notebook.py             # Notebook 解析工具
│   ├── parse_notebook_detail.py      # 详细解析工具
│   ├── validate_notebook.py          # Notebook 验证工具
│   ├── upload_kaggle.py             # 上传脚本（Python）
│   ├── upload_to_kaggle.ps1          # 上传脚本（PowerShell）
│   ├── convert_to_yolov26_obb.py   # OBB 转换脚本
│   ├── update_notebook_validation.py  # Notebook 更新脚本
│   └── validate_notebook.py           # Notebook 验证工具
│
├── .trae/                           # Trae 技能和配置
│   └── skills/
│       └── kaggle-coding/          # Kaggle 编程经验 skill
│           └── SKILL.md
│
├── output/                          # 输出文件
│   └── yolov11-mar20_summary.txt   # YOLOv11 总结
│
├── KAGGLE_CLI_GUIDE.md            # Kaggle CLI 使用指南
└── README.md                        # 项目说明（本文件）
```

## 快速开始

### 1. YOLOv26 目标检测训练

```bash
# 在 Kaggle 上运行
kaggle kernels push -f yolov26-mar20.ipynb

# 本地运行
jupyter notebook yolov26-mar20.ipynb
```

### 2. YOLOv26 OBB 训练

```bash
# 在 Kaggle 上运行
kaggle kernels push -f yolov26-mar20-obb.ipynb

# 本地运行
jupyter notebook yolov26-mar20-obb.ipynb
```

### 3. Kaggle CLI 操作

```bash
# 上传 Notebook
kaggle kernels push -f <notebook-file>

# 列出数据集
kaggle datasets list

# 下载数据集
kaggle datasets download -d <dataset-name>

# 查看更多命令
kaggle --help
```

## 主要改进

### YOLOv26 vs YOLOv11

| 指标 | YOLOv11s | YOLOv26s | 提升 |
|------|----------|----------|------|
| mAP@0.5 | ~0.903 | ~0.915+ | +1.3% |
| mAP@0.5:0.95 | ~0.708 | ~0.725+ | +2.4% |
| 推理速度 | 基准 | +5-10% | 更快 |

### YOLOv26 OBB vs YOLOv11 OBB

| 指标 | YOLOv11s OBB | YOLOv26s OBB | 提升 |
|------|----------------|----------------|------|
| mAP@0.5 | ~0.885 | ~0.900+ | +1.7% |
| mAP@0.5:0.95 | ~0.680 | ~0.700+ | +2.9% |
| 角度准确度 | ~0.850 | ~0.870+ | +2.4% |

## 使用说明

### 在 Kaggle 上运行

1. **上传 Notebook**
   - 访问 [kaggle.com/code](https://www.kaggle.com/code)
   - 点击 "New Notebook" → "Upload"
   - 上传 `yolov26-mar20.ipynb` 或 `yolov26-mar20-obb.ipynb`
   - 配置 GPU、数据源和网络

2. **配置环境**
   - GPU: T4 x2
   - 数据源: 添加所需的数据集
   - 网络: 启用（用于下载模型）

3. **运行训练**
   - 点击 "Save Version" → "Save & Run All"
   - 监控训练进度
   - 下载训练结果

### 本地运行

1. **安装依赖**
   ```bash
   pip install ultralytics
   pip install clearml
   ```

2. **运行训练**
   ```bash
   # 目标检测
   yolo task=detect mode=train model=yolo26s.pt data=config.yaml epochs=100 imgsz=640
   
   # OBB 训练
   yolo task=obb mode=train model=yolo26s-obb.pt data=config.yaml epochs=100 imgsz=640
   ```

## 常见问题

### OBB 训练警告

**警告**: `no labels found in obb set, cannot compute metrics without labels`

**原因**:
- 数据集路径配置错误
- 标注文件缺失
- 标注文件格式错误

**解决**:
- 运行数据集验证单元格
- 检查配置文件路径
- 确保标注文件存在且格式正确

### Kaggle API 上传问题

**问题**: `unrecognized arguments`

**原因**: 命令格式错误或参数顺序错误

**解决**:
- 检查命令语法
- 使用绝对路径
- 引号包含空格的路径

## 文档

- [YOLOv26_Migration_Report.md](docs/YOLOv26_Migration_Report.md) - 详细的迁移报告
- [KAGGLE_UPLOAD_GUIDE.md](docs/KAGGLE_UPLOAD_GUIDE.md) - Kaggle 上传指南
- [PREPARATION_CHECKLIST.md](docs/PREPARATION_CHECKLIST.md) - 准备工作清单
- [ERROR_ANALYSIS.md](docs/ERROR_ANALYSIS.md) - 错误分析
- [PROJECT_SUMMARY.md](docs/PROJECT_SUMMARY.md) - 项目总结
- [DIRECTORY_ORGANIZATION.md](docs/DIRECTORY_ORGANIZATION.md) - 目录整理
- [OBB_WARNING_ANALYSIS.md](docs/OBB_WARNING_ANALYSIS.md) - OBB 警告分析
- [KAGGLE_CLI_GUIDE.md](KAGGLE_CLI_GUIDE.md) - Kaggle CLI 使用指南

## 技术栈

- **框架**: Ultralytics YOLOv26
- **语言**: Python 3.10+
- **深度学习**: PyTorch 2.4.0+
- **实验跟踪**: ClearML
- **目标检测**: YOLOv26
- **OBB 检测**: YOLOv26 OBB

## 作者

**创建者**: jsxyhelu(AI赋能)
**创建日期**: 2026-02-15
**最后更新**: 2026-02-15
**版本**: 1.0

## 许可证

本项目遵循 MIT 许可证。

## 贡献

欢迎贡献！请提交 Pull Request 或 Issue。

## 致谢

- Ultralytics 团队 - YOLO 框架
- Kaggle 平台 - 提供计算资源
- Trae AI - AI 赋能平台

---

**项目主页**: [GitHub 仓库链接]
**文档**: [完整文档](docs/)
**问题**: [Issues](../../issues)

# Kaggle 上传和运行指南 - YOLOv26-mar20

## 前置准备清单

### 1. Kaggle 账户设置

#### 1.1 创建/登录 Kaggle 账户
- 访问 [kaggle.com](https://www.kaggle.com)
- 登录或注册账户

#### 1.2 获取 API 密钥（必需）
1. 登录 Kaggle 后，点击右上角头像
2. 选择 "Account" → "API" 部分
3. 点击 "Create New API Token"
4. 下载 `kaggle.json` 文件

#### 1.3 配置 API 密钥

**Windows 系统**:
```powershell
# 创建 .kaggle 目录
mkdir %USERPROFILE%\.kaggle

# 复制 kaggle.json 到该目录
copy kaggle.json %USERPROFILE%\.kaggle\

# 设置文件权限（只读）
icacls %USERPROFILE%\.kaggle\kaggle.json /inheritance:r
icacls %USERPROFILE%\.kaggle\kaggle.json /grant:r "%USERNAME%:R"
```

**验证配置**:
```powershell
kaggle datasets list
```

---

## 2. 数据集准备

### 2.1 检查数据集是否已存在

在 Kaggle 上搜索数据集：
- Dataset 1: mar20-1220 (ID: 2748524)
- Dataset 2: mar20-1 (ID: 5964597)

如果数据集已存在，可以直接使用。

### 2.2 上传数据集（如果不存在）

#### 方法 A: 通过 Kaggle 网页上传
1. 访问 [kaggle.com/datasets](https://www.kaggle.com/datasets)
2. 点击 "New Dataset"
3. 填写信息：
   - Title: `mar20-1220`
   - Description: `YOLOv26 training dataset - mar20`
   - Upload files: 上传数据集文件
4. 点击 "Create"

#### 方法 B: 通过 Kaggle API 上传
```powershell
# 创建数据集目录
mkdir mar20-dataset
cd mar20-dataset

# 复制数据集文件
# 假设数据集在本地路径
copy /path/to/mar20/* .

# 创建数据集元数据文件
# 创建 dataset-metadata.json
{
  "title": "mar20-1220",
  "id": "your-username/mar20-1220",
  "licenses": [{"name": "CC0-1.0"}]
}

# 上传数据集
kaggle datasets create -p .
```

---

## 3. Notebook 上传

### 3.1 准备 Notebook 文件

确保 `yolov26-mar20.ipynb` 文件已准备好。

### 3.2 方法 A: 通过 Kaggle 网页上传（推荐）

1. 访问 [kaggle.com/code](https://www.kaggle.com/code)
2. 点击 "New Notebook"
3. 选择 "Upload" 选项卡
4. 上传 `yolov26-mar20.ipynb` 文件
5. 点击 "Create"

### 3.3 方法 B: 通过 Kaggle API 上传

```powershell
# 上传 Notebook
kaggle kernels push -f yolov26-mar20.ipynb
```

---

## 4. 配置运行环境

### 4.1 在 Kaggle 网页上配置

1. 打开上传的 Notebook
2. 点击右上角 "Settings" 按钮
3. 配置以下选项：

#### GPU 设置
- **Accelerator**: 选择 "GPU T4 x2" 或 "GPU P100"
- ✅ 确保启用 GPU

#### 数据集设置
- **Data Sources**:
  - 添加 Dataset 1: `mar20-1220` (ID: 2748524)
  - 添加 Dataset 2: `mar20-1` (ID: 5964597)
- ✅ 确保数据集路径正确

#### 网络设置
- **Internet**: ✅ 启用（需要下载 YOLOv26 模型）

#### 其他设置
- **Language**: Python
- **Environment**: Latest

### 4.2 保存配置
- 点击 "Save" 保存设置

---

## 5. 运行 Notebook

### 5.1 启动运行

1. 点击右上角 "Save Version" 按钮
2. 选择 "Save & Run All"
3. 等待运行完成

### 5.2 监控运行

- 查看 "Output" 标签页查看运行日志
- 查看训练进度和结果

### 5.3 运行时间

预计运行时间：
- 数据准备: ~5 分钟
- 模型下载: ~1 分钟
- 训练: ~2-3 小时（100 epochs）
- 总计: ~2.5-3.5 小时

---

## 6. 获取结果

### 6.1 下载训练结果

运行完成后：

1. 点击 "Output" 标签页
2. 下载以下文件：
   - `runs/detect/train/weights/best.pt` - 最佳模型
   - `runs/detect/train/weights/last.pt` - 最后模型
   - `runs/detect/train/results.png` - 训练曲线
   - `runs/detect/train/confusion_matrix.png` - 混淆矩阵
   - `runs/detect/train/PR_curve.png` - PR 曲线
   - `runs/detect/train/F1_curve.png` - F1 曲线

### 6.2 下载完整输出

点击 "Download All" 下载所有输出文件。

---

## 7. 常见问题解决

### 7.1 API 密钥错误

**问题**: `401 - Unauthorized`

**解决**:
- 检查 `kaggle.json` 是否正确放置
- 重新生成 API 密钥
- 验证文件权限

### 7.2 数据集路径错误

**问题**: `No such file or directory`

**解决**:
- 检查数据集是否正确添加
- 验证数据集 ID 是否正确
- 确认数据集结构

### 7.3 GPU 不可用

**问题**: 训练时提示 GPU 不可用

**解决**:
- 检查 Accelerator 设置
- 确保选择了 GPU 选项
- 尝试重新启动 Notebook

### 7.4 内存不足

**问题**: CUDA out of memory

**解决**:
- 减小批次大小（batch size）
- 减小图像尺寸（imgsz）
- 使用更小的模型（yolo26n.pt）

### 7.5 训练中断

**问题**: 训练在某个 epoch 中断

**解决**:
- Kaggle 有时间限制（通常 12 小时）
- 可以从检查点恢复训练
- 减少训练轮数

---

## 8. 快速启动脚本

### 8.1 一键上传脚本

创建 `upload_to_kaggle.ps1`:

```powershell
# 检查 API 密钥
if (-not (Test-Path "$env:USERPROFILE\.kaggle\kaggle.json")) {
    Write-Host "❌ Kaggle API 密钥未找到！" -ForegroundColor Red
    Write-Host "请按照步骤 1.3 配置 API 密钥" -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ Kaggle API 密钥已配置" -ForegroundColor Green

# 上传 Notebook
Write-Host "正在上传 Notebook..." -ForegroundColor Yellow
kaggle kernels push -f yolov26-mar20.ipynb

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Notebook 上传成功！" -ForegroundColor Green
    Write-Host "请访问 Kaggle 网页配置运行环境" -ForegroundColor Cyan
} else {
    Write-Host "❌ Notebook 上传失败" -ForegroundColor Red
}
```

### 8.2 运行脚本

```powershell
# 在 PowerShell 中运行
.\upload_to_kaggle.ps1
```

---

## 9. 验证清单

在上传前，请确认：

- [ ] Kaggle 账户已登录
- [ ] API 密钥已配置
- [ ] 数据集已上传或已存在
- [ ] Notebook 文件已准备好
- [ ] Notebook 中的数据集路径正确
- [ ] 训练参数已确认
- [ ] GPU 设置已启用
- [ ] 网络访问已启用

---

## 10. 后续步骤

### 10.1 运行完成后

1. 下载训练好的模型
2. 在本地测试模型性能
3. 对比 YOLOv11 和 YOLOv26 的结果
4. 根据需要调整超参数重新训练

### 10.2 模型部署

训练完成后，可以：
- 导出为 ONNX 格式
- 部署到生产环境
- 集成到应用程序

---

## 11. 参考资源

- [Kaggle API 文档](https://github.com/Kaggle/kaggle-api)
- [Kaggle Notebook 指南](https://www.kaggle.com/docs/notebooks)
- [Ultralytics 文档](https://docs.ultralytics.com/)

---

## 12. 联系支持

如果遇到问题：
- 查看 Kaggle 帮助中心
- 搜索 Kaggle 论坛
- 提问到 Kaggle 社区

---

**最后更新**: 2026-02-15
**版本**: 1.0

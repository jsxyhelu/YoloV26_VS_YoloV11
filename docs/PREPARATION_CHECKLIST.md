# Kaggle 上传前准备清单

## 你需要完成的工作（按顺序）

### ✅ 步骤 1: 准备 Kaggle 账户（5 分钟）

- [ ] 访问 [kaggle.com](https://www.kaggle.com) 并登录
- [ ] 如果没有账户，先注册一个

### ✅ 步骤 2: 获取 API 密钥（2 分钟）

- [ ] 点击右上角头像 → "Account"
- [ ] 滚动到 "API" 部分
- [ ] 点击 "Create New API Token"
- [ ] 下载 `kaggle.json` 文件

### ✅ 步骤 3: 配置 API 密钥（3 分钟）

在 PowerShell 中运行以下命令：

```powershell
# 创建 .kaggle 目录
mkdir $env:USERPROFILE\.kaggle -ErrorAction SilentlyContinue

# 复制 kaggle.json 到该目录
# 将下面的路径替换为你下载 kaggle.json 的实际路径
copy "C:\Downloads\kaggle.json" $env:USERPROFILE\.kaggle\

# 设置文件权限
icacls $env:USERPROFILE\.kaggle\kaggle.json /inheritance:r
icacls $env:USERPROFILE\.kaggle\kaggle.json /grant:r "$env:USERNAME:R"
```

验证配置：
```powershell
kaggle datasets list
```
如果看到数据集列表，说明配置成功！

### ✅ 步骤 4: 检查数据集（1 分钟）

在 Kaggle 网页上搜索：
- Dataset 1: `mar20-1220` (ID: 2748524)
- Dataset 2: `mar20-1` (ID: 5964597)

- [ ] 如果数据集已存在，跳过此步骤
- [ ] 如果数据集不存在，需要先上传数据集（见详细指南）

### ✅ 步骤 5: 准备 Notebook 文件（已完成）

- [x] `yolov26-mar20.ipynb` 文件已准备好

---

## 我可以帮你完成的工作

### 选项 A: 通过 Kaggle API 上传（推荐）

我可以帮你运行以下命令：

```powershell
# 上传 Notebook 到 Kaggle
kaggle kernels push -f yolov26-mar20.ipynb
```

**前提条件**:
- ✅ 你已完成步骤 1-3
- ✅ 你已完成步骤 4（数据集检查）

### 选项 B: 手动上传到 Kaggle 网页

如果你不想使用 API，可以：

1. 访问 [kaggle.com/code](https://www.kaggle.com/code)
2. 点击 "New Notebook"
3. 选择 "Upload" 选项卡
4. 上传 `yolov26-mar20.ipynb` 文件
5. 点击 "Create"

---

## 上传后的配置（需要你在 Kaggle 网页上完成）

### 1. 配置运行环境

打开上传的 Notebook，点击 "Settings"：

- [ ] **Accelerator**: 选择 "GPU T4 x2"
- [ ] **Data Sources**: 添加两个数据集
  - Dataset 1: `mar20-1220` (ID: 2748524)
  - Dataset 2: `mar20-1` (ID: 5964597)
- [ ] **Internet**: 启用（需要下载 YOLOv26 模型）

### 2. 开始运行

- [ ] 点击 "Save Version"
- [ ] 选择 "Save & Run All"
- [ ] 等待运行完成（约 2.5-3.5 小时）

### 3. 下载结果

- [ ] 运行完成后，点击 "Output" 标签页
- [ ] 下载训练好的模型和结果文件

---

## 快速验证脚本

运行以下脚本验证你的准备工作：

```powershell
# 验证脚本
Write-Host "=== Kaggle 准备工作验证 ===" -ForegroundColor Cyan
Write-Host ""

# 检查 API 密钥
if (Test-Path "$env:USERPROFILE\.kaggle\kaggle.json") {
    Write-Host "✅ Kaggle API 密钥已配置" -ForegroundColor Green
} else {
    Write-Host "❌ Kaggle API 密钥未配置" -ForegroundColor Red
    Write-Host "   请完成步骤 2 和 3" -ForegroundColor Yellow
}

# 检查 Notebook 文件
if (Test-Path "yolov26-mar20.ipynb") {
    Write-Host "✅ Notebook 文件存在" -ForegroundColor Green
} else {
    Write-Host "❌ Notebook 文件不存在" -ForegroundColor Red
}

# 测试 API 连接
try {
    $datasets = kaggle datasets list --page 1 --max-size 1 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Kaggle API 连接正常" -ForegroundColor Green
    } else {
        Write-Host "❌ Kaggle API 连接失败" -ForegroundColor Red
    }
} catch {
    Write-Host "❌ Kaggle API 未安装" -ForegroundColor Red
}

Write-Host ""
Write-Host "=== 验证完成 ===" -ForegroundColor Cyan
```

---

## 常见问题

### Q: 我需要安装 Kaggle API 吗？

**A**: 是的，运行：
```powershell
pip install kaggle
```

### Q: 数据集必须上传吗？

**A**: 不一定。如果数据集已经存在于 Kaggle 上（ID: 2748524 和 5964597），可以直接使用。如果不存在，需要先上传。

### Q: 我可以在本地运行吗？

**A**: 可以，但需要：
- 本地有 GPU
- 安装 PyTorch 和 Ultralytics
- 准备好数据集

### Q: 训练需要多长时间？

**A**: 在 Kaggle T4 GPU 上，预计 2.5-3.5 小时（100 epochs）。

---

## 总结

**你需要做的**:
1. ✅ 准备 Kaggle 账户
2. ✅ 获取并配置 API 密钥
3. ✅ 检查数据集是否存在
4. ✅ 在 Kaggle 网页上配置运行环境
5. ✅ 开始运行并等待完成

**我可以帮你做的**:
- ✅ 通过 API 上传 Notebook 文件
- ✅ 提供运行监控和问题排查支持

**准备好后，告诉我你想使用哪种方式上传**:
- 选项 A: 我通过 API 上传（需要你完成步骤 1-3）
- 选项 B: 你手动上传到 Kaggle 网页

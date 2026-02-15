# Kaggle Notebook 上传脚本

$kagglePath = Get-ChildItem -Path "$env:LOCALAPPDATA\*" -Recurse -Filter "kaggle.exe" -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty FullName

Write-Host "========================================"
Write-Host "Kaggle Notebook 上传"
Write-Host "========================================"
Write-Host ""

if (-not $kagglePath) {
    Write-Host "未找到 kaggle.exe"
    Write-Host "请先安装 Kaggle CLI: pip install kaggle"
    exit 1
}

Write-Host "找到 kaggle.exe: $kagglePath"
Write-Host ""

if (-not (Test-Path "$env:USERPROFILE\.kaggle\kaggle.json")) {
    Write-Host "Kaggle API 密钥未配置"
    Write-Host "请按照以下步骤配置:"
    Write-Host "1. 访问 https://www.kaggle.com"
    Write-Host "2. 点击右上角头像 -> Account"
    Write-Host "3. 滚动到 API 部分，点击 Create New API Token"
    Write-Host "4. 下载 kaggle.json 文件"
    Write-Host "5. 复制到: $env:USERPROFILE\.kaggle\"
    exit 1
}

Write-Host "Kaggle API 密钥已配置"
Write-Host ""

$notebookFile = "yolov26-mar20.ipynb"
if (-not (Test-Path $notebookFile)) {
    Write-Host "Notebook 文件不存在: $notebookFile"
    exit 1
}

Write-Host "Notebook 文件存在: $notebookFile"
Write-Host ""

Write-Host "========================================"
Write-Host "正在上传 Notebook 到 Kaggle..."
Write-Host "========================================"
Write-Host ""

try {
    & $kagglePath kernels push -f $notebookFile

    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "========================================"
        Write-Host "Notebook 上传成功！"
        Write-Host "========================================"
        Write-Host ""
        Write-Host "下一步操作:"
        Write-Host "1. 访问 Kaggle 网页查看上传的 Notebook"
        Write-Host "2. 点击 Settings 配置运行环境"
        Write-Host "3. 添加数据源: mar20-1220 (ID: 2748524)"
        Write-Host "4. 添加数据源: mar20-1 (ID: 5964597)"
        Write-Host "5. 选择 GPU: GPU T4 x2"
        Write-Host "6. 启用网络访问"
        Write-Host "7. 点击 Save Version -> Save and Run All"
        Write-Host ""
    } else {
        Write-Host ""
        Write-Host "Notebook 上传失败"
        Write-Host "错误代码: $LASTEXITCODE"
        Write-Host ""
        Write-Host "可能的原因:"
        Write-Host "- API 密钥无效或已过期"
        Write-Host "- 网络连接问题"
        Write-Host "- Notebook 文件格式错误"
        Write-Host ""
        Write-Host "解决方法:"
        Write-Host "1. 重新生成 API 密钥"
        Write-Host "2. 检查网络连接"
        Write-Host "3. 验证 Notebook 文件格式"
    }
} catch {
    Write-Host ""
    Write-Host "上传过程中发生错误"
    Write-Host "错误信息: $_"
    Write-Host ""
}

Write-Host "========================================"
Write-Host "脚本执行完成"
Write-Host "========================================"

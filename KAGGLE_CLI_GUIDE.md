# Kaggle 命令行连接和控制指南

## 概述

本指南介绍如何通过命令行直接连接、控制和管理 Kaggle 平台，包括：
- 认证和登录
- 数据集管理
- Notebook 管理
- 竞赛管理
- 模型管理

---

## 一、安装和配置

### 1.1 安装 Kaggle CLI

```bash
# 使用 pip 安装
pip install kaggle

# 验证安装
kaggle --version

# 预期输出
# Kaggle CLI 1.7.4.5
```

### 1.2 配置 API 密钥

#### 步骤 1: 获取 API 密钥

1. 访问 [kaggle.com](https://www.kaggle.com)
2. 登录账户
3. 点击右上角头像 → "Account"
4. 滚动到 "API" 部分
5. 点击 "Create New API Token"
6. 下载 `kaggle.json` 文件

#### 步骤 2: 配置 API 密钥

**Windows 系统**:
```powershell
# 创建 .kaggle 目录
mkdir $env:USERPROFILE\.kaggle -ErrorAction SilentlyContinue

# 复制 kaggle.json 到该目录
copy "C:\Downloads\kaggle.json" $env:USERPROFILE\.kaggle\

# 设置文件权限（只读）
icacls $env:USERPROFILE\.kaggle\kaggle.json /inheritance:r
icacls $env:USERPROFILE\.kaggle\kaggle.json /grant:r "$env:USERNAME:R"
```

**Linux/Mac 系统**:
```bash
# 创建 .kaggle 目录
mkdir -p ~/.kaggle

# 复制 kaggle.json 到该目录
cp ~/Downloads/kaggle.json ~/.kaggle/

# 设置文件权限（只读）
chmod 600 ~/.kaggle/kaggle.json
```

#### 步骤 3: 验证配置

```bash
# 测试连接
kaggle datasets list

# 如果成功，会显示数据集列表
# 如果失败，会显示认证错误
```

---

## 二、常用命令

### 2.1 认证命令

```bash
# 查看当前登录状态
kaggle config view

# 查看配置文件位置
kaggle config path

# 设置代理（如果需要）
kaggle config proxy http://proxy.example.com:8080
```

### 2.2 数据集命令

```bash
# 列出所有数据集
kaggle datasets list

# 搜索数据集
kaggle datasets list -s "YOLO"

# 查看数据集详情
kaggle datasets metadata -d <dataset-name>

# 创建新数据集
kaggle datasets create -p <dataset-folder> -u <dataset-title> -r <readme-file>

# 更新数据集版本
kaggle datasets version -p <dataset-folder> -m "Update description" -d <dataset-name>

# 下载数据集
kaggle datasets download -d <dataset-name> -p <download-path>

# 删除数据集
kaggle datasets delete -d <dataset-name>
```

### 2.3 Notebook 命令

```bash
# 列出所有 Notebooks
kaggle kernels list

# 搜索 Notebooks
kaggle kernels list -s "YOLO"

# 查看 Notebook 详情
kaggle kernels output -u <username>/<kernel-name>

# 推送（上传）Notebook
kaggle kernels push -f <notebook-file.ipynb>

# 推送 Notebook 到指定目录
kaggle kernels push -f <notebook-file.ipynb> -p <path>

# 下载 Notebook
kaggle kernels pull -u <username>/<kernel-name> -p <output-path>

# 删除 Notebook
kaggle kernels delete -u <username>/<kernel-name>

# 运行 Notebook
kaggle kernels run -u <username>/<kernel-name>
```

### 2.4 竞赛命令

```bash
# 列出所有竞赛
kaggle competitions list

# 查看竞赛详情
kaggle competitions files -c <competition-name>

# 下载竞赛文件
kaggle competitions download -c <competition-name> -p <download-path>

# 提交结果
kaggle competitions submit -c <competition-name> -f <submission-file.csv>

# 查看排行榜
kaggle competitions leaderboard -c <competition-name>
```

### 2.5 模型命令

```bash
# 列出所有模型
kaggle models list

# 创建新模型
kaggle models init -p <model-folder> -t <model-title>

# 上传模型版本
kaggle models version -p <model-folder> -m "Version 1.0"

# 下载模型
kaggle models download -m <model-name> -v <version> -p <download-path>
```

---

## 三、高级操作

### 3.1 批量操作

```bash
# 批量下载数据集
kaggle datasets download -d dataset1 dataset2 dataset3

# 批量下载竞赛文件
kaggle competitions download -c comp1 comp2 comp3

# 使用通配符
kaggle datasets list -s "YOLO*"
```

### 3.2 文件管理

```bash
# 查看文件大小
kaggle datasets status -d <dataset-name>

# 查看文件列表
kaggle datasets files -d <dataset-name>

# 删除特定文件
kaggle datasets files -d <dataset-name> -d <file-name>
```

### 3.3 代理设置

```bash
# 设置 HTTP 代理
kaggle config proxy http://proxy.example.com:8080

# 设置 HTTPS 代理
kaggle config proxy https://proxy.example.com:8080

# 清除代理
kaggle config proxy none
```

---

## 四、实际应用示例

### 4.1 上传 YOLOv26 Notebook

```bash
# 查找 kaggle.exe（Windows）
$kagglePath = Get-ChildItem -Path "$env:LOCALAPPDATA\*" -Recurse -Filter "kaggle.exe" | Select-Object -First 1 -ExpandProperty FullName

# 上传 Notebook
& $kagglePath kernels push -f "yolov26-mar20-obb.ipynb"

# 或者使用绝对路径
& $kagglePath kernels push -f "G:\Codes\YoloV26\core\yolov26-mar20-obb.ipynb"
```

### 4.2 下载训练结果

```bash
# 下载模型权重
kaggle kernels output -u jsxyhelu/yolov26-mar20-obb -p ./results

# 下载数据集
kaggle datasets download -d mar20-obb-test -p ./datasets

# 下载竞赛数据
kaggle competitions download -c titanic -p ./titanic
```

### 4.3 提交竞赛结果

```bash
# 提交预测结果
kaggle competitions submit -c titanic -f submission.csv -m "First submission"

# 提交多个文件
kaggle competitions submit -c titanic -f submission.csv -f additional_data.csv
```

---

## 五、故障排除

### 5.1 认证问题

**问题**: `401 - Unauthorized`

**原因**: API 密钥无效或已过期

**解决方案**:
```bash
# 重新生成 API 密钥
# 1. 访问 kaggle.com
# 2. Account → API
# 3. Create New API Token
# 4. 下载新的 kaggle.json
# 5. 替换旧的 kaggle.json

# 验证新密钥
kaggle datasets list
```

### 5.2 连接问题

**问题**: `Connection timeout` 或 `Network unreachable`

**原因**: 网络连接问题

**解决方案**:
```bash
# 设置代理
kaggle config proxy http://proxy.example.com:8080

# 增加超时时间
kaggle --timeout 300 datasets list

# 检查网络连接
ping kaggle.com
```

### 5.3 路径问题

**问题**: `No such file or directory`

**原因**: 文件路径错误

**解决方案**:
```bash
# 使用绝对路径
kaggle kernels push -f "C:\Full\Path\To\notebook.ipynb"

# 使用正斜杠（Windows）
kaggle kernels push -f "C:/Full/Path/To/notebook.ipynb"

# 引号包含空格的路径
kaggle kernels push -f "C:\My Files\notebook.ipynb"
```

### 5.4 权限问题

**问题**: `Permission denied`

**原因**: 文件权限不正确

**解决方案**:
```bash
# Windows: 设置只读权限
icacls ~/.kaggle/kaggle.json /inheritance:r
icacls ~/.kaggle/kaggle.json /grant:r "$env:USERNAME:R"

# Linux/Mac: 设置只读权限
chmod 600 ~/.kaggle/kaggle.json

# 验证权限
ls -la ~/.kaggle/kaggle.json
```

---

## 六、自动化脚本

### 6.1 PowerShell 自动上传脚本

```powershell
# auto-upload-kaggle.ps1

# 查找 kaggle.exe
$kagglePath = Get-ChildItem -Path "$env:LOCALAPPDATA\*" -Recurse -Filter "kaggle.exe" | Select-Object -First 1 -ExpandProperty FullName

# 定义要上传的文件
$notebookFile = "G:\Codes\YoloV26\core\yolov26-mar20-obb.ipynb"

# 验证文件存在
if (-not (Test-Path $notebookFile)) {
    Write-Host "❌ Notebook 文件不存在: $notebookFile" -ForegroundColor Red
    exit 1
}

# 验证 API 密钥
if (-not (Test-Path "$env:USERPROFILE\.kaggle\kaggle.json")) {
    Write-Host "❌ Kaggle API 密钥未配置" -ForegroundColor Red
    Write-Host "请先配置 API 密钥" -ForegroundColor Yellow
    exit 1
}

# 上传 Notebook
Write-Host "正在上传 Notebook..." -ForegroundColor Cyan
& $kagglePath kernels push -f $notebookFile

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ 上传成功！" -ForegroundColor Green
    Write-Host "访问: https://www.kaggle.com/code" -ForegroundColor White
} else {
    Write-Host "❌ 上传失败，错误代码: $LASTEXITCODE" -ForegroundColor Red
}
```

### 6.2 Python 自动化脚本

```python
# auto_upload_kaggle.py

import subprocess
import os
import sys

def upload_to_kaggle(notebook_path):
    """
    上传 Notebook 到 Kaggle
    """
    # 查找 kaggle.exe
    kaggle_path = find_kaggle_exe()
    
    if not kaggle_path:
        print("❌ 未找到 kaggle.exe")
        return False
    
    # 验证文件存在
    if not os.path.exists(notebook_path):
        print(f"❌ Notebook 文件不存在: {notebook_path}")
        return False
    
    # 验证 API 密钥
    api_key_path = os.path.expanduser("~/.kaggle/kaggle.json")
    if not os.path.exists(api_key_path):
        print("❌ Kaggle API 密钥未配置")
        return False
    
    # 上传 Notebook
    print(f"正在上传: {notebook_path}")
    try:
        result = subprocess.run(
            [kaggle_path, "kernels", "push", "-f", notebook_path],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("✅ 上传成功！")
            print("访问: https://www.kaggle.com/code")
            return True
        else:
            print(f"❌ 上传失败，错误代码: {result.returncode}")
            if result.stderr:
                print(f"错误: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 上传过程中发生错误: {e}")
        return False

def find_kaggle_exe():
    """
    查找 kaggle.exe 的路径
    """
    import glob
    
    # 搜索常见位置
    search_paths = [
        os.path.expanduser("~/AppData/Local/Packages/PythonSoftwareFoundation.Python.3.*/LocalCache/local-packages/Python3*/Scripts"),
        os.path.expanduser("~/AppData/Roaming/Python/Python3*/Scripts"),
        os.path.expanduser("~/AppData/Local/Programs/Python/Python3*/Scripts"),
    ]
    
    for search_path in search_paths:
        if os.path.exists(search_path):
            kaggle_exe = os.path.join(search_path, "kaggle.exe")
            if os.path.exists(kaggle_exe):
                return kaggle_exe
    
    # 全局搜索
    for drive in ["C:", "D:", "E:", "F:", "G:"]:
        for root, dirs, files in os.walk(f"{drive}\\"):
            if "kaggle.exe" in files:
                return os.path.join(root, "kaggle.exe")
    
    return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python auto_upload_kaggle.py <notebook-file>")
        sys.exit(1)
    
    notebook_path = sys.argv[1]
    success = upload_to_kaggle(notebook_path)
    sys.exit(0 if success else 1)
```

### 6.3 使用方法

```bash
# 使用 PowerShell 脚本
powershell -ExecutionPolicy Bypass -File auto-upload-kaggle.ps1 "G:\Codes\YoloV26\core\yolov26-mar20-obb.ipynb"

# 使用 Python 脚本
python auto_upload_kaggle.py "G:\Codes\YoloV26\core\yolov26-mar20-obb.ipynb"

# 直接使用 kaggle 命令
kaggle kernels push -f "G:\Codes\YoloV26\core\yolov26-mar20-obb.ipynb"
```

---

## 七、最佳实践

### 7.1 安全建议

1. **保护 API 密钥**
   - 不要将 `kaggle.json` 提交到版本控制
   - 定期更新 API 密钥
   - 使用只读权限

2. **验证操作**
   - 在上传前验证文件存在
   - 在删除前确认操作
   - 使用 `-n` 或 `--dry-run` 选项测试命令

3. **使用绝对路径**
   - 避免相对路径问题
   - 使用正斜杠或双反斜杠
   - 引号包含空格的路径

### 7.2 效率建议

1. **批量操作**
   - 一次性下载多个文件
   - 使用通配符搜索
   - 避免重复的网络请求

2. **缓存利用**
   - Kaggle CLI 会缓存部分数据
   - 利用缓存减少网络请求
   - 清除缓存：`kaggle config clear-cache`

3. **并行操作**
   - 使用多个终端窗口并行操作
   - 使用脚本自动化批量任务

---

## 八、快速参考

### 8.1 常用命令速查

```bash
# 认证
kaggle config view
kaggle config path

# 数据集
kaggle datasets list
kaggle datasets download -d <name>
kaggle datasets create -p <folder>

# Notebook
kaggle kernels list
kaggle kernels push -f <file>
kaggle kernels pull -u <user>/<name>

# 竞赛
kaggle competitions list
kaggle competitions download -c <name>
kaggle competitions submit -c <name> -f <file>
```

### 8.2 参数说明

| 参数 | 说明 | 示例 |
|------|------|------|
| `-d` | 数据集名称 | `-d mar20-obb-test` |
| `-u` | 用户/内核名称 | `-u jsxyhelu/yolov26-mar20-obb` |
| `-p` | 路径 | `-p ./output` |
| `-f` | 文件 | `-f notebook.ipynb` |
| `-m` | 消息 | `-m "Update description"` |
| `-s` | 搜索 | `-s "YOLO"` |
| `-q` | 安静模式 | `-q` |

---

## 九、总结

### 主要功能

✅ **认证管理**: 配置和验证 API 密钥
✅ **数据集管理**: 上传、下载、更新数据集
✅ **Notebook 管理**: 推送、下载、运行 Notebook
✅ **竞赛参与**: 下载、提交竞赛结果
✅ **模型管理**: 上传、下载模型版本
✅ **自动化支持**: PowerShell 和 Python 脚本
✅ **故障排除**: 常见问题和解决方案

### 使用流程

1. **安装和配置**: 安装 CLI，配置 API 密钥
2. **验证连接**: 测试连接是否正常
3. **执行操作**: 使用命令行执行所需操作
4. **监控结果**: 查看操作结果和输出
5. **故障排除**: 遇到问题时参考故障排除部分

---

**文档版本**: 1.0
**创建日期**: 2026-02-15
**作者**: jsxyhelu(AI赋能)
**最后更新**: 2026-02-15

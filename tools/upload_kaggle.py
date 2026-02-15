import subprocess
import sys
import os

# 查找 kaggle.exe
kaggle_path = None
search_paths = [
    os.path.expanduser("~/AppData/Local/Packages/PythonSoftwareFoundation.Python.3.9_qbz5n2kfra8p0/LocalCache/local-packages/Python39/Scripts"),
    os.path.expanduser("~/AppData/Roaming/Python/Python39/Scripts"),
]

for path in search_paths:
    if os.path.exists(path):
        kaggle_exe = os.path.join(path, "kaggle.exe")
        if os.path.exists(kaggle_exe):
            kaggle_path = kaggle_exe
            break

# 如果没找到，尝试全局搜索
if not kaggle_path:
    for root, dirs, files in os.walk(os.path.expanduser("~/AppData")):
        if "kaggle.exe" in files:
            kaggle_path = os.path.join(root, "kaggle.exe")
            break

print("=" * 60)
print("Kaggle Notebook 上传")
print("=" * 60)
print()

if not kaggle_path:
    print("未找到 kaggle.exe")
    print("请先安装 Kaggle CLI: pip install kaggle")
    sys.exit(1)

print(f"找到 kaggle.exe: {kaggle_path}")
print()

# 检查 API 密钥
api_key_path = os.path.expanduser("~/.kaggle/kaggle.json")
if not os.path.exists(api_key_path):
    print("Kaggle API 密钥未配置")
    print("请按照以下步骤配置:")
    print("1. 访问 https://www.kaggle.com")
    print("2. 点击右上角头像 -> Account")
    print("3. 滚动到 API 部分，点击 Create New API Token")
    print("4. 下载 kaggle.json 文件")
    print("5. 复制到: ~/.kaggle/")
    sys.exit(1)

print("Kaggle API 密钥已配置")
print()

# 检查 Notebook 文件
notebook_file = "yolov26-mar20.ipynb"
if not os.path.exists(notebook_file):
    print(f"Notebook 文件不存在: {notebook_file}")
    sys.exit(1)

print(f"Notebook 文件存在: {notebook_file}")
print()

# 上传 Notebook
print("=" * 60)
print("正在上传 Notebook 到 Kaggle...")
print("=" * 60)
print()

try:
    # 使用 subprocess 执行 kaggle 命令
    # 正确的命令格式: kaggle kernels push <notebook-file>
    result = subprocess.run(
        [kaggle_path, "kernels", "push", notebook_file],
        capture_output=True,
        text=True,
        cwd=os.getcwd()
    )
    
    print(result.stdout)
    
    if result.stderr:
        print("错误输出:", file=sys.stderr)
        print(result.stderr, file=sys.stderr)
    
    if result.returncode == 0:
        print()
        print("=" * 60)
        print("Notebook 上传成功！")
        print("=" * 60)
        print()
        print("下一步操作:")
        print("1. 访问 Kaggle 网页查看上传的 Notebook")
        print("2. 点击 Settings 配置运行环境")
        print("3. 添加数据源: mar20-1220 (ID: 2748524)")
        print("4. 添加数据源: mar20-1 (ID: 5964597)")
        print("5. 选择 GPU: GPU T4 x2")
        print("6. 启用网络访问")
        print("7. 点击 Save Version -> Save and Run All")
        print()
    else:
        print()
        print("Notebook 上传失败")
        print(f"错误代码: {result.returncode}")
        print()
        print("可能的原因:")
        print("- API 密钥无效或已过期")
        print("- 网络连接问题")
        print("- Notebook 文件格式错误")
        print("- 命令格式错误")
        print()
        print("解决方法:")
        print("1. 重新生成 API 密钥")
        print("2. 检查网络连接")
        print("3. 验证 Notebook 文件格式")
        print("4. 尝试手动上传到 Kaggle 网页")
        
except Exception as e:
    print()
    print("上传过程中发生错误")
    print(f"错误信息: {e}")
    print()

print("=" * 60)
print("脚本执行完成")
print("=" * 60)

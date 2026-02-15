import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('yolov11-mar20.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

# 提取元数据
metadata = nb.get('metadata', {})
kernelspec = metadata.get('kernelspec', {})
language_info = metadata.get('language_info', {})
kaggle_info = metadata.get('kaggle', {})

# 提取所有单元格
cells = nb.get('cells', [])

print("="*100)
print("YOLOv11-mar20.ipynb 完整归纳文档")
print("="*100)
print()

# 1. 基本信息
print("一、基本信息")
print("-"*100)
print(f"Notebook 格式版本: {nb.get('nbformat')}.{nb.get('nbformat_minor')}")
print(f"Python 版本: {language_info.get('version', 'N/A')}")
print(f"内核: {kernelspec.get('display_name', 'N/A')} ({kernelspec.get('name', 'N/A')})")
print(f"总单元格数: {len(cells)}")
print()

# 2. Kaggle 环境信息
print("二、Kaggle 环境配置")
print("-"*100)
print(f"GPU 加速器: {kaggle_info.get('accelerator', 'N/A')}")
print(f"GPU 启用: {kaggle_info.get('isGpuEnabled', 'N/A')}")
print(f"网络访问: {kaggle_info.get('isInternetEnabled', 'N/A')}")
print(f"Docker 镜像版本: {kaggle_info.get('dockerImageVersionId', 'N/A')}")
print(f"数据源数量: {len(kaggle_info.get('dataSources', []))}")
for i, ds in enumerate(kaggle_info.get('dataSources', []), 1):
    print(f"  数据源 {i}: Dataset ID {ds.get('datasetId')}, Version {ds.get('datasetVersionId')}")
print()

# 3. 单元格详细内容
print("三、单元格详细内容")
print("="*100)
print()

for i, cell in enumerate(cells, 1):
    cell_type = cell['cell_type'].upper()
    source = cell.get('source', [])
    if isinstance(source, list):
        content = ''.join(source)
    else:
        content = source
    
    print(f"单元格 {i} [{cell_type}]")
    print("-"*100)
    print(content.strip())
    print()
    
    # 输出信息
    outputs = cell.get('outputs', [])
    if outputs:
        print("输出:")
        for output in outputs:
            if 'text' in output:
                text = output['text']
                if isinstance(text, list):
                    text = ''.join(text)
                if len(text) > 200:
                    print(f"  {text[:200]}...")
                else:
                    print(f"  {text}")
            elif 'data' in output:
                print("  [数据输出]")
        print()
    print("="*100)
    print()

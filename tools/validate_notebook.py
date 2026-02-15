import json

print("验证 YOLOv26-mar20.ipynb 文件...")
print("="*80)

try:
    with open('yolov26-mar20.ipynb', 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    print("✅ JSON 格式验证通过")
    print()
    
    # 验证元数据
    metadata = nb.get('metadata', {})
    print("元数据验证:")
    print(f"  - Notebook 格式: {nb.get('nbformat')}.{nb.get('nbformat_minor')}")
    print(f"  - Python 版本: {metadata.get('language_info', {}).get('version')}")
    print(f"  - GPU: {metadata.get('kaggle', {}).get('accelerator')}")
    print()
    
    # 验证单元格
    cells = nb.get('cells', [])
    print(f"单元格统计: 共 {len(cells)} 个单元格")
    print()
    
    code_cells = 0
    markdown_cells = 0
    
    for i, cell in enumerate(cells, 1):
        cell_type = cell['cell_type']
        if cell_type == 'code':
            code_cells += 1
            source = cell.get('source', [])
            if isinstance(source, list):
                content = ''.join(source)
            else:
                content = source
            
            # 检查是否包含 YOLOv26
            if 'yolo26' in content.lower():
                print(f"  ✅ 单元格 {i} (CODE): 包含 YOLOv26 引用")
            elif 'yolo11' in content.lower():
                print(f"  ⚠️  单元格 {i} (CODE): 仍包含 YOLOv11 引用")
        elif cell_type == 'markdown':
            markdown_cells += 1
    
    print()
    print(f"  - Code 单元格: {code_cells}")
    print(f"  - Markdown 单元格: {markdown_cells}")
    print()
    
    # 检查关键训练命令
    print("关键命令检查:")
    for i, cell in enumerate(cells, 1):
        if cell['cell_type'] == 'code':
            source = cell.get('source', [])
            if isinstance(source, list):
                content = ''.join(source)
            else:
                content = source
            
            if 'yolo task=detect' in content:
                if 'yolo26s.pt' in content:
                    print(f"  ✅ 训练命令使用 YOLOv26s 模型")
                elif 'yolo11s.pt' in content:
                    print(f"  ❌ 训练命令仍使用 YOLOv11s 模型")
                break
    
    print()
    print("="*80)
    print("✅ 验证完成！")
    
except json.JSONDecodeError as e:
    print(f"❌ JSON 格式错误: {e}")
except Exception as e:
    print(f"❌ 验证失败: {e}")

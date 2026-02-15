import json
import sys

# 读取 YOLOv11 OBB notebook
input_file = 'core/yolov11-mar20-obb.ipynb'
output_file = 'core/yolov26-mar20-obb.ipynb'

print(f"读取文件: {input_file}")

with open(input_file, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

print(f"总单元格数: {len(notebook['cells'])}")

# 修改元数据
notebook['metadata']['kernelspec']['display_name'] = 'Python 3 (YOLOv26 OBB)'
notebook['metadata']['kernelspec']['name'] = 'python3'

# 修改单元格内容
for i, cell in enumerate(notebook['cells']):
    if cell['cell_type'] == 'code':
        source = cell['source']
        if isinstance(source, list):
            source = ''.join(source)
        
        # 替换 yolo11 为 yolo26
        if 'yolo11' in source.lower():
            source = source.replace('yolo11', 'yolo26')
            cell['source'] = source
            print(f"单元格 {i+1}: 替换 yolo11 -> yolo26")
        
        # 替换 YOLOv11 为 YOLOv26
        if 'YOLOv11' in source:
            source = source.replace('YOLOv11', 'YOLOv26')
            cell['source'] = source
            print(f"单元格 {i+1}: 替换 YOLOv11 -> YOLOv26")

# 保存修改后的 notebook
print(f"\n保存文件: {output_file}")

with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=2, ensure_ascii=False)

print("✅ YOLOv26 OBB notebook 创建成功！")
print(f"\n文件位置: {output_file}")
print(f"总单元格数: {len(notebook['cells'])}")
print("\n主要修改:")
print("- yolo11 -> yolo26")
print("- YOLOv11 -> YOLOv26")
print("- 保持 OBB 格式训练")
print("- 使用 clearml 实验跟踪")

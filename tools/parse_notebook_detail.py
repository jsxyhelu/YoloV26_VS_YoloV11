import json

with open('yolov11-mar20.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

print(f'总单元格数: {len(nb["cells"])}')
print('\n' + '='*80 + '\n')

for i, cell in enumerate(nb['cells']):
    cell_type = cell['cell_type']
    source = cell.get('source', [])
    if isinstance(source, list):
        content = ''.join(source)
    else:
        content = source
    
    print(f'单元格 {i+1} ({cell_type.upper()}):')
    print('-'*80)
    print(content)
    print('-'*80 + '\n')

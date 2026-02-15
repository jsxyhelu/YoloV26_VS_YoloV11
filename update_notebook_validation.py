import json

# 读取原始 Notebook
with open('core/yolov26-mar20-obb.ipynb', 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# 创建新的验证单元格
new_cell = {
    "cell_type": "code",
    "source": [
        "# 单元格 8.5: 数据集验证（重要！）\n",
        "# 在训练前验证数据集结构和标注文件，避免 \"no labels found\" 警告\n",
        "\n",
        "import os\n",
        "import yaml\n",
        "\n",
        "dataset_path = \"/kaggle/working/datasets/mar20-obb-test\"\n",
        "\n",
        "print(\"=== 数据集验证 ===\")\n",
        "\n",
        "# 1. 检查目录结构\n",
        "required_dirs = [\"train\", \"val\"]\n",
        "for dir_name in required_dirs:\n",
        "    dir_path = os.path.join(dataset_path, dir_name)\n",
        "    if os.path.exists(dir_path):\n",
        "        print(f\"✅ {dir_name}/ 目录存在\")\n",
        "    else:\n",
        "        print(f\"❌ {dir_name}/ 目录不存在\")\n",
        "\n",
        "# 2. 检查标注文件\n",
        "for dir_name in [\"train\", \"val\"]:\n",
        "    labels_dir = os.path.join(dataset_path, dir_name, \"labels\")\n",
        "    if os.path.exists(labels_dir):\n",
        "        label_files = [f for f in os.listdir(labels_dir) if f.endswith('.txt')]\n",
        "        print(f\"✅ {dir_name}/labels/ 包含 {len(label_files)} 个标注文件\")\n",
        "        if len(label_files) > 0:\n",
        "            # 显示前几个标注文件的内容\n",
        "            print(f\"\\n=== {dir_name} 标注文件示例 ===\")\n",
        "            sample_files = label_files[:3]\n",
        "            for label_file in sample_files:\n",
        "                label_path = os.path.join(labels_dir, label_file)\n",
        "                with open(label_path, 'r') as f:\n",
        "                    lines = f.readlines()\n",
        "                    if lines:\n",
        "                        first_line = lines[0].strip()\n",
        "                        parts = first_line.split()\n",
        "                        print(f\"{label_file}: {len(parts)} 个值\")\n",
        "                        if len(parts) >= 9:  # OBB 格式: class + 8 coordinates\n",
        "                            print(\"  ✅ OBB 格式正确\")\n",
        "                        else:\n",
        "                            print(f\"  ❌ 格式错误，期望 9 个值，实际 {len(parts)} 个\")\n",
        "    else:\n",
        "        print(f\"❌ {dir_name}/labels/ 目录不存在\")\n",
        "\n",
        "# 3. 检查配置文件\n",
        "config_file = os.path.join(dataset_path, \"mar20-obb-test-2.yaml\")\n",
        "if os.path.exists(config_file):\n",
        "    with open(config_file, 'r') as f:\n",
        "        config = yaml.safe_load(f)\n",
        "    print(f\"\\n=== 配置文件验证 ===\")\n",
        "    print(f\"数据集路径: {config.get('path')}\")\n",
        "    print(f\"训练集路径: {config.get('train')}\")\n",
        "    print(f\"验证集路径: {config.get('val')}\")\n",
        "    print(f\"类别数量: {config.get('nc')}\")\n",
        "    print(f\"OBB 格式: {config.get('obb', False)}\")\n",
        "    \n",
        "    # 检查配置文件中的路径是否正确\n",
        "    if config.get('path') and not config.get('path').startswith('/'):\n",
        "        print(\"\\n⚠️  配置文件使用相对路径，建议使用绝对路径\")\n",
        "else:\n",
        "    print(f\"❌ 配置文件不存在: {config_file}\")\n",
        "\n",
        "print(\"\\n=== 验证完成 ===\")\n",
        "print(\"如果所有检查都通过，可以开始训练\")\n",
        "print(\"如果发现问题，请先解决再运行训练\")\n"
    ],
    "metadata": {
        "trusted": True
    },
    "outputs": [],
    "execution_count": None
}

# 在单元格 8 之后插入新单元格
notebook['cells'].insert(8, new_cell)

# 更新后续单元格的编号
for i in range(len(notebook['cells'])):
    cell = notebook['cells'][i]
    if cell['cell_type'] == 'code' and cell['source']:
        source = cell['source']
        if isinstance(source, list):
            for j, line in enumerate(source):
                if line.startswith('# 单元格 9:'):
                    source[j] = '# 单元格 10: 开始训练 YOLOv26 OBB 模型'
                    cell['source'] = source
                    break
    if cell['cell_type'] == 'markdown' and cell['source']:
        source = cell['source']
        if isinstance(source, list):
            for j, line in enumerate(source):
                if '### 单元格 9 说明' in line:
                    source[j] = '### 单元格 10 说明'
                    cell['source'] = source
                    break

# 保存更新后的 Notebook
with open('core/yolov26-mar20-obb.ipynb', 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=2, ensure_ascii=False)

print("✅ Notebook 已更新")
print("✅ 添加了数据集验证单元格（单元格 8.5）")
print("✅ 更新了后续单元格编号")

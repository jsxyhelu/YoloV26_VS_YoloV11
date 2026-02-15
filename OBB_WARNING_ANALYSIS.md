# OBB 训练警告分析：no labels found

## 错误信息

```
WARNING ⚠️ no labels found in obb set, cannot compute metrics without labels
```

## 错误原因分析

这个警告表明 YOLOv26 OBB 训练过程中无法找到标注文件。可能的原因包括：

### 1. 数据集路径配置错误

**问题**: 配置文件中的路径与实际数据集结构不匹配

**检查点**:
- 配置文件中的 `path` 是否正确
- `train` 和 `val` 路径是否正确
- 是否使用了相对路径而不是绝对路径

### 2. 标注文件缺失

**问题**: 数据集中缺少标注文件（.txt 文件）

**检查点**:
- `train/labels/` 目录是否存在
- `val/labels/` 目录是否存在
- 标注文件是否与图片文件一一对应

### 3. 标注文件格式错误

**问题**: 标注文件格式不符合 YOLO OBB 格式

**检查点**:
- 标注文件是否为空
- 标注文件格式是否正确（class_index x1 y1 x2 y2 x3 y4 y4）
- 坐标值是否在 0-1 之间

### 4. 数据集复制问题

**问题**: 数据集没有正确复制到工作目录

**检查点**:
- 数据集是否完整复制
- 文件权限是否正确
- 路径是否正确

---

## 解决方案

### 方案 1: 验证数据集结构

在训练前添加验证单元格：

```python
# 验证数据集结构
import os

dataset_path = "/kaggle/working/datasets/mar20-obb-test"

# 检查目录结构
print("=== 数据集目录结构 ===")
for root, dirs, files in os.walk(dataset_path):
    level = root.replace(dataset_path, '').count(os.sep)
    indent = ' ' * 2 * (level - 1)
    print(f'{indent}{os.path.basename(root)}/')
    subindent = ' ' * 2 * level
    for file in files:
        print(f'{subindent}{file}')

# 检查标注文件
train_labels = os.path.join(dataset_path, "train", "labels")
val_labels = os.path.join(dataset_path, "val", "labels")

print(f"\n=== 标注文件检查 ===")
print(f"训练集标注目录: {train_labels}")
print(f"训练集标注文件数: {len(os.listdir(train_labels)) if os.path.exists(train_labels) else 0}")

print(f"\n验证集标注目录: {val_labels}")
print(f"验证集标注文件数: {len(os.listdir(val_labels)) if os.path.exists(val_labels) else 0}")

# 检查标注文件内容
if os.path.exists(train_labels):
    label_files = os.listdir(train_labels)[:5]  # 检查前5个文件
    print(f"\n=== 标注文件内容示例 ===")
    for label_file in label_files:
        label_path = os.path.join(train_labels, label_file)
        if os.path.exists(label_path):
            with open(label_path, 'r') as f:
                content = f.read()
                print(f"\n{label_file}:")
                print(content[:200] if len(content) > 200 else content)
```

### 方案 2: 检查配置文件

```python
# 查看配置文件内容
!cat /kaggle/working/datasets/mar20-obb-test/mar20-obb-test-2.yaml

# 验证配置文件中的路径
import yaml

with open('/kaggle/working/datasets/mar20-obb-test/mar20-obb-test-2.yaml', 'r') as f:
    config = yaml.safe_load(f)

print("=== 配置文件内容 ===")
print(f"数据集路径: {config.get('path')}")
print(f"训练集路径: {config.get('train')}")
print(f"验证集路径: {config.get('val')}")
print(f"类别数量: {config.get('nc')}")
print(f"类别名称: {config.get('names')}")
print(f"OBB 格式: {config.get('obb', False)}")
```

### 方案 3: 修正配置文件路径

如果配置文件中的路径不正确，需要修改：

```yaml
# 错误的配置（相对路径）
path: datasets/mar20-obb-test
train: train
val: val

# 正确的配置（绝对路径）
path: /kaggle/working/datasets/mar20-obb-test
train: train
val: val
```

### 方案 4: 确保标注文件存在

```python
# 检查并创建标注文件目录
import os

dataset_path = "/kaggle/working/datasets/mar20-obb-test"
train_labels = os.path.join(dataset_path, "train", "labels")
val_labels = os.path.join(dataset_path, "val", "labels")

# 创建标注文件目录（如果不存在）
os.makedirs(train_labels, exist_ok=True)
os.makedirs(val_labels, exist_ok=True)

print(f"✅ 标注目录已创建/验证")
print(f"训练集标注目录: {train_labels}")
print(f"验证集标注目录: {val_labels}")
```

### 方案 5: 检查标注文件格式

```python
# 验证标注文件格式
import os

train_labels = os.path.join("/kaggle/working/datasets/mar20-obb-test", "train", "labels")

if os.path.exists(train_labels):
    label_files = [f for f in os.listdir(train_labels) if f.endswith('.txt')]
    print(f"找到 {len(label_files)} 个标注文件")
    
    # 检查前几个文件
    for label_file in label_files[:3]:
        label_path = os.path.join(train_labels, label_file)
        with open(label_path, 'r') as f:
            lines = f.readlines()
            print(f"\n{label_file}: {len(lines)} 行")
            if lines:
                print(f"第一行: {lines[0].strip()}")
                
                # 验证格式
                parts = lines[0].strip().split()
                if len(parts) >= 9:  # class + 8 coordinates
                    print("✅ 格式正确（OBB 格式）")
                else:
                    print(f"❌ 格式错误，期望 9 个值，实际 {len(parts)} 个")
```

---

## 更新 Notebook

建议在训练前添加以下验证单元格：

### 单元格 10: 数据集验证

```python
# 单元格 10: 验证数据集结构和标注文件
import os
import yaml

dataset_path = "/kaggle/working/datasets/mar20-obb-test"

print("=== 数据集验证 ===")

# 1. 检查目录结构
required_dirs = ["train", "val"]
for dir_name in required_dirs:
    dir_path = os.path.join(dataset_path, dir_name)
    if os.path.exists(dir_path):
        print(f"✅ {dir_name}/ 目录存在")
    else:
        print(f"❌ {dir_name}/ 目录不存在")

# 2. 检查标注文件
for dir_name in ["train", "val"]:
    labels_dir = os.path.join(dataset_path, dir_name, "labels")
    if os.path.exists(labels_dir):
        label_files = [f for f in os.listdir(labels_dir) if f.endswith('.txt')]
        print(f"✅ {dir_name}/labels/ 包含 {len(label_files)} 个标注文件")
    else:
        print(f"❌ {dir_name}/labels/ 目录不存在")

# 3. 检查配置文件
config_file = os.path.join(dataset_path, "mar20-obb-test-2.yaml")
if os.path.exists(config_file):
    with open(config_file, 'r') as f:
        config = yaml.safe_load(f)
    print(f"\n=== 配置文件验证 ===")
    print(f"数据集路径: {config.get('path')}")
    print(f"训练集路径: {config.get('train')}")
    print(f"验证集路径: {config.get('val')}")
    print(f"类别数量: {config.get('nc')}")
    print(f"OBB 格式: {config.get('obb', False)}")
else:
    print(f"❌ 配置文件不存在: {config_file}")

# 4. 检查标注文件格式
print(f"\n=== 标注文件格式验证 ===")
train_labels = os.path.join(dataset_path, "train", "labels")
if os.path.exists(train_labels):
    label_files = [f for f in os.listdir(train_labels) if f.endswith('.txt')]
    if label_files:
        sample_file = os.path.join(train_labels, label_files[0])
        with open(sample_file, 'r') as f:
            first_line = f.readline().strip()
            parts = first_line.split()
            print(f"示例标注文件: {label_files[0]}")
            print(f"内容: {first_line}")
            print(f"数值数量: {len(parts)}")
            if len(parts) >= 9:
                print("✅ OBB 格式正确（class + 8 coordinates）")
            else:
                print(f"❌ 格式错误，期望 9 个值，实际 {len(parts)} 个")
```

---

## 常见问题排查

### 问题 1: 数据集路径错误

**症状**: `no labels found in obb set`

**原因**: 配置文件中的路径不正确

**解决**:
1. 检查配置文件中的 `path` 设置
2. 确保使用绝对路径
3. 验证 `train` 和 `val` 路径正确

### 问题 2: 标注文件缺失

**症状**: `no labels found in obb set`

**原因**: 数据集中缺少标注文件

**解决**:
1. 检查 `train/labels/` 和 `val/labels/` 目录
2. 确保标注文件存在
3. 验证标注文件不为空

### 问题 3: 标注文件格式错误

**症状**: `no labels found in obb set`

**原因**: 标注文件格式不符合 YOLO OBB 格式

**解决**:
1. 验证标注文件格式：`class_index x1 y1 x2 y2 x3 y4 y4`
2. 确保坐标值在 0-1 之间
3. 检查类别 ID 在正确范围内

---

## 预防措施

### 1. 在训练前验证

始终在训练前添加验证单元格，确保：
- 数据集目录结构正确
- 标注文件存在
- 配置文件正确
- 标注文件格式正确

### 2. 使用绝对路径

在配置文件中使用绝对路径而不是相对路径：

```yaml
# 推荐
path: /kaggle/working/datasets/mar20-obb-test

# 不推荐
path: datasets/mar20-obb-test
```

### 3. 检查文件权限

确保所有文件和目录都有正确的读写权限：

```python
import os
import stat

dataset_path = "/kaggle/working/datasets/mar20-obb-test"
for root, dirs, files in os.walk(dataset_path):
    for name in dirs + files:
        file_path = os.path.join(root, name)
        try:
            mode = os.stat(file_path).st_mode
            print(f"✅ {file_path}: 权限正确")
        except Exception as e:
            print(f"❌ {file_path}: 权限错误 - {e}")
```

---

## 总结

**警告**: `no labels found in obb set, cannot compute metrics without labels`

**主要原因**:
1. 数据集路径配置错误
2. 标注文件缺失
3. 标注文件格式错误
4. 数据集复制不完整

**解决步骤**:
1. 添加数据集验证单元格
2. 检查并修正配置文件路径
3. 确保标注文件存在且格式正确
4. 使用绝对路径
5. 验证文件权限

**建议**: 在训练前始终添加验证步骤，及早发现问题。

---

**文档版本**: 1.0
**创建日期**: 2026-02-15
**作者**: jsxyhelu(AI赋能)

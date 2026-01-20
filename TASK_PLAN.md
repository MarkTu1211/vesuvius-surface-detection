# Vesuvius Surface Detection - 完整比赛计划

## 📋 已完成工作
- ✅ Day02: IoU 和 Dice 指标的实现和可视化（`metrics.py`）
- ✅ 项目基础架构（目录、依赖、脚本骨架）
- ✅ GitHub 仓库初始化

## 🎯 待完成任务（Day03+）

### 阶段 1：数据准备与理解（Day03-Day05）
#### Day03: 数据下载与探索
- [ ] 使用 Kaggle API 下载比赛数据集
- [ ] 统计数据集规模（图片数量、分辨率、类别分布）
- [ ] EDA：可视化样本图片和掩码
- [ ] 分析类别不平衡问题

**代码位置**: `src/data_exploration.py`

#### Day04-05: 数据增强与预处理
- [ ] 实现数据加载管道（扩展 `src/dataset.py`）
- [ ] 数据增强策略（旋转、翻转、颜色抖动、高斯模糊）
- [ ] 数据集分割（train/val 比例如 0.8/0.2）
- [ ] 检查数据泄露

**代码位置**: `src/dataset.py`, `src/augmentation.py`

---

### 阶段 2：模型训练与验证（Day06-Day10）
#### Day06-07: 模型架构与基准
- [ ] 使用 `DeepLabV3-ResNet50`（已骨架）
- [ ] 实现验证函数（使用 IoU/Dice）
- [ ] 设计损失函数（BCEWithLogitsLoss + Dice Loss 组合）
- [ ] 第一轮快速训练（10 epochs on subset）

**代码位置**: `src/model_deeplab.py`, `src/losses.py`, `scripts/train.py`

#### Day08-09: 调参与优化
- [ ] 学习率策略（Cosine Annealing, Step Decay）
- [ ] Early Stopping 与模型检查点保存
- [ ] 超参数网格搜索（batch_size, lr, weight_decay）
- [ ] 混合精度训练（AMP）加速
- [ ] 交叉验证

**代码位置**: `scripts/train.py`, `src/utils.py`

#### Day10: 模型集成与蒸馏（可选）
- [ ] 多个模型集成投票
- [ ] 知识蒸馏（若时间允许）

---

### 阶段 3：推理与提交（Day11-Day12）
#### Day11: 推理管道
- [ ] 完善 `scripts/infer.py`（TTA、多尺度推理）
- [ ] 边界处理与融合
- [ ] 输出后处理（去噪、连通分量）

**代码位置**: `scripts/infer.py`, `src/inference_utils.py`

#### Day12: 提交与排行版冲刺
- [ ] 生成最终预测
- [ ] 格式检查与打包（`scripts/prepare_submission.py`）
- [ ] Kaggle 官方提交
- [ ] 分析失败案例，快速迭代

---

## 📊 项目文件清单

### 已有
```
.
├── README.md (快速开始)
├── requirements.txt (依赖)
├── metrics.py (Day02: IoU/Dice)
├── notebooks/
│   ├── day02_metrics.ipynb
│   ├── day02_metrics.txt
│   └── Kaggle比赛.ipynb (占位)
├── src/
│   ├── __init__.py
│   ├── dataset.py (简易数据集)
│   ├── model_deeplab.py (DeepLab 模型)
│   └── (待补充)
├── scripts/
│   ├── train.py (训练骨架)
│   ├── infer.py (推理骨架)
│   └── prepare_submission.py (打包)
├── tools/
│   └── parse_competition_json.py (JSON 解析)
└── .gitignore, .git/
```

### 待补充的核心文件
```
src/
├── losses.py (Dice Loss, Focal Loss, 组合)
├── augmentation.py (Albumentations 增强管道)
├── inference_utils.py (TTA, 多尺度, 后处理)
└── utils.py (日志、计数器、AMP 工具)

scripts/
├── evaluate.py (本地验证与指标计算)
└── download_data.py (Kaggle API 下载脚本)

notebooks/
├── day03_eda.ipynb (数据探索)
├── day04_augmentation.ipynb (增强演示)
├── day06_training.ipynb (训练记录)
└── day12_submission.ipynb (最终提交)

logs/
└── (训练日志，自动生成)

checkpoints/
└── (模型权重，自动生成)

outputs/
└── (预测结果，自动生成)
```

---

## 🚀 快速启动命令

### 激活环境
```powershell
cd D:\Project_of_Programming\vesuvius-surface-detection
.\.venv\Scripts\Activate.ps1
```

### 下载数据（Kaggle API）
```powershell
python scripts/download_data.py
```

### 训练
```powershell
python scripts/train.py --data_dir data --epochs 30 --batch_size 8 --lr 1e-3 --amp
```

### 推理
```powershell
python scripts/infer.py --checkpoint checkpoints/best_model.pt --images data/test/images --outputs outputs
```

### 打包提交
```powershell
python scripts/prepare_submission.py --predictions outputs --output submission.zip
```

---

## 📚 关键知识点与学习资源

### 1. 计算机视觉基础
- **图像分割**：语义分割 vs 实例分割，Mask R-CNN, Faster R-CNN 对比
- **损失函数**：
  - Cross Entropy + Dice Loss（权衡）
  - Focal Loss（处理类别不平衡）
  - IoU Loss（直接优化 IoU）
- **指标评估**：
  - IoU（Intersection over Union）
  - Dice（F1-score）
  - mAP（平均精度，如适用）

### 2. 深度学习框架
- **PyTorch 核心**: `torch.nn`, `torch.optim`, 自定义 Module
- **特殊技巧**:
  - 混合精度训练（Automatic Mixed Precision, AMP）
  - 梯度积累（处理大 batch）
  - 分布式训练（若使用多 GPU）

### 3. 经典模型架构
- **U-Net**: 编码-解码，跳跃连接（必读论文）
- **DeepLabV3/V3+**: Atrous Convolution, ASPP，你的项目已使用
- **ResNet**: Backbone 选择（50/101/152）
- **轻量级**: MobileNet, EfficientNet（部署友好）

### 4. 数据处理
- **Albumentations**: 高效的图像增强库
  - 常用: `HorizontalFlip`, `VerticalFlip`, `Rotate`, `GaussNoise`, `ColorJitter`, `RandomBrightnessContrast`
- **处理类别不平衡**: 加权采样、损失加权、过采样/欠采样
- **验证集设计**: 时间序列数据需特殊处理（无前向泄露）

### 5. 训练技巧
- **学习率调度**: Cosine Annealing, Step Decay, Exponential Decay
- **Early Stopping**: 监视验证 IoU，未改进连续 N epochs 停止
- **模型检查点**: 保存最佳 IoU 的权重
- **正则化**: Dropout, Weight Decay (L2), Batch Normalization
- **Warmup**: 前几个 epoch 线性增加学习率

### 6. 推理优化
- **Test Time Augmentation (TTA)**: 多次 aug+平均预测
- **多尺度推理**: 不同分辨率预测融合
- **边界处理**: Padding, CRF（条件随机场）
- **后处理**: 去噪、形态学操作、连通分量分析

---

## 📖 推荐学习资源

### 论文
1. **U-Net**: "U-Net: Convolutional Networks for Biomedical Image Segmentation" (Ronneberger et al., 2015)
2. **DeepLabV3**: "Rethinking Atrous Convolution for Semantic Image Segmentation" (Chen et al., 2017)
3. **Dice Loss**: "V-Net: Fully Convolutional Neural Networks for Volumetric Medical Image Segmentation"

### 代码与教程
- PyTorch 官方分割教程: https://pytorch.org/tutorials/
- Kaggle Learn 路径: https://www.kaggle.com/learn
- Fast.ai 计算机视觉: https://course.fast.ai/
- Albumentations 文档: https://albumentations.ai/

### 示例竞赛
- Kaggle **2023 TPS 系列**: 常有分割竞赛
- **Severstal Steel Defect Detection**: 工业缺陷分割
- **Airbus Ship Detection Challenge**: 遥感图像分割

---

## ✅ 每日检查清单

- [ ] 代码已提交到 GitHub（`git add . && git commit && git push`）
- [ ] 所有敏感信息已移除（无密钥、token）
- [ ] README 或笔记本已记录当日进展与发现
- [ ] 关键指标（train loss, val IoU, val Dice）已记录
- [ ] 无格式错误（Python 语法检查）

---

## 🤝 与团队/导师沟通要点

1. **数据集说明**: Vesuvius 比赛的数据源？(遥感、医学、工业检测?)
2. **评估指标优先级**: IoU vs Dice vs F1，哪个权重更大?
3. **约束条件**: 推理延迟、模型大小限制?
4. **已知的难点**: 类别不平衡? 小目标? 边界精度?

---

## 📝 下一步行动

1. **今天**: 完善此任务清单，确认 Vesuvius 数据集的具体细节
2. **Day03**: 开始 EDA，下载并探索数据
3. **Day04-05**: 实现数据增强与验证管道
4. **Day06+**: 开始模型训练与参数优化

**持续同步**: 每天在 GitHub 上提交进度和笔记本！

---

*Last updated: 2026-01-20*

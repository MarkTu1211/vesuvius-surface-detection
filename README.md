# Vesuvius Surface Detection - Kaggle

本仓库用于在本地与 GitHub 上继续推进 Kaggle 比赛工作，并与 Colab 同步。

## 快速开始

1. 安装 Python 3.10+（建议使用 venv/conda 虚拟环境）。
2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
3. 打开 `notebooks/Kaggle比赛.ipynb` 继续实验；或在 `src/` 编写训练/推理脚本。

## 目录结构

- `notebooks/`：Jupyter/Colab 笔记本（包含 `Kaggle比赛.ipynb`）
- `src/`：核心代码（数据集、模型、训练、推理等）
- `scripts/`：辅助脚本（训练、推理、打包提交、数据下载等）
- `tools/`：实用工具（如解析比赛 JSON）
- `data/`：本地数据目录（不提交到仓库）

## 与 Colab 同步

- 在 Colab 中导出笔记本（.ipynb），保存到 `notebooks/` 并 `git add` 提交。
- 若使用 Google Drive，同步到本地后统一入仓库。

## Kaggle API（可选）

- 参考 Kaggle 官方文档配置 `~/.kaggle/kaggle.json`（Windows: `C:\Users\<用户名>\.kaggle\kaggle.json`）。
- 可在 `scripts/` 添加数据下载与提交脚本。

## 比赛 JSON 解析

- 将比赛 JSON 文件置于 `notebooks/`，然后运行：
  ```bash
  python tools/parse_competition_json.py --path notebooks/<你的JSON文件名>.json
  ```
  或不传 `--path`，脚本会在 `notebooks/` 自动搜索匹配 `*比赛*.json` 文件。

## 后续计划

- 在 `src/` 实现数据加载、模型、训练与推理模块。
- 在 `scripts/` 添加 `train.py`, `infer.py`, `prepare_submission.py` 等。
- 使用 `requirements.txt` 统一依赖，并在 README 中记录实验步骤与结果。

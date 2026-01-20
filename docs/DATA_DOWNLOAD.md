# Kaggle 数据下载指南

## 📥 第二步：下载比赛数据

### 方法一：使用下载脚本（推荐）

#### 1. 配置 Kaggle API

**首次使用需要配置：**

1. 访问 https://www.kaggle.com/account
2. 滚动到 "API" 部分
3. 点击 **"Create New Token"** 按钮
4. 自动下载 `kaggle.json` 文件
5. 将文件移动到正确位置：
   - **Windows**: `C:\Users\你的用户名\.kaggle\kaggle.json`
   - **Linux/Mac**: `~/.kaggle/kaggle.json`

**PowerShell 命令（Windows）：**
```powershell
# 创建 .kaggle 目录
mkdir $env:USERPROFILE\.kaggle -Force

# 移动下载的 kaggle.json
Move-Item -Path "$env:USERPROFILE\Downloads\kaggle.json" -Destination "$env:USERPROFILE\.kaggle\" -Force

# 验证文件
Get-Content $env:USERPROFILE\.kaggle\kaggle.json
```

#### 2. 确认比赛名称

你需要知道 Kaggle 比赛的**准确名称**（URL 中的部分）。例如：
- Vesuvius Challenge: `vesuvius-challenge-ink-detection`
- 其他比赛：在比赛页面 URL 中查看

**查看你已加入的比赛：**
```powershell
python scripts/download_data.py --list
```

#### 3. 加入比赛（重要！）

**必须先在 Kaggle 网站上加入比赛：**
1. 访问比赛页面（例如 https://www.kaggle.com/c/vesuvius-challenge-ink-detection）
2. 点击 **"Join Competition"** 按钮
3. 阅读并接受比赛规则

#### 4. 运行下载脚本

```powershell
# 激活环境
cd D:\Project_of_Programming\vesuvius-surface-detection
.\.venv\Scripts\Activate.ps1

# 下载数据（使用默认比赛名）
python scripts/download_data.py

# 或指定具体比赛名称
python scripts/download_data.py --competition vesuvius-challenge-ink-detection

# 保存到指定目录
python scripts/download_data.py --data_dir data
```

---

### 方法二：手动下载

#### 1. 在 Kaggle 网站下载
1. 访问比赛的 **Data** 标签页
2. 点击 **"Download All"** 按钮
3. 下载完成后解压到项目的 `data` 目录

#### 2. 使用 Kaggle CLI 命令
```powershell
# 下载整个比赛数据集
kaggle competitions download -c vesuvius-challenge-ink-detection -p data

# 解压
Expand-Archive -Path data\vesuvius-challenge-ink-detection.zip -DestinationPath data -Force
```

---

### 方法三：使用 Python 代码直接下载

在 Notebook 或脚本中：
```python
from kaggle.api.kaggle_api_extended import KaggleApi

# 初始化
api = KaggleApi()
api.authenticate()

# 下载
api.competition_download_files('vesuvius-challenge-ink-detection', path='data')

# 解压
import zipfile
with zipfile.ZipFile('data/vesuvius-challenge-ink-detection.zip', 'r') as zip_ref:
    zip_ref.extractall('data')
```

---

## 🔍 如何找到正确的比赛名称？

### 方法 1：从 URL 获取
比赛 URL 格式：`https://www.kaggle.com/c/[比赛名称]`

例如：
- `https://www.kaggle.com/c/vesuvius-challenge-ink-detection`
  → 比赛名称: `vesuvius-challenge-ink-detection`

### 方法 2：使用 Kaggle CLI
```powershell
# 搜索比赛
kaggle competitions list -s vesuvius

# 输出示例：
# ref                              deadline             category      reward  teamCount
# vesuvius-challenge-ink-detection 2030-12-31 23:59:00  Research      $1.5M   1234
```

### 方法 3：查看你的比赛列表
```powershell
python scripts/download_data.py --list
```

---

## ✅ 验证数据下载

下载完成后，运行：
```powershell
# 查看数据目录
Get-ChildItem data -Recurse | Select-Object FullName, Length

# 或使用 EDA 脚本
python src/eda.py
```

预期目录结构（示例）：
```
data/
├── train/
│   ├── images/
│   │   ├── image_001.png
│   │   ├── image_002.png
│   │   └── ...
│   └── masks/
│       ├── mask_001.png
│       ├── mask_002.png
│       └── ...
├── test/
│   └── images/
│       ├── test_001.png
│       └── ...
└── sample_submission.csv
```

---

## ⚠️ 常见问题

### 问题 1: `kaggle.json` 文件未找到
**解决方案**：确保文件在正确位置（`C:\Users\你的用户名\.kaggle\kaggle.json`）

### 问题 2: 401 Unauthorized
**原因**：API token 无效或过期  
**解决方案**：重新生成 token

### 问题 3: 403 Forbidden
**原因**：未加入比赛或未接受规则  
**解决方案**：在 Kaggle 网站上点击 "Join Competition"

### 问题 4: 下载速度慢
**解决方案**：
- 使用国内镜像或代理
- 手动下载后放到 `data` 目录

---

## 📝 下一步

数据下载完成后：
1. 运行 `python src/eda.py` 进行数据探索
2. 查看 `TASK_PLAN.md` 中的 Day03 任务
3. 开始数据预处理与增强

---

*Last updated: 2026-01-20*

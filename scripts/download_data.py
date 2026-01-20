"""
Vesuvius Surface Detection - Kaggle 数据下载脚本
使用 Kaggle API 自动下载比赛数据
"""
import os
import sys
from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi


def download_competition_data(competition_name: str = "vesuvius-challenge-ink-detection", 
                              data_dir: str = "data"):
    """
    从 Kaggle 下载比赛数据集
    
    Args:
        competition_name: Kaggle 比赛名称
        data_dir: 本地保存目录
    """
    # 创建数据目录
    data_path = Path(data_dir)
    data_path.mkdir(parents=True, exist_ok=True)
    
    # 初始化 Kaggle API
    try:
        api = KaggleApi()
        api.authenticate()
        print(f"✓ Kaggle API 认证成功")
    except Exception as e:
        print(f"✗ Kaggle API 认证失败: {e}")
        print("\n请按以下步骤配置 Kaggle API：")
        print("1. 访问 https://www.kaggle.com/account")
        print("2. 滚动到 'API' 部分，点击 'Create New Token'")
        print("3. 下载 kaggle.json 文件")
        print("4. 将文件放到以下位置：")
        print(f"   Windows: C:\\Users\\{os.getenv('USERNAME')}\\.kaggle\\kaggle.json")
        print(f"   Linux/Mac: ~/.kaggle/kaggle.json")
        print("5. 确保文件权限正确（chmod 600 kaggle.json）")
        sys.exit(1)
    
    # 下载数据
    print(f"\n开始下载比赛数据: {competition_name}")
    print(f"保存到: {data_path.absolute()}")
    
    try:
        # 下载所有比赛文件
        api.competition_download_files(competition_name, path=str(data_path))
        print(f"\n✓ 数据下载完成")
        
        # 解压文件
        import zipfile
        zip_files = list(data_path.glob("*.zip"))
        if zip_files:
            print(f"\n解压 {len(zip_files)} 个文件...")
            for zip_file in zip_files:
                print(f"  解压 {zip_file.name}...")
                with zipfile.ZipFile(zip_file, 'r') as zip_ref:
                    zip_ref.extractall(data_path)
                # 删除压缩包以节省空间（可选）
                # zip_file.unlink()
            print("✓ 解压完成")
        
        # 显示目录结构
        print(f"\n数据目录结构:")
        for item in sorted(data_path.rglob("*")):
            if item.is_file():
                rel_path = item.relative_to(data_path)
                size_mb = item.stat().st_size / (1024 * 1024)
                print(f"  {rel_path} ({size_mb:.2f} MB)")
    
    except Exception as e:
        print(f"\n✗ 下载失败: {e}")
        print("\n可能的原因：")
        print("1. 比赛名称不正确")
        print("2. 你尚未接受比赛规则（需要在 Kaggle 网站上点击 'Join Competition'）")
        print("3. 网络连接问题")
        sys.exit(1)


def list_available_competitions():
    """列出你已加入的 Kaggle 比赛"""
    try:
        api = KaggleApi()
        api.authenticate()
        competitions = api.competitions_list()
        
        print("你可以访问的比赛（前10个）：")
        for i, comp in enumerate(competitions[:10], 1):
            print(f"{i}. {comp.ref} - {comp.title}")
    except Exception as e:
        print(f"无法列出比赛: {e}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="下载 Kaggle 比赛数据")
    parser.add_argument("--competition", type=str, 
                       default="vesuvius-challenge-ink-detection",
                       help="Kaggle 比赛名称")
    parser.add_argument("--data_dir", type=str, default="data",
                       help="数据保存目录")
    parser.add_argument("--list", action="store_true",
                       help="列出可用的比赛")
    
    args = parser.parse_args()
    
    if args.list:
        list_available_competitions()
    else:
        download_competition_data(args.competition, args.data_dir)

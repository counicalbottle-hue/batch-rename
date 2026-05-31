"""
批量重命名图片工具
用法: python rename.py <文件夹路径> [--prefix PREFIX]
"""

import os
import sys
import argparse

def main():
    # 1. 解析命令行参数
    parser = argparse.ArgumentParser(description="批量重命名图片")
    parser.add_argument("folder", help="图片所在的文件夹路径")
    parser.add_argument("--prefix", default="IMG", help="文件名前缀（默认 IMG）")
    parser.add_argument("--dry-run", action="store_true", help="预览模式，不实际改名")
    args = parser.parse_args()

    # 2. 检查文件夹是否存在
    if not os.path.isdir(args.folder):
        print(f"❌ 文件夹不存在: {args.folder}")
        sys.exit(1)

    # 3. 支持的图片格式
    image_extensions = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp")

    # 4. 找出所有图片文件
    files = []
    for f in os.listdir(args.folder):
        if f.lower().endswith(image_extensions):
            files.append(f)

    # 5. 按文件名排序
    files.sort()

    if not files:
        print("⚠️  没有找到图片文件")
        return

    print(f"📁 找到 {len(files)} 张图片\n")

    # 6. 批量重命名
    for i, old_name in enumerate(files, start=1):
        # 获取文件扩展名
        ext = os.path.splitext(old_name)[1]
        # 生成新文件名: IMG_001.jpg, IMG_002.jpg, ...
        new_name = f"{args.prefix}_{i:03d}{ext}"

        old_path = os.path.join(args.folder, old_name)
        new_path = os.path.join(args.folder, new_name)

        if args.dry_run:
            print(f"  📄 {old_name} → {new_name}")
        else:
            os.rename(old_path, new_path)
            print(f"  ✅ {old_name} → {new_name}")

    if args.dry_run:
        print(f"\n🔍 预览完成，共 {len(files)} 张（未实际改名）")
    else:
        print(f"\n🎉 完成！{len(files)} 张图片已重命名")

if __name__ == "__main__":
    main()

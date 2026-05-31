# 🖼️ Batch Rename

一个简单好用的 Python 批量重命名图片工具。

## ✨ 功能

- 批量重命名文件夹里的所有图片（JPG、PNG、WebP、GIF、BMP...）
- 自定义文件名前缀
- 按序号自动补零（`IMG_001.jpg`、`IMG_002.jpg`...）
- 安全预览模式（先看效果再改）

## 📦 安装

```bash
# 不需要安装依赖，直接运行
git clone https://github.com/你的用户名/batch-rename.git
cd batch-rename
```

## 🚀 使用

```bash
# 基本用法
python rename.py 图片文件夹路径

# 自定义前缀
python rename.py 图片文件夹路径 --prefix PHOTO

# 预览模式（不实际改名）
python rename.py 图片文件夹路径 --dry-run
```

### 示例

```bash
# 重命名当前目录下的 images 文件夹
python rename.py ./images

# 输出:
# 📁 找到 4 张图片
#   ✅ photo.jpg → IMG_001.jpg
#   ✅ screenshot.png → IMG_002.png
#   ✅ logo.webp → IMG_003.webp
#   ✅ old_photo.jpeg → IMG_004.jpeg
# 🎉 完成！4 张图片已重命名

# 自定义前缀
python rename.py ./images --prefix VACATION

# 输出:
#   ✅ photo.jpg → VACATION_001.jpg
#   ✅ screenshot.png → VACATION_002.png
#   ...
```

## 🧪 支持的格式

`.jpg` `.jpeg` `.png` `.gif` `.webp` `.bmp`

## 📄 许可证

MIT

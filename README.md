# 幻影未来 · 公司介绍 PPT

AI 智能交互软硬件一体化解决方案 —— 网页版演示文稿（单文件 HTML，横向翻页，锁定 16:9）。

## 预览

直接用浏览器打开 [`index.html`](index.html) 即可：

- `←` / `→`、滚轮、触屏：翻页
- `ESC`：缩略图索引
- `B`：动态 / 静态（省电）模式切换

无需本地服务器；图片走相对路径 `images/`，字体与图标走 CDN（联网时观感最佳）。

## 目录结构

```
index.html          最终成品（直接打开 / 部署即用）
images/             图片资源（产品图、虚拟人、数据看板等）
assets/motion.min.js  入场动效库（本地兜底）
_slides.html        幻灯片内容源（编辑这里）
_build.py           构建脚本：注入版式/页码、锁定 16:9，生成 index.html
_template.html      瑞士风格模板（构建依赖）
```

## 修改与重新构建

1. 编辑 `_slides.html`
2. 运行 `python _build.py` 重新生成 `index.html`

页码自动编号（`{P} / {T}` 占位），增删页无需手动改。

## 风格

瑞士国际主义（Swiss Style）· 克莱因蓝 IKB 单色锚点 · Inter / Noto Sans SC / JetBrains Mono。

---
🤖 Generated with [Claude Code](https://claude.com/claude-code)

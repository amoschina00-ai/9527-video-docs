# 9527CODE 视频 API 文档站

在线阅读：https://amoschina00-ai.github.io/9527-video-docs/

这是面向客户的静态视频 API 文档，包含快速开始、Skill 接入、六类视频模型、官方协议兼容、使用指南与可下载示例。页面不收集密钥，不发起模型生成请求。

## 部署

GitHub Pages 选择 Deploy from a branch，分支 main，目录 / (root)。无需服务器、GitHub Actions 或前端构建服务。

## 更新内容

1. 更新 `9527-video-api.zip` 内的 Markdown、示例和技能文件，保留顶层目录 `9527-video-api/`。
2. 安装构建依赖：`python3 -m pip install Markdown==3.7`。
3. 运行 `python3 build.py` 生成 `content.js` 与 `llms-full.txt`。
4. 提交文件，GitHub Pages 会重新部署。

`index.html`、`styles.css`、`app.js` 是页面外壳；`content.js` 保存页面正文与下载源文件。所有运行资源均在本站，不依赖外部 CDN。

## 验证范围

文档请求示例已做离线协议校验，客户端示例已做本地模拟验证；不代表真实供应商生成或计费验收。模型权限和价格以 9527CODE 站点当前配置为准。

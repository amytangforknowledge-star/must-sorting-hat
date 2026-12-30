# 澳科大分院帽 · 静态网页

- 运行环境为支持 Canvas 2D、音频和 JavaScript 的现代浏览器。无外部字体、CDN、API、后台或数据库。音乐和首页插图内嵌在网页里，海报只加载本次结局的文件。
- 国内 H5 静态托管可解压 MUST-Web.zip，将 index.html 和整个 assets 文件夹放在同一目录。入口是 index.html。保持文件名大小写。请通过 HTTPS 访问。正式部署包不包含编辑器。
- 直接双击试用请用 MUST-Offline.html。它含全部素材，体积比联网版大。直接双击多文件版本可能受本地画布安全限制。
- 这套源码是 H5 网页。抖音平台能否直接接入要看具体入口和帐号权限。未打包抖音原生小程序，未在其内置浏览器实测。请在目标环境验证音频、长按图片、下载和返回操作。
- 编辑器可通过已部署的 editor.html 或离线 MUST-Editor.html 使用。草稿保存在当前浏览器。导出时会内嵌全部海报，不会更新 GitHub。请先备份导出文件。不要用导出文件覆盖开发版模板后再执行 build.py。
- 开发版 index.html 包含院系、题库、评分、界面、音频和海报绘制代码。editor.tpl 为编辑器模板。修改源码后在项目根目录运行 python3 package_site.py 重新生成 editor.html 及 dist 下的部署包与离线文件。脚本依赖 Python 3.9+，使用 UTF-8。启动预览可执行 python3 -m http.server 8000 并打开 http://localhost:8000/ 。
- assets 原始素材共 26 张。01–12 按 schools 数组顺序，A/B 对应第一个和第二个方向。hidden-intl、hidden-general 为原国际学院与通识教育部。PNG 导出使用原图中部插画、重排的标题与动态结果。原图下载失败时可以保存简版。
- 非官方娱乐项目，专业方向和结果仅供游戏使用。正式分发前请自行确认发布渠道和素材使用范围。

## 验证

可选的 smoke.py 依赖 Python Playwright 与 Chromium。在项目目录运行 python3 -m http.server 8777 后，另开终端运行 python3 smoke.py。可通过 CHROME 环境变量指定浏览器路径。测试在 /tmp 写入样张和临时导出网页。先走通 15 题，再注入测试结果检查 72 个组合的图片与徽章映射。

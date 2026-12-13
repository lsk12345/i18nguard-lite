# i18nGuard Lite

[English](README.md) · [免费在线使用](https://lsk12345.github.io/tools/json-i18n-checker.html) · [MIT](LICENSE)

发布前对照两份 JSON 语言文件，检查嵌套键名、占位符数量和 printf 顺序。只用 Python 标准库。

![Compare JSON locale files offline](docs/preview.svg)

**[i18nGuard Pro ($3.99) ↗](https://lsk12345.itch.io/i18nguard)** · [十一合一全套合集 ($19.99)](https://itch.io/s/233674/indie-creator-developer-toolkit-launch-bundle)

## 快速开始

在仓库根目录用 Python 3.10 或更高版本运行。

```sh
python3 i18nguard.py examples/en.json examples/es.json
python3 i18nguard.py examples/en.json examples/broken.json
python3 -m unittest -v
```

第二条命令使用故意损坏的译文，预期退出码为 `1`。

```text
/menu/hello  missing {name}
/menu/items  printf ['%s', '%d'] -> ['%d', '%s']
```

- 只读比较对象与数组，以 JSON Pointer 定位问题。拒绝重复键。
- `{name}` 和 `{{user}}` 可移动，出现次数必须一致。`%s`、`%d` 顺序必须保留，`%2$d` 可移动。
- 可接入持续集成。`0` 表示通过，`1` 表示发现问题，`2` 表示命令或输入有误。
- ICU 复数表达式和字面花括号需要单独复核。

## 基础版与专业版

| 功能 | 基础版 | Pro ($3.99) |
| --- | --- | --- |
| 嵌套键与占位符 | 支持 | 支持 |
| 回归基线对比 | — | 原文更新时查找未同步的译文 |
| 标签、术语表、单位校验 | — | 支持 |
| 补丁流程 | 只读 | 安全合并已审核补丁并检测冲突 |

**[购买 i18nGuard Pro ($3.99)](https://lsk12345.itch.io/i18nguard)**

本仓库按 [MIT 许可](LICENSE) 发布。商店下载内容适用各自的许可。

## Micky

[十一合一全套合集 · ~~$58+~~ $19.99](https://itch.io/s/233674/indie-creator-developer-toolkit-launch-bundle) · [免费工具](https://lsk12345.github.io/tools/) · [itch.io](https://lsk12345.itch.io)

[TokenTrace & InferenceBench Studio Pro ($9.99)](https://lsk12345.itch.io/tokentrace-inferencebench-pro) · [LitMatrix & BibClean Studio Pro ($7.99)](https://lsk12345.itch.io/litmatrix-bibclean-studio) · [TableSnap & CiteClean MV3 Extension ($5.99)](https://lsk12345.itch.io/tablesnap-citeclean) · [PaperFig & Booktabs Studio Pro ($4.99)](https://lsk12345.itch.io/paperfig-booktabs-studio) · [Godot 4 Juicy 2D & UI 16 Shaders ($4.99)](https://lsk12345.itch.io/godot4-juicy-2d-ui-shaders) · [HyperUI & Arcade 120 SFX Suite ($4.99)](https://lsk12345.itch.io/hyperui-arcade-120-sfx) · [Porcelain Post 24 Studio SFX ($4.99)](https://lsk12345.itch.io/porcelain-post) · [Framebatch Offline Image Cropper ($3.99)](https://lsk12345.itch.io/framebatch) · [LaunchQA HTML Accessibility Audit ($2.99)](https://lsk12345.itch.io/launchqa)

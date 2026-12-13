# i18nGuard Lite

[简体中文](README.zh-CN.md) · [Use the free web tool](https://lsk12345.github.io/tools/json-i18n-checker.html) · [MIT](LICENSE)

Review a translation before release. Compare nested keys, placeholder counts and printf order from the terminal. Python standard library only.

![Compare JSON locale files offline](docs/preview.svg)

**[i18nGuard Pro ($3.99) ↗](https://lsk12345.itch.io/i18nguard)** · [11-in-1 all-access bundle ($19.99)](https://itch.io/s/233674/indie-creator-developer-toolkit-launch-bundle)

## Quick start

Run with Python 3.10+ from the repository root.

```sh
python3 i18nguard.py examples/en.json examples/es.json
python3 i18nguard.py examples/en.json examples/broken.json
python3 -m unittest -v
```

The second command deliberately returns `1`.

```text
/menu/hello  missing {name}
/menu/items  printf ['%s', '%d'] -> ['%d', '%s']
```

- Compare objects and arrays by JSON Pointer. Duplicate keys are rejected. Locale files stay read-only.
- Named slots can move. Repeated `{name}` and `{{user}}` tokens must match in count. Sequential `%s` and `%d` keep their order. Numbered `%2$d` can move.
- Use the result in CI. Exit `0` means clean, `1` means findings and `2` means invalid input or command syntax.
- Designed for placeholder comparison. Review ICU plurals and literal braces separately.

## Starter and Pro

| Feature | Starter | Pro ($3.99) |
| --- | --- | --- |
| Nested JSON keys and placeholders | Yes | Yes |
| Release baseline | — | Find unchanged translations after source edits |
| Markup, glossary and unit checks | — | Included |
| Patch workflow | Read-only | Merge reviewed edits with conflict checks |

**[Get i18nGuard Pro ($3.99)](https://lsk12345.itch.io/i18nguard)**

The [MIT license](LICENSE) covers this repository. Store downloads use their respective licenses.

## Micky

[11-in-1 all-access bundle · ~~$58+~~ $19.99](https://itch.io/s/233674/indie-creator-developer-toolkit-launch-bundle) · [Free tools](https://lsk12345.github.io/tools/) · [itch.io](https://lsk12345.itch.io)

[TokenTrace & InferenceBench Studio Pro ($9.99)](https://lsk12345.itch.io/tokentrace-inferencebench-pro) · [LitMatrix & BibClean Studio Pro ($7.99)](https://lsk12345.itch.io/litmatrix-bibclean-studio) · [TableSnap & CiteClean MV3 Extension ($5.99)](https://lsk12345.itch.io/tablesnap-citeclean) · [PaperFig & Booktabs Studio Pro ($4.99)](https://lsk12345.itch.io/paperfig-booktabs-studio) · [Godot 4 Juicy 2D & UI 16 Shaders ($4.99)](https://lsk12345.itch.io/godot4-juicy-2d-ui-shaders) · [HyperUI & Arcade 120 SFX Suite ($4.99)](https://lsk12345.itch.io/hyperui-arcade-120-sfx) · [Porcelain Post 24 Studio SFX ($4.99)](https://lsk12345.itch.io/porcelain-post) · [Framebatch Offline Image Cropper ($3.99)](https://lsk12345.itch.io/framebatch) · [LaunchQA HTML Accessibility Audit ($2.99)](https://lsk12345.itch.io/launchqa)

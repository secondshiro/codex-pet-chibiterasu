# 使用范围 · Usage notes

本作品为个人非商业二次创作，供个人下载、安装和欣赏。原作《大神》《大神传》及相关角色、名称和设计的权利归原权利人所有。本项目与卡普空、OpenAI 无官方合作或认可关系。

仓库公开不代表图片是可自由使用的素材。除适用法律、平台条款或权利人另行允许的范围外，本项目不授予精灵图、预览或角色的再分发、商品化、素材打包或其他利用权。请遵守[卡普空二次创作指南](https://www.capcom-games.com/ja-jp/fan-content-guidelines/)。如有权利问题，可通过本仓库 Issues 提供相关链接，请勿公开个人信息。

This unofficial fan project is shared for personal, noncommercial installation and enjoyment. Rights in *Ōkami*, *Ōkamiden*, their characters, names and designs remain with the respective rights holders. Neither Capcom nor OpenAI sponsors or endorses this project.

A public repository does not make the images freely reusable assets. No license to redistribute the sprites or previews, sell merchandise, bundle the images into another asset pack, or exploit the underlying characters is granted here. This does not limit rights under applicable law, platform terms or separate permission from the rights holders. See [Capcom’s guidelines](https://www.capcom-games.com/ja-jp/fan-content-guidelines/). For a rights concern, please open a repository issue with the relevant links, without sharing private information.

## 仅限工具 · Tool only

[`tools/atlas.py`](tools/atlas.py) is adapted from [AkaneTokui’s atlas utility](https://github.com/AkaneTokui/codex-pet-amadeus/blob/main/tools/atlas.py), Copyright (c) 2026 AkaneTokui. Its complete [MIT license](tools/LICENSE) is retained. The adaptation changes the sheet description and padding metadata key and ignores alpha values of 1/255 only when evaluating visible cell borders. It preserves all pixel values during extraction and rebuilding. The tool is not required for installation and is not included in the desktop ZIP.

该 MIT 许可仅适用于工具及其相应代码，不适用于美术、角色及图片。安装包不包含此工具。

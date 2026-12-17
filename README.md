# 小照 · Chibiterasu

简体中文 · [English](README.en.md) · [日本語](README.ja.md)

花瓣飘到鼻尖前，小照忍不住抬了抬爪。等你忙起来，它也低下头，在花丛里刨起了坑。

![小照扑花、奔跑、抬头看一寸、刨坑和眯眼笑的五个姿势](previews/poses.png)

**[下载桌面宠物 ZIP](https://github.com/secondshiro/codex-pet-chibiterasu/releases/download/v1.0.0/chibiterasu-pet-v1.0.0.zip)** · [查看完整透明精灵图](chibiterasu/spritesheet.png) · [发行说明](https://github.com/secondshiro/codex-pet-chibiterasu/releases)

这是以卡普空《大神传》（大神伝 ～小さき太陽～ / Ōkamiden）为原作的**个人非商业同人作品**，非卡普空或 OpenAI 官方产品。

[原作中的小照](https://news.capcomusa.com/lets/browse/ces-2011-okamiden)是化身为幼狼的小太阳神。它和[最先结伴的 Kuni](https://news.capcomusa.com/lets/browse/okamiden-the-birth-and-production-of-kuni)等伙伴一起，踏上为世界寻回色彩的旅途。这里把那份生机画在了脚边：落地时，嫩叶从爪间探出来；腾空时，花草留在地上。

### 把小照放到桌面

1. 下载并解压上方 ZIP。只复制其中的 `chibiterasu` 文件夹，不必装插件或运行脚本。
2. 将文件夹放到 macOS 的 `~/.codex/pets/` 或 Windows 的 `%USERPROFILE%\.codex\pets\`。若已设置 `CODEX_HOME`，请使用该目录下的 `pets` 文件夹。已有同名宠物时先将旧版备份到别处。
3. 确认 `pets/chibiterasu/` 下直接是 `pet.json` 和 `spritesheet.png`。在支持自定义宠物的 Codex 桌面端打开 **设置 → 宠物**，刷新列表或重开应用，选择 **Chibiterasu**。

### 低头时，看看它的鼻尖

这版为一寸（Issun）设计了一个小彩蛋：小照朝下看时，暖黄透绿的光团停在鼻尖；视线转到水平或更高时，光里的小人就弹起来。这是桌宠的同人演绎，不是游戏剧情。

精灵图里有 **9 组动作共 57 帧**：扑花、向右跑、向左跑、挥爪、跳跃、沮丧趴下、坐等、刨坑、抬头笑。最后两行是 **16 个独立转头姿势**，从正上方开始顺时针排列，每隔 22.5° 一格。每个方向只有一帧，不会在同一个角度持续跳动。实际触发哪些动作和方向取决于客户端。

如果你的客户端支持直接导入 v2 透明 PNG，请使用[这张原尺寸图](chibiterasu/spritesheet.png?raw=1)（1536 × 2288，单格 192 × 208）。只接受 1536 × 1872 的旧版入口不适用，请勿拉伸图片。

### 制作与致谢

美术采用 AI 辅助生成、逐帧校对与排版。一寸的暖光剪影与起跳笔触为本版另行绘制。角色及原作相关权利归各自权利人所有。请参阅[使用范围](LICENSE.md)与[卡普空二次创作指南](https://www.capcom-games.com/ja-jp/fan-content-guidelines/)。

感谢 [AkaneTokui / codex-pet-amadeus](https://github.com/AkaneTokui/codex-pet-amadeus) 的发布结构示例。本仓库还改编了它的 [atlas.py](https://github.com/AkaneTokui/codex-pet-amadeus/blob/main/tools/atlas.py)，保留[完整 MIT 许可和署名](tools/LICENSE)。该工具只用于检查和拆装图集，**安装宠物无需运行**。MIT 不涵盖角色、图片或预览。

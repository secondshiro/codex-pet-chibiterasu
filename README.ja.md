# チビテラス · デスクトップに小さな太陽を

[简体中文](README.md) · [English](README.en.md) · 日本語

鼻先をかすめた桜の花びらに、思わず前足を伸ばすチビテラス。あなたが作業に戻ると、今度は花の間で穴を掘り始めます。

![花びらを追い、駆け、イッスンを見上げ、穴を掘り、笑うチビテラス](previews/poses.png)

**[デスクトップ版をダウンロード](https://github.com/secondshiro/codex-pet-chibiterasu/releases/download/v1.0.0/chibiterasu-pet-v1.0.0.zip)** · [スプライトシート](chibiterasu/spritesheet.png) · [リリースノート](https://github.com/secondshiro/codex-pet-chibiterasu/releases)

本作品はカプコンの『大神伝 ～小さき太陽～』を題材に、個人が非営利で制作した**二次創作**です。カプコンおよび OpenAI の公式作品ではありません。

[原作](https://news.capcomusa.com/lets/browse/ces-2011-okamiden)のチビテラスは、子狼の姿をした小さな太陽神。[最初の相棒クニヌシ](https://news.capcomusa.com/lets/browse/okamiden-the-birth-and-production-of-kuni)をはじめとする仲間たちと、世界の彩りを取り戻す旅に出ます。デスクトップでは、地面を踏む足もとに小さな草花が顔を出します。

### 使い方

1. ZIP を展開し、`chibiterasu` フォルダだけをコピーします。スクリプトの実行は不要です。
2. macOS は `~/.codex/pets/`、Windows は `%USERPROFILE%\.codex\pets\` に置きます。`CODEX_HOME` を設定している場合は、その直下の `pets` を使います。同名のフォルダがあれば、先に別の場所へバックアップしてください。
3. `pets/chibiterasu/` の直下に `pet.json` と `spritesheet.png` があることを確認します。対応する Codex デスクトップアプリの **設定 → ペット** から、リストの更新またはアプリの再起動後に **Chibiterasu** を選びます。

### 鼻の先にご注目

下を向くと、イッスンが鼻先にちょこんと乗ります。正面の高さから上を見ると、緑の光の中でぴょんと跳ねます。これは本作品のために考えた演出で、ゲームの場面の再現ではありません。

9 種類の動作に計 57 コマ、さらに真上から時計回りに 22.5° 刻みで 16 方向の静止画を収録しています。同じ向きのまま連続して跳ねる仕様ではありません。動作や視線の切り替えはアプリ側に依存します。

v2 に対応する環境では[原寸 PNG](chibiterasu/spritesheet.png?raw=1)（1536 × 2288、1 コマ 192 × 208）を使用してください。旧形式の 1536 × 1872 には対応していません。

### 制作・クレジット

作画には生成 AI を使用し、各コマを確認して組み立てました。イッスンの光と軌跡は今回のために別々に制作しています。[利用上の注意](LICENSE.md)と[カプコン二次創作ガイドライン](https://www.capcom-games.com/ja-jp/fan-content-guidelines/)をご確認ください。

公開形式の参考にした [AkaneTokui / codex-pet-amadeus](https://github.com/AkaneTokui/codex-pet-amadeus) に感謝します。任意の検証ツールは[同プロジェクトのコード](https://github.com/AkaneTokui/codex-pet-amadeus/blob/main/tools/atlas.py)を改変したものです。[MIT ライセンス](tools/LICENSE)は画像やキャラクターには適用されません。

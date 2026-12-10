# Daito DAW Skills

真鍋大度による Ableton Live 向けのエージェントスキル集です。Extensions や Max for Live デバイスの開発、Live Set の生成・編集、楽曲と映像の同期に使えます。

[English](README.md)

## 導入

Node.js と npm が入っている環境で、スキルを使うプロジェクトのフォルダから実行します。

```sh
npx skills add daitomanabe/daito-daw-skills --skill '*' --agent codex claude-code -y
```

片方だけに導入する場合は、使うエージェントの名前だけ指定します。個別に導入する場合は `'*'` をスキル名に置き換えます。一部のワークフローは `als-generator` も使います。生成されたロックファイルから `npx skills install` で導入を再現できます。 [配布 CLI の仕様](https://github.com/vercel-labs/skills)

## 収録スキル

| 用途 | スキル |
| --- | --- |
| Extension を始める | [SDK の概要](skills/ableton-extension-sdk/SKILL.md)、[プロジェクト作成](skills/ableton-extension-scaffold/SKILL.md)、[実行とパッケージ化](skills/ableton-extension-run-package/SKILL.md) |
| Extension を実装する | [Live Set](skills/ableton-extension-live-set/SKILL.md)、[音声・MIDI クリップ](skills/ableton-extension-clips/SKILL.md)、[デバイスとミキサー](skills/ableton-extension-devices-mixer/SKILL.md)、[素材管理と音声解析](skills/ableton-extension-resources-analysis/SKILL.md)、[UI とコマンド](skills/ableton-extension-ui-actions/SKILL.md) |
| Live Set を生成・編集する | [ALS 生成](skills/als-generator/SKILL.md)、[リミックスとアレンジ編集](skills/als-remix-enhance/SKILL.md) |
| アレンジから映像を作る | [クリップに合わせた映像カット](skills/als-to-visual-chopper/SKILL.md)、[映像同期とステムのキュー](skills/als-video-sync/SKILL.md) |
| デバイスを作る・音声を共有する | [Max for Live](skills/max-for-live-device/SKILL.md)、[Link Audio SDK](skills/ableton-link-audio-sdk/SKILL.md) |
| 音源やアイデアから曲を組む | [MuScriptor](skills/muscriptor-ableton-workflow/SKILL.md)、[プロンプトから Live Set へ](skills/prompt-to-live/SKILL.md)、[Lyria ループのアレンジ](skills/lyria-song-builder/SKILL.md) |

ブラウザからのエクスポート手順も [ALS 生成](skills/als-generator/references/browser-export.md) に収録しています。

## 合成素材で試す

Python 3 と対象の純正プリセットが入っている Live 12 が必要です。合成した5種類の WAV から4/4と13/16の Live Set を作り、素材参照、クリップ位置、ファイル構造を検査します。Core Library は利用者の Live を参照します。インストール先が標準と異なる場合は `ABLETON_CORE_LIBRARY` を指定します。

```sh
git clone https://github.com/daitomanabe/daito-daw-skills.git
cd daito-daw-skills
python3 skills/als-generator/examples/make_example.py
```

作業中のセットを保存してから、`skills/als-generator/examples/out/Example Project/Example 4-4.als` を Live で開きます。音声素材と Set は手元で生成します。

## 必要な環境

- **Extensions SDK** は Extensions 対応の Live Beta と、対象ビルドに対応する [Ableton 公式 SDK](https://ableton.github.io/extensions-sdk/) が必要です。確認した Live 12・13 Beta、Node.js の要件、API 1.0.0 の例からの注意点は [互換性ノート](skills/ableton-extension-sdk/references/compatibility.md) にまとめています。
- **Max for Live** はデバイスをロードする際に必要です。同梱スクリプトで簡単なコンテナ構造を検査できます。
- **Link Audio** は対応アプリとアクセス可能なローカルネットワークが必要です。 [公式 Link SDK](https://github.com/Ableton/link)
- **映像プレビュー**は Python、NumPy、OpenCV、FFmpeg を使います。**MuScriptor** は MPS または CUDA と、別途利用条件のあるモデルウェイトを使います。詳細は各スキルにあります。

## ライセンスと出典

自作のスキルとスクリプトは MIT です。[ALS generator](https://github.com/daitomanabe/als-generator/tree/955c9545b416c28de8edf076e0e7b26c136dc847) は同じ MIT の公開版を固定し、ブラウザ書き出しの手順を追加しました。Ableton と Live は Ableton AG の商標です。このプロジェクトは真鍋大度による独立した取り組みです。 [ライセンス](LICENSE)

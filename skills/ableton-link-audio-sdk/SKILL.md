---
name: ableton-link-audio-sdk
description: Ableton Link SDK (github.com/Ableton/link) の Link Audio 機能 — LAN 越しの オーディオ共有 — を Swift/C++ アプリから使うための実証済み知見。
---

# Ableton Link / Link Audio SDK 実践知見

公開 API とライセンスは [Ableton Link SDK](https://github.com/Ableton/link) を参照。以下の運用知見は Live 12.4 世代の実装が基準。利用する SDK のヘッダーで関数のシグネチャを確認する。

## 0. 全体像

- **Link** = テンポ/ビート/位相/再生状態の同期 (音声は運ばない)
- **Link Audio** = 2025 年に SDK へ追加された LAN オーディオ共有。
  Live 12.4+ / Push / Move / Note がネイティブ対応。Max/TD 向けには
  gluon/Void-LinkAudio がある
- SDK は header-only C++ (`include/ableton/LinkAudio.hpp`) だが、
  Link Audio 対応版の **公式 C ラッパー `extensions/abl_link`** が利用でき、
  Swift からはこれを使うのが最短 (abl_link.cpp 1ファイルをビルドするだけ)
- ライセンス **GPLv2+** (プロプラ利用は Ableton に連絡)。アプリ側も GPL に合わせる

## 1. Swift からの基本形 (abl_link)

```swift
let link = abl_link_create(120.0)                    // struct { void* } → 値渡し
abl_link_audio_set_peer_name(link, "MyApp")
abl_link_enable_start_stop_sync(link, true)
abl_link_enable(link, true)
abl_link_audio_enable_link_audio(link, true)

// タイムライン (毎フレーム呼んで良い)
abl_link_capture_app_session_state(link, state)      // state は create_session_state()
let now  = abl_link_clock_micros(link)
let beat = abl_link_beat_at_time(state, now, 4.0)    // quantum 4 → floor(beat) % 4 で 0..3
let playing = abl_link_is_playing(state)             // Live 側 Start Stop Sync 有効時に反映

// コールバックは Link 管理スレッドで呼ばれる。ctx は Unmanaged で渡す
let ctx = Unmanaged.passUnretained(self).toOpaque()
abl_link_audio_set_channels_changed_callback(link, { ctx in
    Unmanaged<Engine>.fromOpaque(ctx!).takeUnretainedValue().dirty.set(true)
}, ctx)
```

受信 (source):
```swift
// チャンネル列挙 → id で購読。バッファはコールバック内でのみ有効 (即コピー)
let list = abl_link_audio_get_channels(link) // 使用後 free_channel_list
source = abl_link_audio_source_create(link, channel.id, { buf, ctx in
    // buf.info: num_channels(1|2) / num_frames / sample_rate / beat時刻
    // buf.samples: int16 インターリーブ → /32768 で float 化しリングへ
}, ctx)
```

送信 (sink, テストピアや配信側):
```swift
let sink = abl_link_audio_sink_create(link, "MyChannel", 4096)
var h = abl_link_audio_sink_retain_buffer(sink)
if abl_link_audio_sink_buffer_is_valid(&h) {
    // h.samples に int16 を書き、beat 時刻付きで commit
    abl_link_audio_sink_buffer_commit(&h, state, beatsAtBufferBegin, 4.0,
                                      frames, 1, 48000)
}
// sink は「対応する source が現れた時だけ」バッファが valid になる (無駄送信しない設計)
```

## 2. 発見の信頼性 (実運用で必須の3点セット)

コールバック頼みは取りこぼす。必ず併用する:

1. **再探索**: 自分のテストアプリでチャンネル告知が更新されない場合、Link Audio を OFF→ON して再探索する。
2. **2秒ポーリング**: dirty フラグに加えて時間経過でも get_channels し直す
3. **Refresh 操作**: UI に「audio OFF→ON + source 破棄」の再探索ボタンを用意

その他の実測知見:
- 購読 (source 作成) から音が流れ始めるまで **数秒かかる** — UI に案内を出す
- Live は**全トラック + Main** をチャンネルとして公開する。トラック名は重複しうるので
  UI キーは「ピア名 | チャンネル名 (2)」のように一意化する (SwiftUI Picker は重複 ID で壊れる)
- Live の transport 停止中も購読チャンネルからは無音が流れ続ける (フレームは届く)
- /beat 相当は Link タイムライン由来なので、音声より ~100ms (Live の Link Audio
  レイテンシ設定ぶん) 先行しうる

## 3. Live 側設定の罠 (サポートで最頻出)

- **Link と Link Audio は別のスイッチ**。設定 → Link → 「Link Audio: On」にしても、
  **メイン画面左上の LINK トグルが OFF なら何も公開されない**。
  見分け方: Live の設定画面の Peers 欄に "Enable Link to show available peers" と
  出ていたら Link 本体が OFF
- Live 12.4 以降が必要 (それ未満は Void-LinkAudio 等で代替)
- macOS 側: システム設定 → プライバシーとセキュリティ → **ローカルネットワーク** を
  アプリに許可 (Link は UDP マルチキャスト)。Info.plist に
  NSLocalNetworkUsageDescription 必須

## 4. Live なしでの検証 (CLI テストピア)

同一 Mac 上のプロセス間でも Link セッションは成立する。テスト構成:
- `--publish`: sink を作り 440Hz サイン波を beat 時刻付きで commit し続ける偽 Live
- `--probe`: peers 数とチャンネル一覧を 10 秒間表示する診断
  (peers=0 → Link 不通 / peers>0 & channels 空 → 相手の Link Audio が OFF)
- `--rxtest`: 発見 → 購読 → 受信フレーム数/レート/FFT ピークを確認 (E2E)

判定に迷ったら probe の出力がそのままトラブルシュートの分岐になる。

## 5. SPM への組み込み

```swift
.target(name: "CAblLink",
    path: "vendor/link/extensions/abl_link",
    sources: ["src/abl_link.cpp"],
    publicHeadersPath: "include",
    cxxSettings: [
        .headerSearchPath("../../include"),
        .headerSearchPath("../../modules/asio-standalone/asio/include"),
        .define("LINK_PLATFORM_MACOSX", to: "1"),
    ]),
// package: cxxLanguageStandard: .cxx17。vendor/link は git submodule (--recursive 必須)
```

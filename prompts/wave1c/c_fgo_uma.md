---
id: c_fgo_uma
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/c_fgo_uma.json
validate: json
---
# 補完調査ワーカー第2弾（ワーカーID: `c_fgo_uma`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと（fetch_source.py の --worker は `c_fgo_uma`）。
**開始直後に** `data/c_fgo_uma.json` を `{"worker": "c_fgo_uma", "titles": [], "excluded": []}` で作成し、1タイトル終わるごとに上書き保存すること（時間切れ対策）。
出力形式は `prompts/wave1b/fill_hoyo.md` の「出力」節と同じ（titles[].id / facts / model / excluded）。各タイトル最大4分で切り上げる。

## 対象と欠けているキー
- `fategrandorder` Fate/Grand Order: top_rarity_rate（★5サーヴァントの提供割合）, pickup_rate（期間限定ピックアップ★5 1騎の提供割合）。
- `umamusume` ウマ娘: top_rarity_rate（★3育成ウマ娘の提供割合）, pickup_rate（ピックアップ★3 1人の提供割合）, copies_for_max（才能開花/完凸の根拠）。

## 探し方のヒント
- 確率は「提供割合」「排出率」「出現率」「確率表記」で公式サイト内検索。ゲーム内Webビュー（公式ドメイン）、公式ヘルプ/FAQ、
  公式ニュースの静的HTML/AMP/JSON版、他言語の公式ページ（日本版と同一仕様と明記されている場合のみ）を試す。
- パック個数・価格: App Store（https://apps.apple.com/jp/app/...）の「App内課金有り」一覧、または公式の価格表/資金決済法表示。
- 「1回あたり消費量」は「10連=○○個」「○○個（ガチャ10回分）」等の公式記述。
- 見つからないキーは excluded に理由を書く。推測・記憶・攻略サイトは不可。

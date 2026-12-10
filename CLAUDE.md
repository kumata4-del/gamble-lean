# gamble-lean プロジェクト規約（Opus 5.5 xhigh + 並列Swarm構成）

## 目的
日本の主要ギャンブル・宝くじ（JRA中央競馬9券種、年末ジャンボ・ロト等、ボートレース・競輪・toto/BIG）と主要ソシャゲガチャ（10〜15タイトル）の公式仕様を収集し、Lean 4 + Mathlib で「必勝法の不可能性・破産確率・ケリー基準・ガチャ天井期待値」を形式証明したうえで、数千万試行規模のモンテカルロ・シミュレーション、4Kグラフ2枚、X Premium向け長文1投稿の原稿を作成する。

## 並列Swarm役割分担（Opus枠節約のため厳守）
1. **Claude Opus 5.5 xhigh（司令塔1体のみ）**:
   - 全体設計、並列ワーカー統括スクリプト（`scripts/run_swarm.py`）の設計、Mathlibの核となる定理設計・難関証明、`lake build`最終確認、X投稿文の仕上げ。
   - **重要**: Claude自身のサブエージェント（内蔵Swarm）を大量起動するとOpus枠を急消費するため、並列実行は必ず下の OpenCode ワーカー群を `subprocess` / `ThreadPoolExecutor` で並列駆動すること。
2. **調査・検品 Swarm（4〜6並列）：Muse Ember 1.1 Free**
   - 呼び出し: `opencode run -m opencode-go/muse-ember-1.1-free "<指示>"`（PDF・画像は `-f <ファイルパス>` を付与）
   - 担当: JRA・宝くじ・公営競技・ソシャゲ公式の確率表/払戻率/天井仕様の並列調査とJSON抽出、4Kグラフ画像の視覚検品。
   - **コード生成・大規模スクリプト編集はMuseに任せないこと**。
3. **実装・計算 Swarm（3〜4並列）：DeepSeek V4.1 Flash 1017**
   - 呼び出し: `opencode run -m opencode-go/deepseek-v4.1-flash "<指示>"`
   - 担当: NumPy等による数千万〜1億試行モンテカルロ実装（タスク分割して並列生成・並列実行）、matplotlib 4Kグラフ生成・修正、Lean 4定型データ・補助証明コード生成。
   - **重要**: `deepseek-v4.1-flash` には `-f` で画像（PNG等）を渡さないこと（画像検品は必ずMuseに任せ、修正指示テキストだけをDeepSeekに渡す）。
   - 実行前に `opencode models opencode-go` でIDが `opencode-go/deepseek-v4.1-flash` であることを確認する。

## 並列実行の安定化ルール
- 各ワーカーの出力先は必ずファイル分離（例: `data/worker_jra.json`, `data/worker_gacha_1.json`, `logs/<worker>.log`）し、同時書き込み衝突を防ぐ。
- 各ワーカー呼び出しにタイムアウト（例: 300〜600秒）と最大1回の自動リトライを設定する。
- Windows PowerShell 環境では `grep` を使わず `Select-String` または Python を使う。
- 非対話の `opencode run` が stdin 待ちで固まらないよう、Python から呼ぶときは必ず `stdin=subprocess.DEVNULL` を指定する。

## データ検証とGitルール
1. すべての数値は公式一次資料から取得し、`sources_list.md` にURL・取得日・抜粋・ローカル保存ファイルのSHA256を記録する。推測・記憶による補完は禁止。
2. `.gitattributes` で `raw/**` と `pdfs/**` を `-text` にし、改行変換によるハッシュ変化を防ぐ。
3. コミットは必ず2つに分ける：
   - 公開可能なコード・証明・検証済みJSON・`sources_list.md`・グラフ（`x_post_draft.md` は GitHub に上げない。`.gitignore` 済みで手元のみ）
   - 第三者著作物のスナップショット（`raw/`・`pdfs/`）は別コミットにし、公開リモートへpushしない。
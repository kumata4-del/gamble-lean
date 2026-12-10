# gamble-lean — 「ギャンブルに必勝法はない」を Lean 4 で証明する

日本の主要ギャンブル・宝くじ・ソシャゲガチャについて、次の3段階で「期待値」「破産」「天井」を検証したプロジェクトです。

1. **公式一次資料**から払戻率・賞金表・提供割合・天井仕様を取得し、抜粋を機械照合する
2. **Lean 4 + Mathlib** で必勝法の不可能性・マーチンゲール法の崖・破産確率・ケリー基準・ガチャ天井期待値を形式証明する（定理 86 個、`sorry` 0）
3. **計 7,560 万回のモンテカルロ・シミュレーション**で、証明した性質が実際の数字でどう現れるかを確かめる

成果物は X（旧 Twitter）向けの 4K 図版 4 枚と長文投稿原稿 [`x_post_draft.md`](x_post_draft.md) です。

| ① 10万円が溶けるスピード | ② 勝ち残る人の割合と半減スピード |
|---|---|
| ![10万円が溶けるスピードとプラスで終われる人の割合](output/01_ruin_speed_map.png) | ![勝ち残る人の割合の推移と還元率・期待値半減回数](output/02_survival_and_payout.png) |
| **③ マーチンゲール法の罠** | **④ ガチャの天井と 95% ライン** |
| ![マーチンゲール法の成功率と失敗時損失](output/03_martingale_trap.png) | ![ガチャ1体確保までの課金額と回数](output/04_gacha_pity.png) |

## 主な結果

| 結果 | 根拠 |
|---|---|
| 控除率のあるゲームでは、賭け方・やめどき・倍賭けをどう工夫しても **期待収支 = −控除率 × 期待総賭け金**。期待収支が正になる戦略は存在しない | Lean: `Game.expProfit_eq`, `Game.not_exists_winning_strategy` |
| 年末ジャンボ 2026（第1134回）1枚 300 円の期待賞金は **149.995 円**（還元率 49.998%）。300 円未満しか戻らない確率は **88.698675%** | Lean: `Real.jumbo2026_expectedPrize`, `Real.jumbo2026_lossProb`（賞金表から厳密な有理数で計算） |
| 全額を賭け直し続けると、期待資産が半分になるまでの回数は JRA 3連単（72.5%）が単勝（80%）より **1.40〜1.45 倍速い**。WIN5（70%）は 1.59〜1.60 倍 | Lean: `Real.tansho_vs_sanrentan_ratio`, `Real.tansho_vs_win5_ratio` |
| マーチンゲール法（勝率 40%・2倍配当）を 6 段まで続けると成功率 95.3%、失敗時 −63,000 円、1 セッションの期待値 −1,986 円。成功率を上げるほど失敗時の損失は `S/(1−S)` 以上に膨らむ | Lean: `martingaleEV_eq`, `martingaleLoss_ge_success` ＋ 100 万回シミュレーション |
| 定額・倍賭け・ココモ・パーレー・比例賭けのどれでも、平均収支 ÷ 総賭け額 = **−20.0%** | シミュレーション（各 100 万人 × 最大 1,000 回） |
| 期待値が負のゲームでは、ケリー基準の最適な賭け比率は **f* = 0（賭けない）** が唯一の解 | Lean: `kelly_nonpos_edge_unique`, `kelly_criterion` |
| ガチャの期待回数は `(1−(1−p)^N)/p`。天井＋すり抜け後確定は常に天井なし以下。スターレイル／ゼンレスの限定★5 1体は天井ありで約 3.1 万円、天井なしなら約 9.9 万円 | Lean: `gachaExpected_eq`, `pityGuarantee_le_noPity` ＋ 各 100 万回シミュレーション |

## 形式証明（Lean 4）

| ファイル | 内容 |
|---|---|
| [`Gamble/MathModel.lean`](Gamble/MathModel.lean) | 一般理論（51 定理）。§1 必勝法不可能性、§2 マーチンゲール法、§3 破産確率と資産の幾何減衰、§4 ケリー基準、§5 ガチャ天井 |
| [`Gamble/RealGames.lean`](Gamble/RealGames.lean) | 実在ゲームへの適用（35 定理）。宝くじの厳密な期待値、年末ジャンボと JRA・公営競技・スポーツくじ 41 種への必勝法不可能性の適用、半減回数の比較、実在ガチャの期待回数 |
| [`Gamble/RealGamesData.lean`](Gamble/RealGamesData.lean) | 公式資料から自動生成した定数（賞金表・払戻率・排出率）。手で編集しない |
| [`scripts/check_axioms.lean`](scripts/check_axioms.lean) | 主要 19 定理が標準公理（`propext`, `Classical.choice`, `Quot.sound`）のみに依存し、`sorryAx` を含まないことを確認する |

環境: Lean `v4.36.0`、Mathlib `v4.36.0`（[`lean-toolchain`](lean-toolchain), [`lake-manifest.json`](lake-manifest.json)）。

```sh
lake exe cache get                      # Mathlib のビルド済みキャッシュを取得
lake build                              # 0 エラー・sorry 0
lake env lean scripts/check_axioms.lean # 公理の確認
```

## データの出所と検証

すべての数値は公式一次資料から取得しています。推測や記憶による補完はしていません。

1. [`scripts/fetch_source.py`](scripts/fetch_source.py): 資料をバイト単位で保存し、SHA256 と取得日時を `data/sources/*.jsonl` に記録する
2. [`scripts/verify_data.py`](scripts/verify_data.py): `data/*.json` の各ファクトについて、抜粋が保存資料のテキストに完全一致し、数値が抜粋中に現れることを機械照合する。392 件中 385 件が合格し、不合格の 7 件は以降で使わない
3. [`scripts/build_params.py`](scripts/build_params.py): 合格したファクトだけから [`data/model_params.json`](data/model_params.json) を作る（各数値に出典キー付き）
4. [`scripts/gen_lean_data.py`](scripts/gen_lean_data.py): `model_params.json` から `Gamble/RealGamesData.lean` を生成する

出典一覧 [`sources_list.md`](sources_list.md) には、一次資料 364 件（うち数値の根拠として引用 113 件）の URL・取得日時・照合済み抜粋・保存ファイルの SHA256 を載せています。SHA256 の不一致は 0 件です。取得できなかった資料と除外理由も末尾に記録しています。

> **資料の原本（`raw/`・`pdfs/`）はこのリポジトリに含めていません。** 第三者の著作物のためです。`sources_list.md` の URL から同じ資料を取得し、SHA256 で同一性を確かめられます（掲載内容が更新されていればハッシュは変わります）。手順 1〜2 は原本がないと再実行できませんが、手順 3 以降は検証済みの `data/verified/` から再現できます。

対象:

| 分野 | 対象 |
|---|---|
| JRA 中央競馬 | 9 券種の払戻率、人気別成績（2025 年集計、1〜16 番人気） |
| 宝くじ | 年末ジャンボ 2026・年末ジャンボミニ・ロト7/6・ミニロト・ナンバーズ |
| 公営競技・スポーツくじ | ボートレース 7 券種、競輪 9 券種、オートレース 7 券種、toto/BIG 等 9 種 |
| ソシャゲガチャ | 14 タイトルを調査し、確率・天井を公式資料で確認できた 6 タイトルを掲載（うち 4 タイトルは円換算あり） |

## シミュレーション

NumPy（PCG64、シナリオごとに固定シード）による計 7,560 万試行です。同じコードを実行すれば同じ結果が得られます。

| スクリプト | 内容 | 出力 |
|---|---|---|
| [`scripts/sim_survival.py`](scripts/sim_survival.py) | 10 万円（36 種 × 100 万人）と 100 万円（× 10 万人）で、1 回 3,000 円ずつ賭け続けたときの破産・生存（計 3,960 万パス・延べ 62 億回） | `data/sim_survival.json` |
| [`scripts/sim_strategies.py`](scripts/sim_strategies.py) | 必勝法 5 戦略＋比例賭けの対決、マーチンゲール法の段数別検証（計 1,800 万） | `data/sim_strategies.json` |
| [`scripts/sim_gacha.py`](scripts/sim_gacha.py) | ガチャ各タイトル × 天井あり／なし（計 1,800 万） | `data/sim_gacha.json` |

## 図版

[`scripts/plot_ruin_map.py`](scripts/plot_ruin_map.py)（①②）と [`scripts/plot_martingale_gacha.py`](scripts/plot_martingale_gacha.py)（③④）が `output/` に 3840×2160 の PNG を出力します。共通設定は [`scripts/plot_common.py`](scripts/plot_common.py) にあります。

- 配色は色覚多様性に配慮し、全ペア検証に合格した 3 色（JRA・公営競技・宝くじ）だけを使っています。種類の違いはマーカーの形、順序のある量は青の濃淡、天井の有無は塗りとハッチで区別しています。
- 保存時に、文字のはみ出しと重なりを機械的に検査します。問題があれば保存を失敗させます。
- 視覚的な検品は別の AI モデルが画像を見て行いました（記録は `data/qa_f*.json`）。

## 再現手順

```sh
pip install numpy matplotlib pillow pypdf   # 開発時: Python 3.13 / NumPy 2.5 / Matplotlib 3.11 / Pillow 12.3

python scripts/build_params.py        # data/verified/ -> data/model_params.json
python scripts/gen_lean_data.py       # -> Gamble/RealGamesData.lean
lake exe cache get && lake build      # 証明の検査

python scripts/sim_survival.py        # -> data/sim_survival.json
python scripts/sim_strategies.py      # -> data/sim_strategies.json
python scripts/sim_gacha.py           # -> data/sim_gacha.json

python scripts/plot_ruin_map.py       # -> output/01, 02
python scripts/plot_martingale_gacha.py   # -> output/03, 04
```

図版には日本語フォント（Yu Gothic・BIZ UDPGothic・Meiryo のいずれか）が必要です。Windows 環境で作成しました。

## 前提と限界

- 競馬・公営競技の券種シミュレーションは、「全組合せから 1 点を無作為に買い、当たれば平均配当が払い戻される」モデルです。実際の配当分布や人気の偏りは反映していません（JRA 人気別成績を使ったシナリオを除く）。
- ロト等の当せん金は、受託銀行の公式ページに掲載された理論値を使っています。
- ガチャは、日本版の確率・天井・価格を公式資料で確認できたタイトルだけを掲載しています。ソフト天井など公開されていない仕組みは含みません。
- 「期待値がマイナス」は「全員が必ず損をする」という意味ではありません。大勝ちする人も一定数います。ただし平均すると控除率どおりに減ります。
- 数値は 2026 年 12 月 10 日時点の公式資料に基づきます。

## 制作方法

全体設計・主要な証明・図版の仕上げは Claude（Opus）が担当しました。資料調査と画像検品は Muse Ember、シミュレーションと定型コードの生成は DeepSeek が担当し、[OpenCode](https://opencode.ai/) を通して並列実行しています。並列実行のスクリプトは [`scripts/run_swarm.py`](scripts/run_swarm.py) です。各ワーカーへの指示は [`prompts/`](prompts/)、実行記録の要約は [`logs/`](logs/)、プロジェクトの規約は [`CLAUDE.md`](CLAUDE.md) にあります。

## ライセンス

コード・証明・図版・文章は [MIT License](LICENSE) で公開しています。ただし、`sources_list.md` と `data/` に含まれる一次資料からの抜粋の権利は、各出典元に帰属します。

---

このリポジトリはギャンブルや課金を勧めるものでも、禁止するものでもありません。楽しむ場合は、失ってもよい上限を先に決めてください。のめり込みが心配な方は、お住まいの地域の精神保健福祉センターなどの相談窓口にご相談ください。

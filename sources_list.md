# sources_list — 一次資料一覧

すべての数値は以下の一次資料（または明示した公開統計・ストア掲載）から `scripts/fetch_source.py` で取得し、
原本を `raw/`（HTML）・`pdfs/`（PDF）にバイト単位で保存した。SHA256 は保存ファイルのハッシュ（本ファイル生成時に再計算し取得時の記録と照合済み）。
抜粋は `scripts/verify_data.py` が保存テキストとの完全一致を機械照合した「検証済みファクト」のみ掲載。
※ `raw/`・`pdfs/` は第三者著作物のため公開リモートには push しない（別コミット）。

## c_ba_genshin（worker: `c_ba_genshin`）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=196
  - 取得日時: 2026-12-10T18:45:19+09:00 / HTTP 200 / 69,619 bytes
  - 保存: `raw/c_ba_genshin/ba196_api.json`  SHA256: `e9f272aedce971fa01bafe8f0ecba6bc534ab8c100e173c224167176929e6691`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=204
  - 取得日時: 2026-12-10T18:45:19+09:00 / HTTP 200 / 32,120 bytes
  - 保存: `raw/c_ba_genshin/ba204_api.json`  SHA256: `3f32a4fe86d5fe8d81d4ed5ead429596cb96148055290bd6f7d3b79162667c18`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=186
  - 取得日時: 2026-12-10T18:45:20+09:00 / HTTP 200 / 32,611 bytes
  - 保存: `raw/c_ba_genshin/ba186_api.json`  SHA256: `e7399fd4fe26db4976f02950451ca2c94c85d82cc3650ce61b588f12b0efb121`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=344
  - 取得日時: 2026-12-10T18:45:36+09:00 / HTTP 200 / 61,717 bytes
  - 保存: `raw/c_ba_genshin/ba344_api.json`  SHA256: `83bb2ee0e21185749547365efcfe5cb0234e4a9b4907a5f0d6954413bc9dc05d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://operation-webstatic.hoyoverse.com/gacha_info/hk4e/os_asia/63b9ded06306324b49d66968ca2f4b17d87f9b6a/ja-jp.json
  - 取得日時: 2026-12-10T18:45:47+09:00 / HTTP 200 / 19,038 bytes
  - 保存: `raw/c_ba_genshin/genshin_gacha.json`  SHA256: `6103fe64737d48488ef9521f8cba78222898dcde3e7f51f04cc32113c3ca7148`（再計算: 一致）
  - 検証済み抜粋（7件）:
    - `pickup_share` = 0.55 ← 「「掴みし明光」が発動した場合を含め、★5キャラクターを獲得する際に、今期のピックアップ★5キャラクター「隙を過ぐ仙駒、幽隠の泉·兹白(岩)」が出現する総合確率は55.000%となります。」
    - `pickup_rate` = 0.5 ← 「祈願で★5キャラクターが出現した時、50.000%の基礎確率で（すなわち「掴みし明光」の発動を含まない場合）、今期のピックアップ★5キャラクター「隙を過ぐ仙駒、幽隠の泉·兹白(岩)」を獲得できます。」
    - `top_rarity_rate` = 0.006 ← 「今期のイベント祈願・「豊穣の要」において、★5キャラクターの基礎出現確率は0.600%です。総合出現確率（天井を含めて）は1.600%です。最大90連祈願で必ず★5キャラクターを獲得できます。」
    - `consolidated_top_rate` = 0.016 ← 「期のイベント祈願・「豊穣の要」において、★5キャラクターの基礎出現確率は0.600%です。総合出現確率（天井を含めて）は1.600%です。最大90連祈願で必ず★5キャラクターを獲得できます。」
    - `pickup_share` = 0.55 ← 「る際に、今期のピックアップ★5キャラクター「隙を過ぐ仙駒、幽隠の泉·兹白(岩)」が出現する総合確率は55.000%となります。\nまた、★5キャラクターを獲得した時に、ピックアップ★5キャラクターを獲得できず、次の規定回数内でピックアップ★5キャラクターを獲得するということ」
    - `hard_pity_pulls` = 90 ← 「ラクターの基礎出現確率は0.600%です。総合出現確率（天井を含めて）は1.600%です。最大90連祈願で必ず★5キャラクターを獲得できます。」
    - `guarantee_after_lost` = True ← 「今回の祈願で獲得した★5キャラクターが今期のピックアップキャラクターではなかった場合、次に当祈願で★5キャラクターを獲得した時に必ず今期のピックアップ★5キャラクターを獲得できます。」

- **URL**: https://genshin.hoyoverse.com/ja/news/detail/104538
  - 取得日時: 2026-12-10T18:45:56+09:00 / HTTP 200 / 11,355 bytes
  - 保存: `raw/c_ba_genshin/genshin_release_rewards.html`  SHA256: `d928e9f141d12d5d48b258661bdeac9e90ec91bb5841f0a6b93baad3fb78fae3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.hoyolab.com/article/16812
  - 取得日時: 2026-12-10T18:46:11+09:00 / HTTP 200 / 7,213 bytes
  - 保存: `raw/c_ba_genshin/genshin_hoyolab16812.html`  SHA256: `827050803b9257ec696b7b0ad7f720623566eee7c2e17063f7d61755fd6363a3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://genshin.mihoyo.com/ja/news/detail/104538
  - 取得日時: 2026-12-10T18:46:33+09:00 / HTTP 200 / 11,355 bytes
  - 保存: `raw/c_ba_genshin/genshin_mihoyo104538.html`  SHA256: `d928e9f141d12d5d48b258661bdeac9e90ec91bb5841f0a6b93baad3fb78fae3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000000236.000096124.html
  - 取得日時: 2026-12-10T18:47:57+09:00 / HTTP 200 / 268,057 bytes
  - 保存: `raw/c_ba_genshin/genshin_pr236.html`  SHA256: `0176bb47589a32b824b67549f92a7c7ad506322473ab7aad08b92cec34d0ee36`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://sg-public-api-static.hoyoverse.com/content_v2_user/app/a1b1f9d3315447cc/getContent?iAppId=32&iInfoId=104538&sLangKey=ja-jp&iAround=0
  - 取得日時: 2026-12-10T18:48:24+09:00 / HTTP 200 / 2,889 bytes
  - 保存: `raw/c_ba_genshin/genshin_news104538.json`  SHA256: `fd7c06ea57bc58dc02429c0279b81998b4f8da635e69cb32c741acf9df7c3f1a`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://apps.apple.com/jp/app/id6446659989
  - 取得日時: 2026-12-10T18:49:36+09:00 / HTTP 200 / 1,044,479 bytes
  - 保存: `raw/c_ba_genshin/gakumas_appstore.html`  SHA256: `290ca4213999ccbe7a4f4698aedc8fedad7775118d8d2e9e1115261c0d575bff`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://payment.yostar.co.jp/product?id=cq3p6brhl8o5o06udbk0
  - 取得日時: 2026-12-10T18:50:20+09:00 / HTTP 200 / 880 bytes
  - 保存: `raw/c_ba_genshin/ba_pay_product.html`  SHA256: `025ab24f53bc5c8a3dd3ff25ba0eaaed24b57664ed80d670e4549e760a0cc3ef`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E9%9D%92%E8%BC%9D%E7%9F%B3%E2%85%A6
  - 取得日時: 2026-12-10T18:50:44+09:00 / HTTP 200 / 77 bytes
  - 保存: `raw/c_ba_genshin/ba_faq_seikishi7.json`  SHA256: `8d237f9b0696ec5405396dfd2235aeb199884a9462f869ea65380aa276956093`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://bnent.jp/gk_webstore_gk_m/
  - 取得日時: 2026-12-10T18:51:35+09:00 / HTTP 200 / 3,936 bytes
  - 保存: `raw/c_ba_genshin/gakumas_webstore.html`  SHA256: `df68cbb70547ce888359a494449cee16e92efd306c69aae778b7674a07d9fe3e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webstore.game-gakuen-idolmaster.jp/api/v1/shopItems
  - 取得日時: 2026-12-10T18:53:42+09:00 / HTTP 200 / 9,768 bytes
  - 保存: `raw/c_ba_genshin/gakumas_webstore_items.json`  SHA256: `482349e6154adf1800ad7cf54a83a9c4758e7ee32323b39e512f489857362ede`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 29400 ← 「"name":"ジュエル26,100個","price":29400」
    - `pack_currency_amount` = 26100 ← 「"name":"有償ジュエル","quantityText":"26,100"」

## c_fgo_uma（worker: `c_fgo_uma`）

- **URL**: https://webview.fate-go.jp/webview/summon/gacha-description_1after_story.html
  - 取得日時: 2026-12-10T18:45:03+09:00 / HTTP 200 / 3,132 bytes
  - 保存: `raw/c_fgo_uma/fgo_story_summon_detail.html`  SHA256: `7b7a989556512415454b893edb6fc8ecf7274e92ec84d879bb4b1cd93a26bc1f`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `top_rarity_rate` = 0.01 ← 「聖晶石召喚 提供割合 | サーヴァント | 概念礼装 | ★★★★★ | 1.0% | ★★★★★ | 4.0%」
    - `top_rarity_rate` = 0.01 ← 「聖晶石召喚 提供割合 | サーヴァント | 概念礼装 | ★★★★★ | 1.0% | ★★★★★ | 4.0%」

- **URL**: https://view.fate-go.jp/webview/summon/25_jacyu/2025_extra_59_header.html
  - 取得日時: 2026-12-10T18:45:13+09:00 / HTTP 200 / 18,779 bytes
  - 保存: `raw/c_fgo_uma/fgo_pickup2025_header.html`  SHA256: `8f90f5158f147ea3b2798179f32a243cef5d490a498fc045595d461669400cdb`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://cygames.com/en/games/umamusume_en/
  - 取得日時: 2026-12-10T18:46:54+09:00 / HTTP 200 / 72,471 bytes
  - 保存: `raw/c_fgo_uma/cygames_uma_en.html`  SHA256: `f66eab88ea1393966365078ddb5370c9dfb893b9fbf22272b3f724c917349be3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.com/
  - 取得日時: 2026-12-10T18:47:05+09:00 / HTTP 200 / 26,430 bytes
  - 保存: `raw/c_fgo_uma/uma_global_top.html`  SHA256: `de11c13d57747d75a9af17145623745592f77f67ce9f7cc1febaaf47f7814630`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://m.cafe.daum.net/umamusume-kor/bvq6/280
  - 取得日時: 2026-12-10T18:47:42+09:00 / HTTP 200 / 72,790 bytes
  - 保存: `raw/c_fgo_uma/uma_kr_dash280.html`  SHA256: `b9902a38063435a97eb03c4b6468c112edd79d73a191aaaf7e47722ae8675cb7`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://m.cafe.daum.net/umamusume-kor/bvq6/281
  - 取得日時: 2026-12-10T18:47:55+09:00 / HTTP 200 / 140,659 bytes
  - 保存: `raw/c_fgo_uma/uma_kr_bvq6_281.html`  SHA256: `dacc682c3aa9ae898ac76f33fa4a02e10f8eef63538d43265ac5f0e1b38d5961`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3415
  - 取得日時: 2026-12-10T18:48:22+09:00 / HTTP 200 / 103,157 bytes
  - 保存: `raw/c_fgo_uma/uma3415_api.json`  SHA256: `37a4cf151bb210c5759356132db59e7d5d3fc54c49a53731c6138826d5fe49d8`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `copies_for_max` = 5 ← 「\u300c5.5th Anniversary\u8a18\u5ff5\u30ed\u30b0\u30a4\u30f3\u30dc\u30fc\u30ca\u30b9\u300d\u3068\u5408\u308f\u305b\u308b\u30685\u679a\u306a\u306e\u3067」

- **URL**: https://guide.netmarble.com/fgok/1830
  - 取得日時: 2026-12-10T18:49:14+09:00 / HTTP 200 / 5,777,308 bytes
  - 保存: `raw/c_fgo_uma/fgo_kr_guide1830.html`  SHA256: `3a2b8b0599b3dac7dfd8fa37cab2c09514dfce3777dc29ec44d2cfe9925dd759`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `pickup_rate` = 0.008004 ← 「| ★★★★★ | 프리텐더 | 레이디 아발론 | 0.8004% | ★★★★ | 세이버 | 가레스 | 2.1025%」

- **URL**: https://cafe.daum.net/umamusume-kor/bvq6/282
  - 取得日時: 2026-12-10T18:49:33+09:00 / HTTP 200 / 1,666 bytes
  - 保存: `raw/c_fgo_uma/uma_kr_bvq6_282b.html`  SHA256: `3424383703345f992e3a6c9cb8af7cb1faf3689d811b23cc21959688621aa5d6`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.com/news/
  - 取得日時: 2026-12-10T18:50:13+09:00 / HTTP 200 / 15,632 bytes
  - 保存: `raw/c_fgo_uma/uma_global_news.html`  SHA256: `692dc7d13855aed9628103097ce0245d4c32872603d8d85178c234f37aaf0d18`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://m.cafe.daum.net/umamusume-kor/bvq6/1
  - 取得日時: 2026-12-10T18:51:40+09:00 / HTTP 200 / 38,632 bytes
  - 保存: `raw/c_fgo_uma/uma_kr_board1.html`  SHA256: `ea708321ea91993ee14f42f1071665e3e62dcd79a59860d0a35cb6fee09029dc`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://m.cafe.daum.net/umamusume-kor/bvq6/326
  - 取得日時: 2026-12-10T18:52:16+09:00 / HTTP 200 / 61,165 bytes
  - 保存: `raw/c_fgo_uma/uma_kr_bvq6_326.html`  SHA256: `ef11a4df4af9c42d97359edcaefbad80db685dc614b759b49a9c84aa66ecbd95`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://m.cafe.daum.net/umamusume-kor/bvq6/327
  - 取得日時: 2026-12-10T18:52:17+09:00 / HTTP 200 / 134,005 bytes
  - 保存: `raw/c_fgo_uma/uma_kr_bvq6_327.html`  SHA256: `6018db29ac0c2447b1b5da7dcf1c66b645fedca689137da8e43dd98c095d54b7`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://m.cafe.daum.net/umamusume-kor/bvq6/330
  - 取得日時: 2026-12-10T18:52:19+09:00 / HTTP 200 / 133,821 bytes
  - 保存: `raw/c_fgo_uma/uma_kr_bvq6_330.html`  SHA256: `5ed49b3191589035bc965a9adb0151e1dae500ccba395f35fd2b7416e3c2ff14`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `top_rarity_rate` = 0.03 ← 「| ★★★ | 3.00000% | 3.00000% | ★★ | 18.00000% | 97.00000%」
    - `pickup_rate` = 0.0075 ← 「| ★★★ | [Éclat d'été] 비블로스 | 0.75000% | 0.75000%」

- **URL**: https://m.cafe.daum.net/umamusume-kor/bvq6/331
  - 取得日時: 2026-12-10T18:52:21+09:00 / HTTP 200 / 412,854 bytes
  - 保存: `raw/c_fgo_uma/uma_kr_bvq6_331.html`  SHA256: `0e3f0ea1984fbc153454e70d0eebca085a30289647a6da645e60bb41e70b3985`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://m.cafe.daum.net/umamusume-kor/bvq6/332
  - 取得日時: 2026-12-10T18:52:22+09:00 / HTTP 200 / 313,447 bytes
  - 保存: `raw/c_fgo_uma/uma_kr_bvq6_332.html`  SHA256: `c6aeec784d25ea89ceba5a74b289097724476b1ee392a0ffba2f115f5d15d70c`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## c_gbf_sekai（worker: `c_gbf_sekai`）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/c00ed5749eb00c75cbfc704d915a4cba96528204.json
  - 取得日時: 2026-12-10T18:44:51+09:00 / HTTP 200 / 3,289 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_pickup_total12.json`  SHA256: `d71c3d774cfd7d16ef7ab735a95f23978be79edc3fffe80c4452aa1463f6507f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/webstore
  - 取得日時: 2026-12-10T18:44:58+09:00 / HTTP 200 / 70,309 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_webstore.html`  SHA256: `d9bfb27fefb54107d2e449939954e55e0fe3aeebecd80995a8fd272358a2aa28`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「￥10,000」
    - `pack_price_yen` = 10000 ← 「￥10,000」

- **URL**: https://pjsekai.sega.jp/webstore/payment
  - 取得日時: 2026-12-10T18:45:08+09:00 / HTTP 200 / 34,760 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_webstore_payment.html`  SHA256: `2807dabd8fc17f7bc4d7ebc26c8d7bd64ea23b9e6f540a7155dfa152436584d5`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/webstore/transactions
  - 取得日時: 2026-12-10T18:45:16+09:00 / HTTP 200 / 34,812 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_webstore_transactions.html`  SHA256: `5ae845dffd9331848f1536574e93828377a2f2ece966afca6f4c23a346d19e3d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://play.google.com/store/apps/details?id=com.sega.pjsekai&hl=ja
  - 取得日時: 2026-12-10T18:45:38+09:00 / HTTP 200 / 1,312,895 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_googleplay.html`  SHA256: `62f9b7400d8dbef167d8e11caae8c050980495ddf5166a9e1ef801ffeba8ebeb`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://play.google.com/store/apps/details?id=jp.mbga.a12016007.lite&hl=ja
  - 取得日時: 2026-12-10T18:46:05+09:00 / HTTP 200 / 1,231,316 bytes
  - 保存: `raw/c_gbf_sekai/granblue_googleplay.html`  SHA256: `600cf3ff80a3e2f15fecba700f1e61a7e8ac14317779737949e104f984a7a09b`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webstore.cygames.com/en/granbluefantasy/
  - 取得日時: 2026-12-10T18:47:20+09:00 / HTTP 200 / 78,678 bytes
  - 保存: `raw/c_gbf_sekai/gbf_webstore_en.html`  SHA256: `b011424361e32bdb2594232dbee6d946acb5e58d00dd42d090119559f2ec1fc3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webstore.cygames.com/en/granbluefantasy/__data.json
  - 取得日時: 2026-12-10T18:47:44+09:00 / HTTP 200 / 17,210 bytes
  - 保存: `raw/c_gbf_sekai/gbf_webstore_en_data.json`  SHA256: `635dd06c47516147d7edd3cd608d21f1e7b5cc3d3a8a404e50f05f09830fe18e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webstore.cygames.com/en/granbluefantasy/__data.json?x-sveltekit-invalidated=01
  - 取得日時: 2026-12-10T18:47:53+09:00 / HTTP 200 / 17,210 bytes
  - 保存: `raw/c_gbf_sekai/gbf_webstore_en_data2.json`  SHA256: `635dd06c47516147d7edd3cd608d21f1e7b5cc3d3a8a404e50f05f09830fe18e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.jp/pages/?p=45474
  - 取得日時: 2026-12-10T18:50:03+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/c_gbf_sekai/gbf_9th_anniv.html`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/rcms-api/1/wp_news/details/p45474?_lang=ja
  - 取得日時: 2026-12-10T18:50:20+09:00 / HTTP 200 / 96,547 bytes
  - 保存: `raw/c_gbf_sekai/gbf_p45474.json`  SHA256: `1629d530e6640e5fd5305c9c4de10561675991ae78437cb274307f3c4c7b9eee`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000006820.000005397.html
  - 取得日時: 2026-12-10T18:50:58+09:00 / HTTP 200 / 316,133 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_prtimes_5th.html`  SHA256: `f3cb172f720f5d8baa1cd48c80b2eed1915c6af9dbc81b2d18660db8dd5f6f22`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/faq/index.json
  - 取得日時: 2026-12-10T18:51:07+09:00 / HTTP 200 / 274,135 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_faq.json`  SHA256: `463b248c84dbde82c635509e2c53d418b5d1217968e1440b8dd1d4083369c79a`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/index.json
  - 取得日時: 2026-12-10T18:51:20+09:00 / HTTP 200 / 147,678 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_news_index.json`  SHA256: `b54db8f9ac8adae50219385db244d9595805fc9f8d403280b27dbc3f97cd825d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/api/v1/shopItems/2012
  - 取得日時: 2026-12-10T18:52:39+09:00 / HTTP 200 / 1,371 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_shopitem2012.json`  SHA256: `90fc6f7cccffdf0f675aa5554b9a4778c44683537a3bd53273e2b7d279f16801`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「"name":"クリスタルG","price":10000」
    - `pack_currency_amount` = 10500 ← 「"name":"クリスタル（有償）","quantity":10500」

- **URL**: https://granbluefantasy.com/rcms-api/1/news/list?_lang=ja&limit=5
  - 取得日時: 2026-12-10T18:57:34+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/c_gbf_sekai/gbf_news_list.json`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/rcms-api/1/wp_news/details/p62908?_lang=ja
  - 取得日時: 2026-12-10T18:57:48+09:00 / HTTP 200 / 29,005 bytes
  - 保存: `raw/c_gbf_sekai/gbf_p62908.json`  SHA256: `67223a5132e0e5f163f330d56c381f2acf87ece6b798aee106d8c2c47ccaf641`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.colorfulstage.com/
  - 取得日時: 2026-12-10T18:58:55+09:00 / HTTP 200 / 9,623 bytes
  - 保存: `raw/c_gbf_sekai/pjsekai_en_top.html`  SHA256: `be162da74c60eec47a23477ecb3ffbeb4cda22e5c91805c3eb7145983edf033e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## c_misc2（worker: `c_misc2`）

- **URL**: https://www.arknights.jp/api/resource/news/detail?id=360
  - 取得日時: 2026-12-10T18:45:58+09:00 / HTTP 200 / 41,555 bytes
  - 保存: `raw/c_misc2/arknights_news360.json`  SHA256: `25dcc941745e0e76e09ad32b0a9d4c84f7e05b81d1802c88c3c51a5dcd2bbaed`（再計算: 一致）
  - 検証済み抜粋（10件）:
    - `soft_pity_start` = 51 ← 「50回連続で「★6オペレーター」をスカウトできなかった場合、51回目の【中堅スカウト】では「★6オペレーター」の提供割合が2%から4%まで上昇します」
    - `soft_pity_step` = 0.02 ← 「52回目では提供割合が6%となり、以後「★6オペレーター」が提供されるまで1回毎に提供割合が2%ずつ上昇していき、99回目で100%となり」
    - `top_rarity_rate` = 0.02 ← 「【中堅スカウト】全体の提供割合はリセットされて2%に戻ります」
    - `hard_pity_pulls` = 99 ← 「99回目で100%となり「★6オペレーター」を確実にスカウトできます」
    - `currency_per_pull` = 600 ← 「合成玉 × 600、またはスカウト券 × 1、もしくは中堅スカウト券 × 1を消費して1回スカウトできます」
    - `guarantee_after_lost` = True ← 「連続で150回スカウトを行ってもピックアップ中の「★6オペレーター」をスカウトできなかった場合、次に「★6オペレーター」をスカウトした際は必ずピックアップ中の「★6オペレーター」になります」
    - `top_rarity_rate` = 0.02 ← 「「★6オペレーター」の提供割合が2%から4%まで上昇します」
    - `hard_pity_pulls` = 99 ← 「99回目で100%となり「★6オペレーター」を確実にスカウトできます」
    - `currency_per_pull` = 600 ← 「合成玉 × 600、またはスカウト券 × 1、もしくは中堅スカウト券 × 1を消費して1回スカウトできます」
    - `guarantee_after_lost` = True ← 「次に「★6オペレーター」をスカウトした際は必ずピックアップ中の「★6オペレーター」になります」

- **URL**: https://www.arknights.jp/api/resource/news/detail?id=274
  - 取得日時: 2026-12-10T18:45:59+09:00 / HTTP 200 / 11,607 bytes
  - 保存: `raw/c_misc2/arknights_news274.json`  SHA256: `ff7324326535eb73765b2b8fdbd96c02ba74c2c8036cc510534d9ac530d15b69`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_currency_amount` = 84 ← 「純正源石採掘プランⅥ：純正源石250個（有償分84個＋無償分166個）」
    - `pack_currency_amount` = 84 ← 「純正源石採掘プランⅥ：純正源石250個（有償分84個＋無償分166個）」

- **URL**: https://apps.apple.com/jp/app/%E3%82%A2%E3%83%BC%E3%82%AF%E3%83%8A%E3%82%A4%E3%83%84/id1478990007
  - 取得日時: 2026-12-10T18:48:05+09:00 / HTTP 200 / 804,489 bytes
  - 保存: `raw/c_misc2/arknights_appstore.html`  SHA256: `75ff3395eb61af90b988027ced139f8bfc5f668497ba7c3b7f288bd68f2ee008`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「純正源石採掘プランⅥ ¥10,000」
    - `pack_price_yen` = 10000 ← 「純正源石採掘プランⅥ ¥10,000」

- **URL**: https://na-community.playerinfinite.com/api/gpts.information_feeds_svr.InformationFeedsSvr/GetContentInfoById?content_id=3ef6b96ba70c5a495ea82f7a0f0384d07f7c
  - 取得日時: 2026-12-10T18:48:06+09:00 / HTTP 200 / 31,099 bytes
  - 保存: `raw/c_misc2/nikke_news_prika.json`  SHA256: `ace65728a58a73077c33144e650f57d867e1ffe68f94eafc05db063c36b408f2`（再計算: 一致）
  - 検証済み抜粋（6件）:
    - `top_rarity_rate` = 0.04 ← 「特殊募集のSSRニケの排出率は4％であり、そのうちSSRニケ「プリカ」の排出率は2％です」
    - `pickup_rate` = 0.02 ← 「特殊募集のSSRニケの排出率は4％であり、そのうちSSRニケ「プリカ」の排出率は2％です」
    - `exchange_pulls` = 200 ← 「ゴールドマイレージチケットを200枚集めると、マイレージショップで「プリカ」と交換できます」
    - `top_rarity_rate` = 0.04 ← 「特殊募集のSSRニケの排出率は4％であり、そのうちSSRニケ「プリカ」の排出率は2％です」
    - `pickup_rate` = 0.02 ← 「特殊募集のSSRニケの排出率は4％であり、そのうちSSRニケ「プリカ」の排出率は2％です」
    - `exchange_pulls` = 200 ← 「ゴールドマイレージチケットを200枚集めると、マイレージショップで「プリカ」と交換できます」

- **URL**: https://apps.apple.com/jp/app/%E5%8B%9D%E5%88%A9%E3%81%AE%E5%A5%B3%E7%A5%9E-nikke/id1585915174
  - 取得日時: 2026-12-10T18:48:07+09:00 / HTTP 200 / 997,603 bytes
  - 保存: `raw/c_misc2/nikke_appstore.html`  SHA256: `1a3efc8e27d12ec1a4a93dece96eb76f4ba170576c54efbaad661c12d2bf4d03`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pass.levelinfinite.com/shop
  - 取得日時: 2026-12-10T18:48:29+09:00 / HTTP 200 / 87,899 bytes
  - 保存: `raw/c_misc2/nikke_pass_shop.html`  SHA256: `396853cbe2637ec396783564554a65746919cd208940ec5072cbcfc688103dc8`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## d_ba（worker: `d_ba`）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=228
  - 取得日時: 2026-12-10T18:56:21+09:00 / HTTP 200 / 59,874 bytes
  - 保存: `raw/d_ba/ba228_api.json`  SHA256: `e083c349028c01f290adecad8e3d0edb1aeda1e50ff399dda233473980dd20b8`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `top_rarity_rate` = 0.03 ← 「★3生徒の排出率が従来の2.5％から3％に引き上げます」

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=628
  - 取得日時: 2026-12-10T18:56:21+09:00 / HTTP 200 / 11,811 bytes
  - 保存: `raw/d_ba/ba628_api.json`  SHA256: `ec1590758dc1a4045a027edcf92ec187591fa056d305d6a276da6289802369a4`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `top_rarity_rate` = 0.03 ← 「・本募集期間中は、★3生徒さんの排出率が通常の3％から6％へと引き上げられます。」
    - `exchange_pulls` = 200 ← 「・生徒さん1名の「呼び出し」に必要な「呼び出しポイント」は「200」となっております。」

- **URL**: https://apps.apple.com/jp/app/id1515877221
  - 取得日時: 2026-12-10T18:56:22+09:00 / HTTP 200 / 712,690 bytes
  - 保存: `raw/d_ba/ba_appstore.html`  SHA256: `84825e7197f11954c242411b8b0752ec0102c0551873113d70312f836041b58f`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「青輝石Ⅶ（premium） ¥10,000」
    - `pack_price_yen` = 10000 ← 「青輝石Ⅶ（premium） ¥10,000」

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E9%9D%92%E8%BC%9D%E7%9F%B3%E2%85%B7
  - 取得日時: 2026-12-10T18:56:51+09:00 / HTTP 200 / 77 bytes
  - 保存: `raw/d_ba/ba_faq_seikishi7.json`  SHA256: `8d237f9b0696ec5405396dfd2235aeb199884a9462f869ea65380aa276956093`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E6%8E%92%E5%87%BA%E7%8E%87
  - 取得日時: 2026-12-10T18:56:51+09:00 / HTTP 200 / 77 bytes
  - 保存: `raw/d_ba/ba_faq_haisyutsu.json`  SHA256: `8d237f9b0696ec5405396dfd2235aeb199884a9462f869ea65380aa276956093`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=344
  - 取得日時: 2026-12-10T18:56:52+09:00 / HTTP 200 / 61,717 bytes
  - 保存: `raw/d_ba/ba344_api.json`  SHA256: `83bb2ee0e21185749547365efcfe5cb0234e4a9b4907a5f0d6954413bc9dc05d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://play.google.com/store/apps/details?id=com.YostarJP.BlueArchive&hl=ja
  - 取得日時: 2026-12-10T18:57:01+09:00 / HTTP 200 / 1,250,630 bytes
  - 保存: `raw/d_ba/ba_gplay.html`  SHA256: `b97810d20b20e03de1901c787ca258340a6e196813a12900b361b2617af1146e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## d_fgo（worker: `d_fgo`）

- **URL**: https://webview.fate-go.jp/webview/summon/gacha-description_1after_story.html
  - 取得日時: 2026-12-10T19:02:42+09:00 / HTTP 200 / 3,132 bytes
  - 保存: `raw/d_fgo/fgo_story_summon.html`  SHA256: `7b7a989556512415454b893edb6fc8ecf7274e92ec84d879bb4b1cd93a26bc1f`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `top_rarity_rate` = 0.01 ← 「聖晶石召喚 提供割合 | サーヴァント | 概念礼装 | ★★★★★ | 1.0% | ★★★★★ | 4.0%」
    - `top_rarity_rate` = 0.01 ← 「聖晶石召喚 提供割合 | サーヴァント | 概念礼装 | ★★★★★ | 1.0% | ★★★★★ | 4.0%」

- **URL**: https://online.aniplex.co.jp/info/prepaidcards.html
  - 取得日時: 2026-12-10T19:02:42+09:00 / HTTP 200 / 545,925 bytes
  - 保存: `raw/d_fgo/fgo_prepaid.html`  SHA256: `434bb1151189e3717b0a5b618feb6f197df5ef541ba2c25a48e8f6c6c3610c67`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `pack_price_yen` = 10000 ← 「アプリ内で10,000円で販売されている聖晶石セット(合計168個)が9,700円とお得にご購入いただけます。」
    - `pack_currency_amount` = 168 ← 「アプリ内で10,000円で販売されている聖晶石セット(合計168個)が9,700円とお得にご購入いただけます。」
    - `pack_price_yen` = 10000 ← 「アプリ内で10,000円で販売されている聖晶石セット(合計168個)が9,700円とお得にご購入いただけます。」
    - `pack_currency_amount` = 168 ← 「アプリ内で10,000円で販売されている聖晶石セット(合計168個)が9,700円とお得にご購入いただけます。」

## d_uma（worker: `d_uma`）

- **URL**: https://support.umamusume.jp/faq/
  - 取得日時: 2026-12-10T18:58:19+09:00 / HTTP 200 / 419,129 bytes
  - 保存: `raw/d_uma/uma_faq_jp.html`  SHA256: `751f5200bf5ed44ba1875b662c5dc8fdb181eeae52265b8dd334c8fa62a81d72`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `guarantee_after_lost` = False ← 「ガチャを特定回数引くことで必ずご希望の育成ウマ娘やサポートカードがガチャから出現する仕組みではございません」

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3567
  - 取得日時: 2026-12-10T18:58:26+09:00 / HTTP 200 / 9,769 bytes
  - 保存: `raw/d_uma/uma3567_api.json`  SHA256: `6fcf5d90eded2ff4d3c224c2b4551b88128f78dffc6d8ea634a2416a8413ff88`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `exchange_pulls` = 200 ← 「3\u4e2d\u306b\u4f7f\u7528\u3057\u306a\u304b\u3063\u305f200Pt\u672a\u6e80\u306e\u300c\u80b2\u6210\u30a6\u30de\u5a18\u4ea4\u63dbPt\u」
    - `exchange_pulls` = 200 ← 「06b\u4f7f\u7528\u3057\u306a\u304b\u3063\u305f200Pt\u672a\u6e80\u306e\u300c\u80b2\u6210\u30a6\u30de\u5a18\u4ea4\u63dbPt\u300d\」

- **URL**: https://apps.apple.com/jp/app/%E3%82%A6%E3%83%9E%E5%A8%98-%E3%83%97%E3%83%AA%E3%83%86%E3%82%A3%E3%83%BC%E3%83%80%E3%83%BC%E3%83%93%E3%83%BC/id1325457827
  - 取得日時: 2026-12-10T18:58:33+09:00 / HTTP 200 / 884,357 bytes
  - 保存: `raw/d_uma/uma_appstore.html`  SHA256: `157af289f4726bd91a06a155d42415fb3d1ce7870ff0e97995987a132182bf90`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `pack_price_yen` = 10000 ← 「ジュエル 5000個 ¥10,000」
    - `pack_currency_amount` = 5000 ← 「ジュエル 5000個 ¥10,000」
    - `pack_price_yen` = 10000 ← 「ジュエル 5000個 ¥10,000」
    - `pack_currency_amount` = 5000 ← 「ジュエル 5000個 ¥10,000」

## ガチャ補完: FGO/ブルアカ（worker: `fill_fgo_ba`）

- **URL**: https://news.fate-go.jp/2026/10/grand_substitute_pu
  - 取得日時: 2026-12-10T18:28:49+09:00 / HTTP 200 / 27,722 bytes
  - 保存: `raw/fill_fgo_ba/fgo_pu.html`  SHA256: `fcb805c9962b4487fef7a87876fe7a9860829323da7e9042e360bd4bb1143986`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `hard_pity_pulls` = 330 ← 「・期間限定ピックアップ召喚において、329回以内にピックアップ対象の★5(SSR)サーヴァントが召喚されなかった場合、330回目の召喚をおこなった際にピックアップ対象の★5(SSR)サーヴァントを必ず1騎「確定召喚」できます。」
    - `guarantee_after_lost` = False ← 「・期間限定ピックアップ召喚において、329回以内にピックアップ対象の★5(SSR)サーヴァントが召喚されなかった場合、330回目の召喚をおこなった際にピックアップ対象の★5(SSR)サーヴァントを必ず1騎「確定召喚」できます。」
    - `hard_pity_pulls` = 330 ← 「おいて、329回以内にピックアップ対象の★5(SSR)サーヴァントが召喚されなかった場合、330回目の召喚をおこなった際にピックアップ対象の★5(SSR)サーヴァントを必ず1騎「確定召喚」できます。」
    - `guarantee_after_lost` = False ← 「・期間限定ピックアップ召喚において、329回以内にピックアップ対象の★5(SSR)サーヴァントが召喚されなかった場合、330回目の召喚をおこなった際にピックアップ対象の★5(SSR)サーヴァントを必ず1騎「確定召喚」できます。」

- **URL**: https://www.fate-go.jp/manga_fgo/comic07.html
  - 取得日時: 2026-12-10T18:28:54+09:00 / HTTP 200 / 18,124 bytes
  - 保存: `raw/fill_fgo_ba/fgo_comic07.html`  SHA256: `aac6edcbaf10ad2fe0701eaa64d98b195550cb8261b5ae5dee70fa8959545c14`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `copies_for_max` = 5 ← 「宝具の強化には強化したい英霊と同じ英霊の霊基（カード）が必要よ。宝具は最大でレベル5まであげられるの。」

- **URL**: https://online.aniplex.co.jp/info/prepaidcards.html
  - 取得日時: 2026-12-10T18:28:55+09:00 / HTTP 200 / 545,925 bytes
  - 保存: `raw/fill_fgo_ba/fgo_prepaid.html`  SHA256: `2ed24ce434481c290da27e7b89d113fdd982154b18ed2e7b96e5e2dbc85cd439`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `pack_price_yen` = 10000 ← 「アプリ内で10,000円で販売されている聖晶石セット(合計168個)が9,700円とお得にご購入いただけます。」
    - `pack_currency_amount` = 168 ← 「アプリ内で10,000円で販売されている聖晶石セット(合計168個)が9,700円とお得にご購入いただけます。」
    - `pack_price_yen` = 10000 ← 「アプリ内で10,000円で販売されている聖晶石セット(合計168個)が9,700円とお得にご購入いただけます。」
    - `pack_currency_amount` = 168 ← 「アプリ内で10,000円で販売されている聖晶石セット(合計168個)が9,700円とお得にご購入いただけます。」

- **URL**: https://play.google.com/store/apps/details?id=com.aniplex.fategrandorder&hl=ja
  - 取得日時: 2026-12-10T18:29:02+09:00 / HTTP 200 / 1,297,924 bytes
  - 保存: `raw/fill_fgo_ba/fgo_gplay.html`  SHA256: `f8edbe328d16a5d5c44a29749c46726445b2eb45f5dfcb322e4d7be1a3675f38`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.fate-go.jp/trajectory/update
  - 取得日時: 2026-12-10T18:29:23+09:00 / HTTP 200 / 171,774 bytes
  - 保存: `raw/fill_fgo_ba/fgo_trajectory.html`  SHA256: `d3bc226fe9382bf74aa2fa4ef88b8c89ac523409c64686f53118bcb17cdd8d35`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 3 ← 「聖晶石召喚に必要な聖晶石の数について、1回召喚を「4個→3個」10回召喚を「40個→30個」に変更」

- **URL**: https://bluearchive.jp/news/newsJump/628
  - 取得日時: 2026-12-10T18:29:24+09:00 / HTTP 200 / 5,367 bytes
  - 保存: `raw/fill_fgo_ba/ba628.html`  SHA256: `9d00cf03a9f7b664092ccdb9f0509cbd3438f04c94b66d1cf9513452d12f4f9d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://bluearchive.jp/news/newsJump/228
  - 取得日時: 2026-12-10T18:29:25+09:00 / HTTP 200 / 5,367 bytes
  - 保存: `raw/fill_fgo_ba/ba228.html`  SHA256: `9d00cf03a9f7b664092ccdb9f0509cbd3438f04c94b66d1cf9513452d12f4f9d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://bluearchive.jp/news/newsJump/624
  - 取得日時: 2026-12-10T18:29:26+09:00 / HTTP 200 / 5,367 bytes
  - 保存: `raw/fill_fgo_ba/ba624.html`  SHA256: `9d00cf03a9f7b664092ccdb9f0509cbd3438f04c94b66d1cf9513452d12f4f9d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=628
  - 取得日時: 2026-12-10T18:29:31+09:00 / HTTP 200 / 11,811 bytes
  - 保存: `raw/fill_fgo_ba/ba628_api.json`  SHA256: `ec1590758dc1a4045a027edcf92ec187591fa056d305d6a276da6289802369a4`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `top_rarity_rate` = 0.03 ← 「・本募集期間中は、★3生徒さんの排出率が通常の3％から6％へと引き上げられます。」
    - `exchange_pulls` = 200 ← 「・生徒さん1名の「呼び出し」に必要な「呼び出しポイント」は「200」となっております。」

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=228
  - 取得日時: 2026-12-10T18:29:31+09:00 / HTTP 200 / 59,874 bytes
  - 保存: `raw/fill_fgo_ba/ba228_api.json`  SHA256: `e083c349028c01f290adecad8e3d0edb1aeda1e50ff399dda233473980dd20b8`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `top_rarity_rate` = 0.03 ← 「★3生徒の排出率が従来の2.5％から3％に引き上げます」

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=624
  - 取得日時: 2026-12-10T18:29:32+09:00 / HTTP 200 / 29,218 bytes
  - 保存: `raw/fill_fgo_ba/ba624_api.json`  SHA256: `2e7b386d440e1d457528a817c9ec96e417ffeb99fd58c88843fc1adbc35406ac`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=679
  - 取得日時: 2026-12-10T18:29:32+09:00 / HTTP 200 / 13,066 bytes
  - 保存: `raw/fill_fgo_ba/ba679_api.json`  SHA256: `ffcd4a64744c03f8509ecf21d9c4390404edffd685fa232a64fa70a46f6c4e14`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `hard_pity_pulls` = 200 ← 「「呼び出しチャージ」のカウント数が「200」に達する募集の際には、必ずピックアップ対象の生徒がお迎えできます。」
    - `guarantee_after_lost` = False ← 「「呼び出しチャージ」のカウント数が「100」に達する募集を行った際、必ず★3生徒が登場し、50%の確率でピックアップ生徒をお迎えできます。また、「呼び出しチャージ」のカウント数が「200」に達する募集の際には、必ずピックアップ対象の生徒がお迎えできます。」
    - `hard_pity_pulls` = 200 ← 「、50%の確率でピックアップ生徒をお迎えできます。また、「呼び出しチャージ」のカウント数が「200」に達する募集の際には、必ずピックアップ対象の生徒がお迎えできます。」
    - `guarantee_after_lost` = False ← 「えできるまで、募集を行う毎にカウントされます。「呼び出しチャージ」のカウント数が「100」に達する募集を行った際、必ず★3生徒が登場し、50%の確率でピックアップ生徒をお迎えできます。また、「呼び出しチャージ」のカウント数が「200」に達する募集の際には、必ずピックアップ対象の生徒がお迎えできます。」

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=117
  - 取得日時: 2026-12-10T18:29:46+09:00 / HTTP 200 / 33,801 bytes
  - 保存: `raw/fill_fgo_ba/ba117_api.json`  SHA256: `ba9ff3edbb39385f44f1ff59b359df0e7986696ac53a9148307c45b29b55231f`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 120 ← 「イベント期間中イベントアイテム「ゲーム雑誌」を集めることで、最大で「青輝石×1200(生徒募集10連分)」を獲得できる他、特別ミッションをクリアすることで、育成素材など様々な報酬を受け取ることができます。」

- **URL**: https://forum.nexon.com/bluearchive/board_view?board=4606&thread=2480089
  - 取得日時: 2026-12-10T18:30:01+09:00 / HTTP 200 / 9,891 bytes
  - 保存: `raw/fill_fgo_ba/ba_kr_rates.html`  SHA256: `fad82ed967d4af31a65c631f92a41fee0e9cd1419f27929a5a62756647cdd3c0`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://apps.apple.com/jp/app/id1515877221
  - 取得日時: 2026-12-10T18:30:06+09:00 / HTTP 200 / 729,050 bytes
  - 保存: `raw/fill_fgo_ba/ba_appstore.html`  SHA256: `e7645ea9937eece8f2c5ff8c21a94a4bc46a7bfb744fb7edf0e62186514bbbe3`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「青輝石Ⅶ（premium） ¥10,000」
    - `pack_price_yen` = 10000 ← 「青輝石Ⅶ（premium） ¥10,000」

- **URL**: https://payment.yostar.co.jp/product?id=cq3p6brhl8o5o06udbk0
  - 取得日時: 2026-12-10T18:30:07+09:00 / HTTP 200 / 880 bytes
  - 保存: `raw/fill_fgo_ba/ba_yostar_pay.html`  SHA256: `025ab24f53bc5c8a3dd3ff25ba0eaaed24b57664ed80d670e4549e760a0cc3ef`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E9%9D%92%E8%BC%9D%E7%9F%B3
  - 取得日時: 2026-12-10T18:30:26+09:00 / HTTP 200 / 13,672 bytes
  - 保存: `raw/fill_fgo_ba/ba_faq_seikishi.json`  SHA256: `bd6e686ea737445b62c400f4db04182d44e219c3552263aabde4209f0cd4bfc5`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E3%83%9E%E3%83%B3%E3%82%B9%E3%83%AA%E3%83%BC%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8
  - 取得日時: 2026-12-10T18:30:34+09:00 / HTTP 200 / 4,261 bytes
  - 保存: `raw/fill_fgo_ba/ba_faq_monthly.json`  SHA256: `f9beeb2ef2857fed9cb1f16b0a425855cc5ab1286f6450f97e0c056ab85e9103`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E6%9C%89%E5%84%9F%E9%9D%92%E8%BC%9D%E7%9F%B3
  - 取得日時: 2026-12-10T18:30:51+09:00 / HTTP 200 / 77 bytes
  - 保存: `raw/fill_fgo_ba/ba_faq_paid.json`  SHA256: `8d237f9b0696ec5405396dfd2235aeb199884a9462f869ea65380aa276956093`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/proj-large?type=1
  - 取得日時: 2026-12-10T18:30:55+09:00 / HTTP 200 / 1,536 bytes
  - 保存: `raw/fill_fgo_ba/ba_faq_large.json`  SHA256: `7a05533b984646b364d503e9437765ee0baed0dbe44c9a9ba6d25e58c9cdd4f7`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/proj-medium?projLargeId=bedEEbnL1
  - 取得日時: 2026-12-10T18:31:03+09:00 / HTTP 200 / 144 bytes
  - 保存: `raw/fill_fgo_ba/ba_faq_shop_medium.json`  SHA256: `cd6f379be739a9db8401cc7754b8bbc5dbd2832b0dd18a9ba376efa684be5302`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/proj-large?type=2
  - 取得日時: 2026-12-10T18:31:09+09:00 / HTTP 200 / 146 bytes
  - 保存: `raw/fill_fgo_ba/ba_faq_large2.json`  SHA256: `2acd9621aeaa99b0f38f2abfa298e9135778046cdb53cd81a6d32ebea9dd420d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/proj-medium?projLargeId=bvbv3QuCR
  - 取得日時: 2026-12-10T18:31:15+09:00 / HTTP 200 / 307 bytes
  - 保存: `raw/fill_fgo_ba/ba_faq_other_medium.json`  SHA256: `8f75ad50f9b3bf16efc3287663a85dbe0474d84d9ed22537edf1f39c8bcc759d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8
  - 取得日時: 2026-12-10T18:31:28+09:00 / HTTP 200 / 7,072 bytes
  - 保存: `raw/fill_fgo_ba/ba_faq_package.json`  SHA256: `10219e39ca9df177fb15697a41b38b1814ebeefa8c563eec4b5830fca9810cb6`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.fate-go.jp/1min_fgo/
  - 取得日時: 2026-12-10T18:32:07+09:00 / HTTP 200 / 57,897 bytes
  - 保存: `raw/fill_fgo_ba/fgo_1min.html`  SHA256: `2686f86e20324b0cf490274360458f8717f427fd1cbb5c0f42be63ccd061364f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.fate-go.jp/howto/pdf/playguide2018.pdf
  - 取得日時: 2026-12-10T18:32:09+09:00 / HTTP 200 / 21,595,190 bytes
  - 保存: `pdfs/fill_fgo_ba/playguide2018.pdf`  SHA256: `d8bcb50394faf1f2dc48ae3835c8153f36ccc036b76853c06949331de960c5e4`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://forum.nexon.com/community/web/resources/js/api.common.js
  - 取得日時: 2026-12-10T18:32:28+09:00 / HTTP 200 / 44,100 bytes
  - 保存: `raw/fill_fgo_ba/nexon_api_common.js`  SHA256: `fdd627c2f8df17368ece510313c1d8175999f47a0a0da1d7377c6c43f5f229e0`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://forum.nexon.com/community/web/resources/js/board_view.js?ver=1.33
  - 取得日時: 2026-12-10T18:32:47+09:00 / HTTP 200 / 97,837 bytes
  - 保存: `raw/fill_fgo_ba/nexon_board_view.js`  SHA256: `39d02a0206ba66646b4f6e3e8b659a7c9c0ef98edbb02c76b2d78cd6664ca4b4`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://forum.nexon.com/api/v1/thread/2480089?alias=bluearchive
  - 取得日時: 2026-12-10T18:32:56+09:00 / HTTP 200 / 62,731 bytes
  - 保存: `raw/fill_fgo_ba/ba_kr_rates_api.json`  SHA256: `9177b10c32352e4f8094dff090ee0f07663855a76774c577c1d037c42b61460b`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://m.nexon.com/probability/7987?client_id=MjcwOA&language=ko
  - 取得日時: 2026-12-10T18:33:11+09:00 / HTTP 200 / 1,113,243 bytes
  - 保存: `raw/fill_fgo_ba/ba_prob7987.html`  SHA256: `426b013bcce5def4d2ab855b395e60fb46be524cd846310f10d031661f8d5472`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `pickup_rate` = 0.007 ← 「코코로 | ★★★ | 0.700000%」

- **URL**: https://m.nexon.com/probability/7987?client_id=MjcwOA&language=ja
  - 取得日時: 2026-12-10T18:33:32+09:00 / HTTP 200 / 1,077,909 bytes
  - 保存: `raw/fill_fgo_ba/ba_prob7987_ja.html`  SHA256: `db010d487d5b3385c0ff0dc15e674f1ff0bee6198eb5e6f612d41dc716254b43`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.fate-go.jp/howto/system.html
  - 取得日時: 2026-12-10T18:33:56+09:00 / HTTP 200 / 21,560 bytes
  - 保存: `raw/fill_fgo_ba/fgo_howto_system.html`  SHA256: `18baa0108f0fc23ce0ca5a48de42e70a4fe2878bea6f68f8e858ccde73b94930`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.fate-go.jp/howto/servant.html
  - 取得日時: 2026-12-10T18:33:56+09:00 / HTTP 200 / 18,555 bytes
  - 保存: `raw/fill_fgo_ba/fgo_howto_servant.html`  SHA256: `89af8c1d6696c519f55dcdb7fd38d013a8ee0543330888aa3407a3196f5fa66b`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/payment/payment-console-h5/main/payment-console-h5/assets/index-Bbuf7Adw.js
  - 取得日時: 2026-12-10T18:34:06+09:00 / HTTP 200 / 2,349,166 bytes
  - 保存: `raw/fill_fgo_ba/yostar_pay_index.js`  SHA256: `b1d4e6dd25dc8a625682b6b68bf944a8b5aa7d52c8571a80025a324cb2a78f12`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://fate-go.us/howto/pdf/How_to_Play_Fate_Grand_Order_Official_USA_Website.pdf
  - 取得日時: 2026-12-10T18:34:33+09:00 / HTTP 200 / 16,506,424 bytes
  - 保存: `pdfs/fill_fgo_ba/fgo_us_howto.pdf`  SHA256: `181ef5dab7e75e695a60e3640de7a454381c34b65d806878904cdeed6c8cb221`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://news.fate-go.jp/info/servant_coin/
  - 取得日時: 2026-12-10T18:34:34+09:00 / HTTP 200 / 26,354 bytes
  - 保存: `raw/fill_fgo_ba/fgo_servant_coin.html`  SHA256: `2683c8108d7589987275f58806a27dc1d00bbdbbe1edfee5224334a840bcba74`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://play.google.com/store/apps/details?id=com.YostarJP.BlueArchive&hl=ja
  - 取得日時: 2026-12-10T18:34:49+09:00 / HTTP 200 / 1,243,553 bytes
  - 保存: `raw/fill_fgo_ba/ba_gplay.html`  SHA256: `eae4034933b724b5d1cd6126aa73b64314927a1260eec8c0d2a013dce179682d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## ガチャ補完: HoYoverse（worker: `fill_hoyo`）

- **URL**: https://genshin.hoyoverse.com/ja/news/detail/104538
  - 取得日時: 2026-12-10T18:28:38+09:00 / HTTP 200 / 11,355 bytes
  - 保存: `raw/fill_hoyo/genshin_news104538.html`  SHA256: `d928e9f141d12d5d48b258661bdeac9e90ec91bb5841f0a6b93baad3fb78fae3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000000071.000096124.html
  - 取得日時: 2026-12-10T18:28:46+09:00 / HTTP 200 / 260,538 bytes
  - 保存: `raw/fill_hoyo/starrail_prtimes071.html`  SHA256: `c73a88301a6a531aba79a4ab932de1ba8f68f92eb6b5d569694c603b4042f4bd`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 160 ← 「「星軌チケット」×40（ガチャ40回分）と星玉×1600（ガチャ10回分）を受け取ることができます。」

- **URL**: https://support.hoyoverse.com/hc/ja/articles/52089402385945
  - 取得日時: 2026-12-10T18:29:05+09:00 / HTTP 200 / 34,135 bytes
  - 保存: `raw/fill_hoyo/genshin_support_c6_ja.html`  SHA256: `78136c309dcaa26a00da28abc263bb2aa8ba92444916658cd2e796cbf5b5d707`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `copies_for_max` = 7 ← 「The 2nd – 7th time you obtain the character, it will be converted into that character's Stella Fortuna ×1」

- **URL**: https://zenless.hoyoverse.com/ja-jp/news/165249
  - 取得日時: 2026-12-10T18:29:06+09:00 / HTTP 200 / 8,184 bytes
  - 保存: `raw/fill_hoyo/zzz_news165249.html`  SHA256: `80b0c8f01ec9cedf868a585fe28fd435b075483fc6f338af4dd753a6210eba75`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000000424.000096124.html
  - 取得日時: 2026-12-10T18:29:06+09:00 / HTTP 200 / 287,514 bytes
  - 保存: `raw/fill_hoyo/zzz_prtimes424.html`  SHA256: `76494cef53c39cbe81fe25292bb84ac1a729102f12aec9edcb7ce00f85f7cea7`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 160 ← 「バージョンログイン報酬は合計ポリクローム1600枚、後半の「『ンナナ』がお届け！」ログインイベントでは暗号化マスターテープが追加で10枚配布され、合計でガチャ20回分となります。」

- **URL**: https://prtimes.jp/main/html/rd/p/000000352.000096124.html
  - 取得日時: 2026-12-10T18:29:20+09:00 / HTTP 200 / 327,013 bytes
  - 保存: `raw/fill_hoyo/genshin_prtimes352.html`  SHA256: `f4a0c4d8501a7398cbf33bf3480df7dee15f5bdf24a72bff53a55a76830591a1`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 160 ← 「イベント参加で原石×1,600、紡がれた運命×10、聖啓の塵、祈聖のエリクシル、記念便利アイテムなどを獲得できます。」

- **URL**: https://operation-webstatic.hoyoverse.com/gacha_info/hk4e/os_asia/63b9ded06306324b49d66968ca2f4b17d87f9b6a/ja-jp.json
  - 取得日時: 2026-12-10T18:29:21+09:00 / HTTP 200 / 19,038 bytes
  - 保存: `raw/fill_hoyo/genshin_char.json`  SHA256: `6103fe64737d48488ef9521f8cba78222898dcde3e7f51f04cc32113c3ca7148`（再計算: 一致）
  - 検証済み抜粋（7件）:
    - `pickup_share` = 0.55 ← 「「掴みし明光」が発動した場合を含め、★5キャラクターを獲得する際に、今期のピックアップ★5キャラクター「隙を過ぐ仙駒、幽隠の泉·兹白(岩)」が出現する総合確率は55.000%となります。」
    - `pickup_rate` = 0.5 ← 「祈願で★5キャラクターが出現した時、50.000%の基礎確率で（すなわち「掴みし明光」の発動を含まない場合）、今期のピックアップ★5キャラクター「隙を過ぐ仙駒、幽隠の泉·兹白(岩)」を獲得できます。」
    - `top_rarity_rate` = 0.006 ← 「今期のイベント祈願・「豊穣の要」において、★5キャラクターの基礎出現確率は0.600%です。総合出現確率（天井を含めて）は1.600%です。最大90連祈願で必ず★5キャラクターを獲得できます。」
    - `consolidated_top_rate` = 0.016 ← 「期のイベント祈願・「豊穣の要」において、★5キャラクターの基礎出現確率は0.600%です。総合出現確率（天井を含めて）は1.600%です。最大90連祈願で必ず★5キャラクターを獲得できます。」
    - `pickup_share` = 0.55 ← 「る際に、今期のピックアップ★5キャラクター「隙を過ぐ仙駒、幽隠の泉·兹白(岩)」が出現する総合確率は55.000%となります。\nまた、★5キャラクターを獲得した時に、ピックアップ★5キャラクターを獲得できず、次の規定回数内でピックアップ★5キャラクターを獲得するということ」
    - `hard_pity_pulls` = 90 ← 「ラクターの基礎出現確率は0.600%です。総合出現確率（天井を含めて）は1.600%です。最大90連祈願で必ず★5キャラクターを獲得できます。」
    - `guarantee_after_lost` = True ← 「今回の祈願で獲得した★5キャラクターが今期のピックアップキャラクターではなかった場合、次に当祈願で★5キャラクターを獲得した時に必ず今期のピックアップ★5キャラクターを獲得できます。」

- **URL**: https://operation-webstatic.hoyoverse.com/gacha_info/hkrpg/prod_official_asia/92d9ade0ec396252823b0ac911fd9e583ec162d0/ja-jp.json
  - 取得日時: 2026-12-10T18:29:21+09:00 / HTTP 200 / 20,784 bytes
  - 保存: `raw/fill_hoyo/starrail_char.json`  SHA256: `1d6d9454206306d6a26a0c3418c8fd3f4e61494fc123a39bec1b3a0ef421b82e`（再計算: 一致）
  - 検証済み抜粋（7件）:
    - `copies_for_max` = 7 ← 「開拓者様が★5キャラクターを2～7回重複して獲得した時、該当キャラクターの「星魂」×1と、「消えない星芒」×40に変換されます。」
    - `top_rarity_rate` = 0.006 ← 「●イベント期間中、★5キャラクターの基礎出現確率は0.600%、総合出現確率（獲得確定を含む）は1.600%、最大90回跳躍すると確定で★5キャラクターを獲得できます。」
    - `consolidated_top_rate` = 0.016 ← 「●イベント期間中、★5キャラクターの基礎出現確率は0.600%、総合出現確率（獲得確定を含む）は1.600%、最大90回跳躍すると確定で★5キャラクターを獲得できます。」
    - `pickup_share` = 0.5 ← 「●跳躍で★5キャラクターが出現した時、50%の確率で今期のピックアップ★5キャラクター「星神★アッハ（愉悦・量子）」を獲得できます。また、50%の確率で、今期の跳躍で獲得可能な★5キャラクターを獲得できます（獲得可能な★5キャラクターご」
    - `hard_pity_pulls` = 90 ← 「5キャラクターの基礎出現確率は0.600%、総合出現確率（獲得確定を含む）は1.600%、最大90回跳躍すると確定で★5キャラクターを獲得できます。」
    - `guarantee_after_lost` = True ← 「ターごとの出現確率は均等です）。獲得した★5キャラクターが今期のピックアップではない場合、次に★5キャラクターが出現する時には必ずピックアップを獲得できます。今期のピックアップ★5キャラクターの総合出現確率（獲得確定を含む）は1.113%です。」
    - `copies_for_max` = 7 ← 「●開拓者様が★5キャラクターを2～7回重複して獲得した時、該当キャラクターの「星魂」×1と、「消えない星芒」×40に変換されます。8回目以降の獲得では、「銀の伴星」×1および「消えない星芒」×100に変換さ」

- **URL**: https://operation-webstatic.mihoyo.com/gacha_info/nap/prod_gf_cn/658a4de1f8a8d6c8204c0989e107e621c1ac0b17/ja-jp.json
  - 取得日時: 2026-12-10T18:29:21+09:00 / HTTP 200 / 25,688 bytes
  - 保存: `raw/fill_hoyo/zzz_exclusive.json`  SHA256: `75e24c35358a53dcdf93c24d688ab749fb103d66d3f16117fcfd2ce752295723`（再計算: 一致）
  - 検証済み抜粋（7件）:
    - `copies_for_max` = 7 ← 「同じS級エージェントを2～7回重複して招集した時、該当エージェントの[クローズアップ]×1と[余波シグナル]×40に変換されます。」
    - `top_rarity_rate` = 0.006 ← 「今期の独占チャンネルにおいて、変調によるS級エージェントの基礎受信確率は0.600%、最大90回の変調で確定排出が発動し、必ずS級エージェントを招集できます。S級エージェントの総合受信確率（確定排出を含む）は1.600%です。今期の限」
    - `consolidated_top_rate` = 0.016 ← 「最大90回の変調で確定排出が発動し、必ずS級エージェントを招集できます。S級エージェントの総合受信確率（確定排出を含む）は1.600%です。今期の限定S級エージェントの総合受信確率（確定排出を含む）は1.067%です。」
    - `pickup_share` = 0.5 ← 「変調でS級エージェントを招集した場合、50.000%の確率で今期の期間限定S級エージェントを招集できます。変調で招集したS級エージェントが今期の期間限定S級エージェントではない場合、変調で次にS級エージェントを招集した時、必ず今期の期間限定S級エージェン」
    - `hard_pity_pulls` = 90 ← 「独占チャンネルにおいて、変調によるS級エージェントの基礎受信確率は0.600%、最大90回の変調で確定排出が発動し、必ずS級エージェントを招集できます。S級エージェントの総合受信確率（確定排出を含む）は1.600%です。今期の限定S級エージェントの総合受信確率（確定排出を含む）は1.067%です。」
    - `guarantee_after_lost` = True ← 「ントが今期の期間限定S級エージェントではない場合、変調で次にS級エージェントを招集した時、必ず今期の期間限定S級エージェント[サンブリンガー]を招集できます。」
    - `copies_for_max` = 7 ← 「• 同じS級エージェントを2～7回重複して招集した時、該当エージェントの[クローズアップ]×1と[余波シグナル]×40に変換されます。8回目以降の招集では、[特別招待状]×1と[余波シグナル]×100に」

- **URL**: https://ys.mihoyo.com/main/news/detail/104538
  - 取得日時: 2026-12-10T18:29:38+09:00 / HTTP 200 / 8,370 bytes
  - 保存: `raw/fill_hoyo/genshin_mihoyo104538.html`  SHA256: `aa34e9c04e7375d973f4ccb39cf23cc3ee169a498378dc7f342a1c368c628322`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## ガチャ補完: その他（worker: `fill_misc`）

- **URL**: https://nikke-jp.com/assets/detail-7cfab8d3.js
  - 取得日時: 2026-12-10T18:29:33+09:00 / HTTP 200 / 1,165 bytes
  - 保存: `raw/fill_misc/nikke_detail.js`  SHA256: `ce19859e1be9e216c99d0dcc93526e46e3a8cb4a7e829f8570e804be78c816b6`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://nikke-jp.com/assets/cms-e647af88.js
  - 取得日時: 2026-12-10T18:29:38+09:00 / HTTP 200 / 1,618 bytes
  - 保存: `raw/fill_misc/nikke_cms.js`  SHA256: `8d0342f2ae14e8d80dcff63119528f124f9da0180d79811fdcdf1847640c23b3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://sg-gpts.playerinfinite.com/comm/assets/lib/cmssdk.min.js
  - 取得日時: 2026-12-10T18:29:42+09:00 / HTTP 200 / 200,713 bytes
  - 保存: `raw/fill_misc/nikke_cmssdk.js`  SHA256: `901eb5c55a641de93b01f6e15bb80185eee0b1afaeffdfe1f9a8d072a9fa1d8e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://nikke-jp.com/assets/aix-05184733.js
  - 取得日時: 2026-12-10T18:29:50+09:00 / HTTP 200 / 10,833 bytes
  - 保存: `raw/fill_misc/nikke_aix.js`  SHA256: `746937c2d97464f6ed7d3878d2cd0432bade9044e3087608344382f1bb336b09`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://sg-gpts.playerinfinite.com/site_static/ssg_info/16.json
  - 取得日時: 2026-12-10T18:29:59+09:00 / HTTP 200 / 294 bytes
  - 保存: `raw/fill_misc/nikke_ssg16.json`  SHA256: `912608c8e43a0df898f66ad56b5af39cafd16f886de68948a5b64459f663035f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://na-community.playerinfinite.com/api/gpts.information_feeds_svr.InformationFeedsSvr/GetContentInfoById?content_id=3ef6b96ba70c5a495ea82f7a0f0384d07f7c
  - 取得日時: 2026-12-10T18:30:40+09:00 / HTTP 200 / 31,099 bytes
  - 保存: `raw/fill_misc/nikke_news_prika.json`  SHA256: `7dec2b0c2f4690b3792814def68ab37ee5a9ea3374a7249baf452173b19ca8ba`（再計算: 一致）
  - 検証済み抜粋（6件）:
    - `top_rarity_rate` = 0.04 ← 「特殊募集のSSRニケの排出率は4％であり、そのうちSSRニケ「プリカ」の排出率は2％です」
    - `pickup_rate` = 0.02 ← 「特殊募集のSSRニケの排出率は4％であり、そのうちSSRニケ「プリカ」の排出率は2％です」
    - `exchange_pulls` = 200 ← 「ゴールドマイレージチケットを200枚集めると、マイレージショップで「プリカ」と交換できます」
    - `top_rarity_rate` = 0.04 ← 「特殊募集のSSRニケの排出率は4％であり、そのうちSSRニケ「プリカ」の排出率は2％です」
    - `pickup_rate` = 0.02 ← 「特殊募集のSSRニケの排出率は4％であり、そのうちSSRニケ「プリカ」の排出率は2％です」
    - `exchange_pulls` = 200 ← 「ゴールドマイレージチケットを200枚集めると、マイレージショップで「プリカ」と交換できます」

- **URL**: https://www.midasbuy.com/midasbuy/jp/homepage/nikkegl
  - 取得日時: 2026-12-10T18:31:19+09:00 / HTTP 200 / 57,340 bytes
  - 保存: `raw/fill_misc/nikke_midasbuy.html`  SHA256: `bb95ae52702eef608b69f1ff50aa83650b145dbadc005454c72d12aab7b027bf`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.arknights.jp/contact-1-hint
  - 取得日時: 2026-12-10T18:32:00+09:00 / HTTP 200 / 3,544 bytes
  - 保存: `raw/fill_misc/arknights_contact.html`  SHA256: `baed935a89762b99831608cf76911e6ff2c2d07e16c603d8bc667335c7449ced`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.monster-strike.com/news/20261105_2.html
  - 取得日時: 2026-12-10T18:34:16+09:00 / HTTP 200 / 71,646 bytes
  - 保存: `raw/fill_misc/monster_orb5.html`  SHA256: `978b1dc1afea844ab4990a27869cd7d5ea13978f867c9b9a964827cd1023c4cb`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 5 ← 「開催期間中に「オーブ」5個を使用して、一度だけ「シングルガチャ」を引くことができる！」

- **URL**: https://pad.gungho.jp/member/raregacha/godfes/2505_2/
  - 取得日時: 2026-12-10T18:34:20+09:00 / HTTP 200 / 12,469 bytes
  - 保存: `raw/fill_misc/pad_godfes2505.html`  SHA256: `5a77e420580ab53e51c7403aaebd35811f6f76cda0f3a74982b7b52225876174`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pad.gungho.jp/member/raregacha/godfes/2511_2/
  - 取得日時: 2026-12-10T18:34:20+09:00 / HTTP 200 / 10,643 bytes
  - 保存: `raw/fill_misc/pad_sgodfes2511.html`  SHA256: `43a25963e917d044aa31f7ceefdd6ad730a24b1745b88c80d666a002c5cd4aa3`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pickup_rate` = 0.015 ← 「ピックアップモンスターは的中確率が1.5%になっているぞ！」
    - `currency_per_pull` = 10 ← 「魔法石10個で1回まわすことができる「スーパーゴッドフェス」が開催！」

- **URL**: https://www.arknights.jp/api/resource/news/detail?id=360
  - 取得日時: 2026-12-10T18:34:25+09:00 / HTTP 200 / 41,555 bytes
  - 保存: `raw/fill_misc/arknights_news360.json`  SHA256: `449a60c7221b084a81e2d2d996928d33fe2c61a66f984b83a7fdbea16773b74c`（再計算: 一致）
  - 検証済み抜粋（10件）:
    - `soft_pity_start` = 51 ← 「50回連続で「★6オペレーター」をスカウトできなかった場合、51回目の【中堅スカウト】では「★6オペレーター」の提供割合が2%から4%まで上昇します」
    - `soft_pity_step` = 0.02 ← 「52回目では提供割合が6%となり、以後「★6オペレーター」が提供されるまで1回毎に提供割合が2%ずつ上昇していき、99回目で100%となり」
    - `top_rarity_rate` = 0.02 ← 「【中堅スカウト】全体の提供割合はリセットされて2%に戻ります」
    - `hard_pity_pulls` = 99 ← 「99回目で100%となり「★6オペレーター」を確実にスカウトできます」
    - `currency_per_pull` = 600 ← 「合成玉 × 600、またはスカウト券 × 1、もしくは中堅スカウト券 × 1を消費して1回スカウトできます」
    - `guarantee_after_lost` = True ← 「連続で150回スカウトを行ってもピックアップ中の「★6オペレーター」をスカウトできなかった場合、次に「★6オペレーター」をスカウトした際は必ずピックアップ中の「★6オペレーター」になります」
    - `top_rarity_rate` = 0.02 ← 「「★6オペレーター」の提供割合が2%から4%まで上昇します」
    - `hard_pity_pulls` = 99 ← 「99回目で100%となり「★6オペレーター」を確実にスカウトできます」
    - `currency_per_pull` = 600 ← 「合成玉 × 600、またはスカウト券 × 1、もしくは中堅スカウト券 × 1を消費して1回スカウトできます」
    - `guarantee_after_lost` = True ← 「次に「★6オペレーター」をスカウトした際は必ずピックアップ中の「★6オペレーター」になります」

- **URL**: https://www.arknights.jp/api/resource/news/detail?id=274
  - 取得日時: 2026-12-10T18:34:26+09:00 / HTTP 200 / 11,607 bytes
  - 保存: `raw/fill_misc/arknights_news274.json`  SHA256: `9e4f0dd7b9e9f0e12247bb746da5ec4015f791dc7c9f4e24d8d4101129ad4000`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_currency_amount` = 84 ← 「純正源石採掘プランⅥ：純正源石250個（有償分84個＋無償分166個）」
    - `pack_currency_amount` = 84 ← 「純正源石採掘プランⅥ：純正源石250個（有償分84個＋無償分166個）」

- **URL**: https://apps.apple.com/jp/app/%E3%82%A2%E3%83%BC%E3%82%AF%E3%83%8A%E3%82%A4%E3%83%84/id1478990007
  - 取得日時: 2026-12-10T18:34:35+09:00 / HTTP 200 / 804,489 bytes
  - 保存: `raw/fill_misc/arknights_appstore.html`  SHA256: `7f2ea94f14b9716193b805e3e040e8e1c6f5a1b158af5e1620fb9b9a9d1152d2`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「純正源石採掘プランⅥ ¥10,000」
    - `pack_price_yen` = 10000 ← 「純正源石採掘プランⅥ ¥10,000」

- **URL**: https://apps.apple.com/jp/app/id1585915174?mt=8
  - 取得日時: 2026-12-10T18:38:15+09:00 / HTTP 200 / 997,603 bytes
  - 保存: `raw/fill_misc/nikke_appstore.html`  SHA256: `7e7f414991472f4659eeeefd7a740fe1f3669e16a60aab879b0fc966e552d23c`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.midasbuy.com/midasbuy/jp/buy/nikkegl?lang=ja
  - 取得日時: 2026-12-10T18:38:30+09:00 / HTTP 200 / 58,524 bytes
  - 保存: `raw/fill_misc/nikke_midasbuy_buy.html`  SHA256: `2f5e389be167781eef83ca185bfcb2b749f62dbc3f5035cbcf8971d0a1f3ad5f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://nikke-jp.com/news.html
  - 取得日時: 2026-12-10T18:39:18+09:00 / HTTP 200 / 32,987 bytes
  - 保存: `raw/fill_misc/nikke_news.html`  SHA256: `f23c6ad4358b5abff631b4cc23f6ec985c7eada337b9fe5513a9e65f44e433bd`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://aihelp.net/FAQ/
  - 取得日時: 2026-12-10T18:44:26+09:00 / HTTP 200 / 3,161 bytes
  - 保存: `raw/fill_misc/nikke_aihelp.html`  SHA256: `98dc9083d4bf813a7301cceb320b8cedfc5c819792d4a5737184c65294b43973`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://play.google.com/store/apps/details?id=com.proximabeta.nikke&hl=ja&gl=jp
  - 取得日時: 2026-12-10T18:44:26+09:00 / HTTP 200 / 1,297,459 bytes
  - 保存: `raw/fill_misc/nikke_gplay.html`  SHA256: `27d979c0f0beaa73b6ea1b9bfc9b7d922ff6263cce5e1b6133026f64a770cbf7`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pagedoo.midasbuy.com/cdn/materials/dist/gems-materials-midasbuy_saas_materials@1796612702/main.26f543ddcbf97d86.js
  - 取得日時: 2026-12-10T18:44:38+09:00 / HTTP 200 / 85,080 bytes
  - 保存: `raw/fill_misc/nikke_midas_main.js`  SHA256: `4aaab8a749eedf48bac8b2cbc11fa1000211162bc4488db7dfa1425292283c1f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pad.gungho.jp/member/common/gacha/
  - 取得日時: 2026-12-10T18:45:25+09:00 / HTTP 200 / 4,106 bytes
  - 保存: `raw/fill_misc/pad_gacha_common.html`  SHA256: `ed107284a9836eb24fedfa1781b2234248df709c23e69eb2785bfcdf6f84cfc4`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.arknights.jp/
  - 取得日時: 2026-12-10T18:45:29+09:00 / HTTP 200 / 3,544 bytes
  - 保存: `raw/fill_misc/arknights_top.html`  SHA256: `baed935a89762b99831608cf76911e6ff2c2d07e16c603d8bc667335c7449ced`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/arknights-jp/arknights-jp-website/main/arknights-jp-website/assets/index-a17d0896.js
  - 取得日時: 2026-12-10T18:45:36+09:00 / HTTP 200 / 194,766 bytes
  - 保存: `raw/fill_misc/arknights_index.js`  SHA256: `c71f46374d65b80eeaf5d8f8ebb1255f6bad55086daea61800d5147c9fda5fc7`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://arknights.jp/news/5221
  - 取得日時: 2026-12-10T18:45:49+09:00 / HTTP 200 / 3,544 bytes
  - 保存: `raw/fill_misc/arknights_news5221.html`  SHA256: `baed935a89762b99831608cf76911e6ff2c2d07e16c603d8bc667335c7449ced`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/arknights-jp/arknights-jp-website/main/arknights-jp-website/assets/Detail-11c14f98.js
  - 取得日時: 2026-12-10T18:45:57+09:00 / HTTP 200 / 2,490 bytes
  - 保存: `raw/fill_misc/arknights_detailchunk.js`  SHA256: `a3bb6b9391f4975b729a02e1af0fd10c40f62165879f585675ca18c52e9252e8`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/arknights-jp/arknights-jp-website/main/arknights-jp-website/assets/Faq-60e69d62.js
  - 取得日時: 2026-12-10T18:46:03+09:00 / HTTP 200 / 33,161 bytes
  - 保存: `raw/fill_misc/arknights_faqchunk.js`  SHA256: `b8eb3afa4dfac57c1ec294421f375ac0c5f747ebb49efa36acff915582f483ab`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/arknights-jp/arknights-jp-website/main/arknights-jp-website/assets/News-d3ecf30d.js
  - 取得日時: 2026-12-10T18:46:03+09:00 / HTTP 200 / 4,213 bytes
  - 保存: `raw/fill_misc/arknights_newschunk.js`  SHA256: `74c3d247d1ae01ddc90898b70a0e8295636dc2793473e783e644a48f8ccf9be3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/arknights-jp/arknights-jp-website/main/arknights-jp-website/assets/BookInner-29965c81.js
  - 取得日時: 2026-12-10T18:46:15+09:00 / HTTP 200 / 4,368 bytes
  - 保存: `raw/fill_misc/arknights_bookchunk.js`  SHA256: `09ae1d63e84b4ab77cc60cd8bf1b625cd1325078c6e83996e4e3b86f76da3aa9`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/arknights-jp/arknights-jp-website/main/arknights-jp-website/assets/monitor-955fe3f3.js
  - 取得日時: 2026-12-10T18:46:21+09:00 / HTTP 200 / 717 bytes
  - 保存: `raw/fill_misc/arknights_monitor.js`  SHA256: `6cec83cb85b0948de127c5b05449129af0a5079d7800d358336a1abc6c2c0c30`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.arknights.jp/api/resource/news/type
  - 取得日時: 2026-12-10T18:46:25+09:00 / HTTP 200 / 312 bytes
  - 保存: `raw/fill_misc/arknights_newstype.json`  SHA256: `419bb7ce12f086cbd5f616ed7e51602c1b1e962f72cf84104c129be4ec68a9c9`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pagedoo.midasbuy.com/cdn/pagedoo/index-DyHvhpKS.js
  - 取得日時: 2026-12-10T18:49:25+09:00 / HTTP 200 / 13,304 bytes
  - 保存: `raw/fill_misc/nikke_midas_index.js`  SHA256: `03f3b0e5d1d21f080e8f7a539037c7bb721f90ab8cc3461417dfeba0a1d7d121`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pagedoo.midasbuy.com/i18n/project-export/release/238/all.js?t=1796613992577
  - 取得日時: 2026-12-10T18:49:31+09:00 / HTTP 200 / 77,300 bytes
  - 保存: `raw/fill_misc/nikke_midas_all.js`  SHA256: `2ec61bb74bc1deb8a6a50200d9dab088bc867528dc35548ed766559ed1b681e8`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://store.playstation.com/ja-jp/search/NIKKE
  - 取得日時: 2026-12-10T18:49:49+09:00 / HTTP 200 / 81,412 bytes
  - 保存: `raw/fill_misc/nikke_pssearch.html`  SHA256: `a9fb8954da922fa2c22c426b7b2a88719e05db6181dd2cdc313f5a4f9ae42b1d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://aihelp.net/faq/static/js/app.467e01c4.js
  - 取得日時: 2026-12-10T18:51:03+09:00 / HTTP 200 / 51,804 bytes
  - 保存: `raw/fill_misc/nikke_aihelp_app.js`  SHA256: `c86f6f6c6323e4f98418fa6131eafa50d44288b3d49eb1c64941ff2cc7172de2`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://aihelp.net/faq/static/js/chunk-vendors.d2df3359.js
  - 取得日時: 2026-12-10T18:53:01+09:00 / HTTP 200 / 1,017,273 bytes
  - 保存: `raw/fill_misc/nikke_aihelp_vendors.js`  SHA256: `1b902ff41be0376a0b1647d63d282efd898000b3ebdb137dbc1a76d1b768b2df`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://apps.apple.com/jp/app/%E3%83%91%E3%82%BA%E3%83%AB-%E3%83%89%E3%83%A9%E3%82%B4%E3%83%B3%E3%82%BA/id493470467
  - 取得日時: 2026-12-10T18:53:14+09:00 / HTTP 200 / 910,843 bytes
  - 保存: `raw/fill_misc/pad_appstore.html`  SHA256: `79fb13f6291a6b967d34b609cf1ff3e7b845c434eb3ee9461f0158238de1a7ea`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 5000 ← 「魔法石 85個 ¥5,000」
    - `pack_currency_amount` = 85 ← 「魔法石 85個 ¥5,000」

- **URL**: https://support.monster-strike.com/hc/ja/articles/38309292618649--%E6%9C%88%E3%82%A4%E3%83%81%E3%81%8A%E5%BE%97%E3%82%AA%E3%83%BC%E3%83%96-%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6
  - 取得日時: 2026-12-10T18:53:15+09:00 / HTTP 200 / 11,248 bytes
  - 保存: `raw/fill_misc/monster_monthly.html`  SHA256: `65e75052e02aa62c0586d109fced49091e50d1ef439e37bf2bfe037a0d1f6a64`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「アプリ内（10,000円で180個）」
    - `pack_currency_amount` = 180 ← 「アプリ内（10,000円で180個）」

## ガチャ補完: プロセカ/学マス（worker: `fill_sekai_gm`）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/c00ed5749eb00c75cbfc704d915a4cba96528204.json
  - 取得日時: 2026-12-10T18:29:02+09:00 / HTTP 200 / 3,289 bytes
  - 保存: `raw/fill_sekai_gm/sekai_news44.json`  SHA256: `d71c3d774cfd7d16ef7ab735a95f23978be79edc3fffe80c4452aa1463f6507f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/a267bfb13e529988e7027285e25b37f52648e0a4.json
  - 取得日時: 2026-12-10T18:29:03+09:00 / HTTP 200 / 4,503 bytes
  - 保存: `raw/fill_sekai_gm/sekai_news63.json`  SHA256: `3bcb37c899eda673597deb2dfc8447425eb6b67c2bc64399ed145db810e2a1d4`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000006832.000005397.html
  - 取得日時: 2026-12-10T18:29:03+09:00 / HTTP 200 / 287,711 bytes
  - 保存: `raw/fill_sekai_gm/sekai_prtimes6832.html`  SHA256: `55b78f3976186cfc18bc3ddeda3599f0aca96a4bb85f5ff951a3e199457f5510`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `top_rarity_rate` = 0.03 ← 「本ガチャでは、★4メンバーのレアリティ別の提供割合が通常3%の2倍の6%となります。」
    - `top_rarity_rate` = 0.06 ← 「★4メンバーのレアリティ別の提供割合が通常3%の2倍の6%となります」

- **URL**: https://pjsekai.sega.jp/master-data/json/news/8d99898dc6bf6baf636b0d91069083c771090aad.json
  - 取得日時: 2026-12-10T18:29:09+09:00 / HTTP 200 / 8,335 bytes
  - 保存: `raw/fill_sekai_gm/sekai_news150.json`  SHA256: `83a0fe23299de938f54fd3f125aecbe7bab7802c5d11144a739e7b78a9f2eb29`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `exchange_pulls` = 300 ← 「ガチャシール交換所」で特定のメンバーと交換できるラインをガチャ300回からガチャ200回＋ガチャシール券10枚でも交換可能になるよう緩和し」

- **URL**: https://pjsekai.sega.jp/webstore
  - 取得日時: 2026-12-10T18:29:09+09:00 / HTTP 200 / 70,309 bytes
  - 保存: `raw/fill_sekai_gm/sekai_webstore.html`  SHA256: `df92fd04f8a96999e2dd7690fc5438bc127fbb4e7eb03a0728d5e75ba25068b2`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「￥10,000」
    - `pack_price_yen` = 10000 ← 「￥10,000」

- **URL**: https://apps.apple.com/jp/app/id1489932710
  - 取得日時: 2026-12-10T18:29:21+09:00 / HTTP 200 / 961,910 bytes
  - 保存: `raw/fill_sekai_gm/sekai_appstore.html`  SHA256: `2882b0ec5e268add2181414f466451ef0cdc47910def65cf321487cbafe334ed`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/7c1c3ad11e560b7b2d9fdc2d9e63d7a436b7e4dd.json
  - 取得日時: 2026-12-10T18:29:44+09:00 / HTTP 200 / 5,278 bytes
  - 保存: `raw/fill_sekai_gm/sekai_news76.json`  SHA256: `528a0a44d7059769a3b71e44fe1e777f22bbed90f9b00db392cbffa0949381e9`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/7c8d9cf899d633270d7d9968e562071812719440.json
  - 取得日時: 2026-12-10T18:29:45+09:00 / HTTP 200 / 9,098 bytes
  - 保存: `raw/fill_sekai_gm/sekai_news84.json`  SHA256: `55ae75d68838a1858607e38ffcc614eaf3dd91aa9b73dcf83ad0ff170ddf221e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://x.com/gkmas_official/status/2095391339735106043
  - 取得日時: 2026-12-10T18:32:08+09:00 / HTTP 200 / 151,332 bytes
  - 保存: `raw/fill_sekai_gm/gakumas_x_hyogasha.html`  SHA256: `f99ef09126871b4ae2e987a78dd01b0163877b67207c40deab8130a65c6d3304`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/f3a8e810351efd5e024bf20e1d9e8b70d08d6e6d.json
  - 取得日時: 2026-12-10T18:33:33+09:00 / HTTP 200 / 1,355 bytes
  - 保存: `raw/fill_sekai_gm/sekai_news23.json`  SHA256: `c5392644905e441b920713ae71d08329d27440bb731fbad2d36f64a5151b3378`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/c93f3fd7afd75ac91d28da938af5f5b409512df3.json
  - 取得日時: 2026-12-10T18:33:44+09:00 / HTTP 200 / 1,060 bytes
  - 保存: `raw/fill_sekai_gm/sekai_news22.json`  SHA256: `e54eda3160851a99524ebd7e78adf2580a8ea48fd085ef1068b4ba43fa86f233`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/4th/game/index.html
  - 取得日時: 2026-12-10T18:34:05+09:00 / HTTP 200 / 35,248 bytes
  - 保存: `raw/fill_sekai_gm/sekai_4thgame.html`  SHA256: `03c4b7cbdbf1bd7822f133693457f838ec873258feedfc0ea982e35dc28e0fd6`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000006013.000005397.html
  - 取得日時: 2026-12-10T18:34:15+09:00 / HTTP 200 / 315,079 bytes
  - 保存: `raw/fill_sekai_gm/sekai_prtimes6013.html`  SHA256: `ed573a0048182d5d078f7a140660deadf4d71b16dd297fa4a7d441acfb1f3ac8`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://idolmaster-official.jp/news/01_11529.html
  - 取得日時: 2026-12-10T18:34:45+09:00 / HTTP 200 / 76,176 bytes
  - 保存: `raw/fill_sekai_gm/gakumas_portal11529.html`  SHA256: `e1867ee1c4debcf017a0e735d2eadc20322363a227a3c1182d2320aaa85dceca`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 250 ← 「10連分のガシャが回せるジュエル・2500個をプレゼント！」

- **URL**: https://idolmaster-official.jp/news/01_20075
  - 取得日時: 2026-12-10T18:34:46+09:00 / HTTP 200 / 151,955 bytes
  - 保存: `raw/fill_sekai_gm/gakumas_portal20075.html`  SHA256: `1b7c439dd41f40699093d8ac1e21dd86b584ca9b74c42579943e08e565a5f537`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `pack_price_yen` = 9800 ← 「ジュエル 12,300個 を9,800円で販売！（1人1回まで）」
    - `pack_currency_amount` = 12300 ← 「ジュエル 12,300個 を9,800円で販売！（1人1回まで）」
    - `pack_price_yen` = 9800 ← 「ジュエル 12,300個 を9,800円で販売！（1人1回まで）」
    - `pack_currency_amount` = 12300 ← 「ジュエル 12,300個 を9,800円で販売！（1人1回まで）」

- **URL**: https://idolmaster-official.jp/news/01_18708
  - 取得日時: 2026-12-10T18:34:47+09:00 / HTTP 200 / 201,776 bytes
  - 保存: `raw/fill_sekai_gm/gakumas_portal18708.html`  SHA256: `ab270d9e59529b36f9d6e993b3ed193f7b4d26a790d3f216f3905e56288bbb64`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `exchange_pulls` = 200 ← 「SSR1.5倍！200連限定サポートカードセレクトピックアップガシャ」

- **URL**: https://prtimes.jp/main/html/rd/p/000001561.000051316.html
  - 取得日時: 2026-12-10T18:34:47+09:00 / HTTP 200 / 253,136 bytes
  - 保存: `raw/fill_sekai_gm/gakumas_prtimes1561.html`  SHA256: `1e4df3b937e47960b15ba80bb2665b6014b61200b7096cede637b7d2c778925c`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## ガチャ補完: ウマ娘/グラブル（worker: `fill_uma_gbf`）

- **URL**: https://apps.apple.com/jp/app/%E3%82%A6%E3%83%9E%E5%A8%98-%E3%83%97%E3%83%AA%E3%83%86%E3%82%A3%E3%83%BC%E3%83%80%E3%83%BC%E3%83%93%E3%83%BC/id1325457827
  - 取得日時: 2026-12-10T18:29:23+09:00 / HTTP 200 / 884,363 bytes
  - 保存: `raw/fill_uma_gbf/uma_appstore.html`  SHA256: `ea69a1dde39d016975055d5cec594e729854aea83a6e694726f2b044dca4c632`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `pack_price_yen` = 10000 ← 「ジュエル 5000個 ¥10,000」
    - `pack_currency_amount` = 5000 ← 「ジュエル 5000個 ¥10,000」
    - `pack_price_yen` = 10000 ← 「ジュエル 5000個 ¥10,000」
    - `pack_currency_amount` = 5000 ← 「ジュエル 5000個 ¥10,000」

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3300
  - 取得日時: 2026-12-10T18:29:48+09:00 / HTTP 200 / 249 bytes
  - 保存: `raw/fill_uma_gbf/uma3300_api.json`  SHA256: `8a5c5cf4b3cb3b2736ea28b5df80b3d1a1fa49e7b4ba550e480a426428c3d244`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3567
  - 取得日時: 2026-12-10T18:29:52+09:00 / HTTP 200 / 9,769 bytes
  - 保存: `raw/fill_uma_gbf/uma3567_api.json`  SHA256: `6fcf5d90eded2ff4d3c224c2b4551b88128f78dffc6d8ea634a2416a8413ff88`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `exchange_pulls` = 200 ← 「3\u4e2d\u306b\u4f7f\u7528\u3057\u306a\u304b\u3063\u305f200Pt\u672a\u6e80\u306e\u300c\u80b2\u6210\u30a6\u30de\u5a18\u4ea4\u63dbPt\u」
    - `exchange_pulls` = 200 ← 「06b\u4f7f\u7528\u3057\u306a\u304b\u3063\u305f200Pt\u672a\u6e80\u306e\u300c\u80b2\u6210\u30a6\u30de\u5a18\u4ea4\u63dbPt\u300d\」

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3568
  - 取得日時: 2026-12-10T18:30:01+09:00 / HTTP 200 / 5,874 bytes
  - 保存: `raw/fill_uma_gbf/uma3568_api.json`  SHA256: `52066a1182318214c6c29e1e9a27ad6d09a0acb20619b9f7f93673fd55ac758c`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3569
  - 取得日時: 2026-12-10T18:30:01+09:00 / HTTP 200 / 8,284 bytes
  - 保存: `raw/fill_uma_gbf/uma3569_api.json`  SHA256: `6b2ca9809d805c32b71590e4be99c4cbfc315fb7d1ff600f5f2dbe4aee457dc4`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3561
  - 取得日時: 2026-12-10T18:30:02+09:00 / HTTP 200 / 9,618 bytes
  - 保存: `raw/fill_uma_gbf/uma3561_api.json`  SHA256: `443b4f19d80e1c6d6ff82007783be55b089fc6e0634808aa41e7ebbcf5a23e81`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://dmg.umamusume.jp/news/detail?id=3066
  - 取得日時: 2026-12-10T18:30:13+09:00 / HTTP 200 / 20,960 bytes
  - 保存: `raw/fill_uma_gbf/uma_dmg3066.html`  SHA256: `0f3fcc84899dc355d6bd2c34f3a2fef3b7ee956981077fcf482a1544a8e497dc`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3528
  - 取得日時: 2026-12-10T18:30:27+09:00 / HTTP 200 / 92,478 bytes
  - 保存: `raw/fill_uma_gbf/uma3528_api.json`  SHA256: `0e06f2d67c0fe3f68cb514dd3e157e8bb94e64530d5e4aea9f76add50a0490de`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=2741
  - 取得日時: 2026-12-10T18:30:27+09:00 / HTTP 200 / 249 bytes
  - 保存: `raw/fill_uma_gbf/uma2741_api.json`  SHA256: `8a5c5cf4b3cb3b2736ea28b5df80b3d1a1fa49e7b4ba550e480a426428c3d244`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3066
  - 取得日時: 2026-12-10T18:30:28+09:00 / HTTP 200 / 16,399 bytes
  - 保存: `raw/fill_uma_gbf/uma3066_api.json`  SHA256: `13d7c9ba8992d309d811f3a831d6202dfd3245afd7ad7574f2f9fec9d4d84b83`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 150 ← 「\u306f\u7121\u511f\u30b8\u30e5\u30a8\u30eb150\u500b\u307e\u305f\u306f\u30b5\u30dd\u30fc\u30c8\u30ab\u30fc\u30c9\u30ac\u30c1\u30e3\u30c1\u30b1\u30c3\u3」

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3536
  - 取得日時: 2026-12-10T18:31:09+09:00 / HTTP 200 / 12,214 bytes
  - 保存: `raw/fill_uma_gbf/uma3536_api.json`  SHA256: `f047d138d0b37889a2010473443474c5b23f0ddeafec3ab7b90526dc34776e92`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/ja/news/9796
  - 取得日時: 2026-12-10T18:31:20+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/fill_uma_gbf/gbf9796.html`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000000188.000005593.html
  - 取得日時: 2026-12-10T18:31:20+09:00 / HTTP 200 / 250,891 bytes
  - 保存: `raw/fill_uma_gbf/gbf_pr188.html`  SHA256: `b87536cb4c238e2c53c5c48701b6fe7e1293332172da597d2dea1f31caef4e0e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/rcms-api/1/news?cnt=1&_lang=ja&topics_id=9796
  - 取得日時: 2026-12-10T18:32:27+09:00 / HTTP 200 / 28,479 bytes
  - 保存: `raw/fill_uma_gbf/gbf9796_api.json`  SHA256: `e017f7e505f373b252f8c85693ad3975f5011dd54f1e6bd143cecc8692343e64`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/rcms-api/1/news?cnt=1&_lang=ja&topics_id=6690
  - 取得日時: 2026-12-10T18:32:27+09:00 / HTTP 200 / 237 bytes
  - 保存: `raw/fill_uma_gbf/gbf6690_api.json`  SHA256: `5e8376f8637ab407af29c6f28f382d1d50375af6e846884b9e58f7cad210e8f6`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/rcms-api/1/wp_news/details/p6690?_lang=ja
  - 取得日時: 2026-12-10T18:33:39+09:00 / HTTP 200 / 15,038 bytes
  - 保存: `raw/fill_uma_gbf/gbf_p6690.json`  SHA256: `bd34cc2c6287dda500b98efdec93c635d859478131a76828f0611b5ae1420c48`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `exchange_pulls` = 300 ← 「ご利用回数が300回に到達した際、提供期間中に運営が定める対象装備品の中から好きな装備品を1つ獲得できるようになります」

- **URL**: https://granbluefantasy.com/rcms-api/1/news/details/9796?_lang=ja
  - 取得日時: 2026-12-10T18:33:40+09:00 / HTTP 200 / 28,310 bytes
  - 保存: `raw/fill_uma_gbf/gbf9796_details.json`  SHA256: `121cbacc2f23d26b59417f0740ae17efb067a1648a218b4d690dbadd0da70681`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `top_rarity_rate` = 0.03 ← 「レジェンドガチャでSSレア装備の出現する確率が、通常3%のところ6%にアップします！」

- **URL**: https://apps.apple.com/jp/app/id852882903
  - 取得日時: 2026-12-10T18:33:54+09:00 / HTTP 200 / 841,330 bytes
  - 保存: `raw/fill_uma_gbf/gbf_appstore.html`  SHA256: `681458a844f073ebdd2e28e14a1b9ba3668267dd3d8c578d150067c616a43bc8`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `pack_price_yen` = 15800 ← 「グラブルコイン ¥15,800」

- **URL**: https://sp.mbga.jp/_game_intro?game_id=12016007
  - 取得日時: 2026-12-10T18:34:48+09:00 / HTTP 200 / 84,291 bytes
  - 保存: `raw/fill_uma_gbf/gbf_mobage_intro.html`  SHA256: `b6e9b6e986070e04d518e8a49a2c2bea43d663307ca62ab2b708e7893f48223d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=2806
  - 取得日時: 2026-12-10T18:36:12+09:00 / HTTP 200 / 106,930 bytes
  - 保存: `raw/fill_uma_gbf/uma2806_api.json`  SHA256: `61fdb7d1f4bd2e437840294f7f61da68cc7d87f465a4aeca2f1cc1da1c24d81f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://support.umamusume.com/
  - 取得日時: 2026-12-10T18:36:20+09:00 / HTTP 200 / 10,798 bytes
  - 保存: `raw/fill_uma_gbf/uma_en_support.html`  SHA256: `9d684835f2a9fa5d08c9a1621bca89dec7fa12b0fdefa15264ce5c0c7a194a01`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://support.umamusume.jp/faq/
  - 取得日時: 2026-12-10T18:36:28+09:00 / HTTP 200 / 419,129 bytes
  - 保存: `raw/fill_uma_gbf/uma_faq_jp.html`  SHA256: `751f5200bf5ed44ba1875b662c5dc8fdb181eeae52265b8dd334c8fa62a81d72`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `guarantee_after_lost` = False ← 「ガチャを特定回数引くことで必ずご希望の育成ウマ娘やサポートカードがガチャから出現する仕組みではございません」

- **URL**: https://game.umamusume.jp/
  - 取得日時: 2026-12-10T18:37:45+09:00 / HTTP 200 / 771,402 bytes
  - 保存: `raw/fill_uma_gbf/uma_game_top.html`  SHA256: `8371c20198b7933a80f3769f13335a670d4691a69caba77be0f48a856d8ab50a`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/rcms-api/1/news/details/9778?_lang=ja
  - 取得日時: 2026-12-10T18:38:30+09:00 / HTTP 200 / 6,058 bytes
  - 保存: `raw/fill_uma_gbf/gbf9778_details.json`  SHA256: `fda64fb8d2e98bca5f5f0982be431a1eaf3f9bd801ed21224db1b058dd65f280`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 300 ← 「「レジェンド10連ガチャチケット」1枚と「スペシャル交換チケット」1枚のセットを、3,000モバコイン、3,000グラブルコイン、」

- **URL**: https://play.google.com/store/apps/details?id=jp.mbga.a12016007.lite&hl=ja
  - 取得日時: 2026-12-10T18:38:31+09:00 / HTTP 200 / 1,231,335 bytes
  - 保存: `raw/fill_uma_gbf/gbf_googleplay.html`  SHA256: `b568b17f874668cee5ac3ea6237e6196e84db4dc8d54e433a3ded882eb37f2e0`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## ソシャゲ ガチャ（前半）（worker: `gacha_a`）

- **URL**: https://gs.hoyoverse.com/genshin/event/official-gacha-probability/index.html?lang=ja-jp
  - 取得日時: 2026-12-10T18:12:54+09:00 / HTTP 200 / 1,733 bytes
  - 保存: `raw/gacha_a/genshin_prob.html`  SHA256: `ab11ed9ec57a6040b6285ada679ad9c5a1adbcc90a76df18c961b06942e4b61d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://gs.hoyoverse.com/static/rpg-official-gacha-probability/index.html?lang=ja-jp
  - 取得日時: 2026-12-10T18:12:55+09:00 / HTTP 200 / 1,735 bytes
  - 保存: `raw/gacha_a/starrail_prob.html`  SHA256: `56032b50fe5a5e743ed525734ea93503689901b4803e63cdc10ec5fb11ccff04`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://genshin.hoyoverse.com/ja/news/detail/5551
  - 取得日時: 2026-12-10T18:12:55+09:00 / HTTP 200 / 11,355 bytes
  - 保存: `raw/gacha_a/genshin_faq.html`  SHA256: `d928e9f141d12d5d48b258661bdeac9e90ec91bb5841f0a6b93baad3fb78fae3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://genshin.hoyoverse.com/m/ja/news/detail/5551
  - 取得日時: 2026-12-10T18:13:06+09:00 / HTTP 200 / 11,355 bytes
  - 保存: `raw/gacha_a/genshin_faq_m.html`  SHA256: `d928e9f141d12d5d48b258661bdeac9e90ec91bb5841f0a6b93baad3fb78fae3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://bluearchive.jp/news/newsJump/679
  - 取得日時: 2026-12-10T18:13:07+09:00 / HTTP 200 / 5,367 bytes
  - 保存: `raw/gacha_a/blue_renewal.html`  SHA256: `9d00cf03a9f7b664092ccdb9f0509cbd3438f04c94b66d1cf9513452d12f4f9d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://zenless.hoyoverse.com/m/en-us/news/167269
  - 取得日時: 2026-12-10T18:13:14+09:00 / HTTP 200 / 8,184 bytes
  - 保存: `raw/gacha_a/zzz_banner.html`  SHA256: `80b0c8f01ec9cedf868a585fe28fd435b075483fc6f338af4dd753a6210eba75`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/news/detail?id=3567
  - 取得日時: 2026-12-10T18:13:16+09:00 / HTTP 200 / 713,184 bytes
  - 保存: `raw/gacha_a/uma_pickup.html`  SHA256: `1ba0f8530f5ec30832158518def4087f5e8d72ae53b877fcf09562addafce660`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.fate-go.jp/news/
  - 取得日時: 2026-12-10T18:13:16+09:00 / HTTP 200 / 108 bytes
  - 保存: `raw/gacha_a/fgo_news.html`  SHA256: `71fde7b4e48ba077a0f9cf4f5b7bd5057fd9ce6a8ae1d4611d25e7914189e061`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/news/detail.php?id=3300
  - 取得日時: 2026-12-10T18:13:30+09:00 / HTTP 200 / 713,184 bytes
  - 保存: `raw/gacha_a/uma3300.html`  SHA256: `1ba0f8530f5ec30832158518def4087f5e8d72ae53b877fcf09562addafce660`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://wutheringwaves.kurogames.com/jp/main/news/detail/762
  - 取得日時: 2026-12-10T18:13:30+09:00 / HTTP 200 / 10,141 bytes
  - 保存: `raw/gacha_a/wuwa762.html`  SHA256: `2efba17c26ba92b0757891e995c4487aa76ac463391c5f019580bf01a132bf2c`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://sdk.hoyoverse.com/payment/genshin/ja
  - 取得日時: 2026-12-10T18:14:08+09:00 / HTTP 200 / 156,004 bytes
  - 保存: `raw/gacha_a/genshin_pay.html`  SHA256: `64a78b04a8e5650e078614cceaf9022b9723b3d55096aa5150fa2331c7976f0b`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 12000 ← 「JP¥12,000」
    - `pack_currency_amount` = 6480 ← 「6480 創世結晶」

- **URL**: https://support.umamusume.jp/
  - 取得日時: 2026-12-10T18:14:10+09:00 / HTTP 200 / 419,129 bytes
  - 保存: `raw/gacha_a/uma_support.html`  SHA256: `751f5200bf5ed44ba1875b662c5dc8fdb181eeae52265b8dd334c8fa62a81d72`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `guarantee_after_lost` = False ← 「そのため、ガチャを特定回数引くことで必ずご希望の育成ウマ娘やサポートカードがガチャから出現する仕組みではございません。」

- **URL**: https://granbluefantasy.jp/pages/?p=49518
  - 取得日時: 2026-12-10T18:14:11+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/gacha_a/gbf49518.html`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://news.fate-go.jp/2026/10/grand_substitute_pu
  - 取得日時: 2026-12-10T18:14:43+09:00 / HTTP 200 / 27,722 bytes
  - 保存: `raw/gacha_a/fgo_pu2026.html`  SHA256: `fcb805c9962b4487fef7a87876fe7a9860829323da7e9042e360bd4bb1143986`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `hard_pity_pulls` = 330 ← 「・期間限定ピックアップ召喚において、329回以内にピックアップ対象の★5(SSR)サーヴァントが召喚されなかった場合、330回目の召喚をおこなった際にピックアップ対象の★5(SSR)サーヴァントを必ず1騎「確定召喚」できます。」
    - `guarantee_after_lost` = False ← 「・期間限定ピックアップ召喚において、329回以内にピックアップ対象の★5(SSR)サーヴァントが召喚されなかった場合、330回目の召喚をおこなった際にピックアップ対象の★5(SSR)サーヴァントを必ず1騎「確定召喚」できます。」
    - `hard_pity_pulls` = 330 ← 「おいて、329回以内にピックアップ対象の★5(SSR)サーヴァントが召喚されなかった場合、330回目の召喚をおこなった際にピックアップ対象の★5(SSR)サーヴァントを必ず1騎「確定召喚」できます。」
    - `guarantee_after_lost` = False ← 「・期間限定ピックアップ召喚において、329回以内にピックアップ対象の★5(SSR)サーヴァントが召喚されなかった場合、330回目の召喚をおこなった際にピックアップ対象の★5(SSR)サーヴァントを必ず1騎「確定召喚」できます。」

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&id=3300
  - 取得日時: 2026-12-10T18:14:44+09:00 / HTTP 200 / 249 bytes
  - 保存: `raw/gacha_a/uma3300_api.json`  SHA256: `8a5c5cf4b3cb3b2736ea28b5df80b3d1a1fa49e7b4ba550e480a426428c3d244`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://gs.hoyoverse.com/genshin/event/official-gacha-probability/bundle_edf7b1bd44eaeb2641a6.js
  - 取得日時: 2026-12-10T18:14:53+09:00 / HTTP 200 / 50,293 bytes
  - 保存: `raw/gacha_a/genshin_prob_bundle.js`  SHA256: `ad54e30df193d6ead27294b161ecdc77ed8b9f8b9add602692324701de06b488`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/bluearchive_jp_web/js/app.f992dae9.js
  - 取得日時: 2026-12-10T18:14:54+09:00 / HTTP 200 / 35,829 bytes
  - 保存: `raw/gacha_a/blue_app.js`  SHA256: `d245be419bae6a34960158ac25af338b87599c2e57fad415b096718b656debf1`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://online.aniplex.co.jp/saint_quartz
  - 取得日時: 2026-12-10T18:14:55+09:00 / HTTP 200 / 592,664 bytes
  - 保存: `raw/gacha_a/fgo_shop.html`  SHA256: `7f4e2f2922d0cde2772dc904803e3c8b06a12db735ba9b26d842a6f4d4aa4368`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://operation-webstatic.hoyoverse.com/gacha_info/hk4e/os_asia/gacha/list.json
  - 取得日時: 2026-12-10T18:15:17+09:00 / HTTP 200 / 988 bytes
  - 保存: `raw/gacha_a/genshin_list.json`  SHA256: `b427452d20bd0aed4405be00257e179bf733012d8ebe5e2ab708639b640f0135`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/bluearchive_jp_web/js/view-newsJump_context-vue.759828e8.js
  - 取得日時: 2026-12-10T18:15:18+09:00 / HTTP 200 / 1,695 bytes
  - 保存: `raw/gacha_a/blue_news_chunk.js`  SHA256: `c5a684d535a061ecb7da9ec3e92f4c6432571a6b148a3b16ea541e0d35ddb5a9`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=679
  - 取得日時: 2026-12-10T18:15:28+09:00 / HTTP 200 / 13,066 bytes
  - 保存: `raw/gacha_a/blue679_api.json`  SHA256: `ffcd4a64744c03f8509ecf21d9c4390404edffd685fa232a64fa70a46f6c4e14`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `hard_pity_pulls` = 200 ← 「「呼び出しチャージ」のカウント数が「200」に達する募集の際には、必ずピックアップ対象の生徒がお迎えできます。」
    - `guarantee_after_lost` = False ← 「「呼び出しチャージ」のカウント数が「100」に達する募集を行った際、必ず★3生徒が登場し、50%の確率でピックアップ生徒をお迎えできます。また、「呼び出しチャージ」のカウント数が「200」に達する募集の際には、必ずピックアップ対象の生徒がお迎えできます。」
    - `hard_pity_pulls` = 200 ← 「、50%の確率でピックアップ生徒をお迎えできます。また、「呼び出しチャージ」のカウント数が「200」に達する募集の際には、必ずピックアップ対象の生徒がお迎えできます。」
    - `guarantee_after_lost` = False ← 「えできるまで、募集を行う毎にカウントされます。「呼び出しチャージ」のカウント数が「100」に達する募集を行った際、必ず★3生徒が登場し、50%の確率でピックアップ生徒をお迎えできます。また、「呼び出しチャージ」のカウント数が「200」に達する募集の際には、必ずピックアップ対象の生徒がお迎えできます。」

- **URL**: https://gs.hoyoverse.com/static/rpg-official-gacha-probability/bundle_719df424e6d58f3943d3.js
  - 取得日時: 2026-12-10T18:15:28+09:00 / HTTP 200 / 42,024 bytes
  - 保存: `raw/gacha_a/starrail_bundle.js`  SHA256: `8468903cc6a14aff6066b3f3be4b382ea6d86fc304681eb7efefb9aee7c5d82a`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://operation-webstatic.hoyoverse.com/gacha_info/hkrpg/prod_official_asia/gacha/list.json
  - 取得日時: 2026-12-10T18:15:38+09:00 / HTTP 200 / 3,461 bytes
  - 保存: `raw/gacha_a/starrail_list.json`  SHA256: `5daf029682e12f5168e20214794749c414565a2945f5c2f56fb5299e599c09ca`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://operation-webstatic.hoyoverse.com/gacha_info/hkrpg/prod_official_asia/92d9ade0ec396252823b0ac911fd9e583ec162d0/ja-jp.json
  - 取得日時: 2026-12-10T18:15:52+09:00 / HTTP 200 / 20,784 bytes
  - 保存: `raw/gacha_a/starrail_char_ja-jp.json`  SHA256: `1d6d9454206306d6a26a0c3418c8fd3f4e61494fc123a39bec1b3a0ef421b82e`（再計算: 一致）
  - 検証済み抜粋（7件）:
    - `copies_for_max` = 7 ← 「開拓者様が★5キャラクターを2～7回重複して獲得した時、該当キャラクターの「星魂」×1と、「消えない星芒」×40に変換されます。」
    - `top_rarity_rate` = 0.006 ← 「●イベント期間中、★5キャラクターの基礎出現確率は0.600%、総合出現確率（獲得確定を含む）は1.600%、最大90回跳躍すると確定で★5キャラクターを獲得できます。」
    - `consolidated_top_rate` = 0.016 ← 「●イベント期間中、★5キャラクターの基礎出現確率は0.600%、総合出現確率（獲得確定を含む）は1.600%、最大90回跳躍すると確定で★5キャラクターを獲得できます。」
    - `pickup_share` = 0.5 ← 「●跳躍で★5キャラクターが出現した時、50%の確率で今期のピックアップ★5キャラクター「星神★アッハ（愉悦・量子）」を獲得できます。また、50%の確率で、今期の跳躍で獲得可能な★5キャラクターを獲得できます（獲得可能な★5キャラクターご」
    - `hard_pity_pulls` = 90 ← 「5キャラクターの基礎出現確率は0.600%、総合出現確率（獲得確定を含む）は1.600%、最大90回跳躍すると確定で★5キャラクターを獲得できます。」
    - `guarantee_after_lost` = True ← 「ターごとの出現確率は均等です）。獲得した★5キャラクターが今期のピックアップではない場合、次に★5キャラクターが出現する時には必ずピックアップを獲得できます。今期のピックアップ★5キャラクターの総合出現確率（獲得確定を含む）は1.113%です。」
    - `copies_for_max` = 7 ← 「●開拓者様が★5キャラクターを2～7回重複して獲得した時、該当キャラクターの「星魂」×1と、「消えない星芒」×40に変換されます。8回目以降の獲得では、「銀の伴星」×1および「消えない星芒」×100に変換さ」

- **URL**: https://operation-webstatic.hoyoverse.com/gacha_info/hkrpg/prod_official_asia/92d9ade0ec396252823b0ac911fd9e583ec162d0/en-us.json
  - 取得日時: 2026-12-10T18:15:52+09:00 / HTTP 200 / 19,828 bytes
  - 保存: `raw/gacha_a/starrail_char_en-us.json`  SHA256: `6f6fd87306c54883776e66ca72d2a09deea74169e6d1cdbb560fd46d8ef18ad1`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://operation-webstatic.hoyoverse.com/gacha_info/hk4e/os_asia/63b9ded06306324b49d66968ca2f4b17d87f9b6a/ja-jp.json
  - 取得日時: 2026-12-10T18:16:17+09:00 / HTTP 200 / 19,038 bytes
  - 保存: `raw/gacha_a/genshin_char.json`  SHA256: `6103fe64737d48488ef9521f8cba78222898dcde3e7f51f04cc32113c3ca7148`（再計算: 一致）
  - 検証済み抜粋（7件）:
    - `pickup_share` = 0.55 ← 「「掴みし明光」が発動した場合を含め、★5キャラクターを獲得する際に、今期のピックアップ★5キャラクター「隙を過ぐ仙駒、幽隠の泉·兹白(岩)」が出現する総合確率は55.000%となります。」
    - `pickup_rate` = 0.5 ← 「祈願で★5キャラクターが出現した時、50.000%の基礎確率で（すなわち「掴みし明光」の発動を含まない場合）、今期のピックアップ★5キャラクター「隙を過ぐ仙駒、幽隠の泉·兹白(岩)」を獲得できます。」
    - `top_rarity_rate` = 0.006 ← 「今期のイベント祈願・「豊穣の要」において、★5キャラクターの基礎出現確率は0.600%です。総合出現確率（天井を含めて）は1.600%です。最大90連祈願で必ず★5キャラクターを獲得できます。」
    - `consolidated_top_rate` = 0.016 ← 「期のイベント祈願・「豊穣の要」において、★5キャラクターの基礎出現確率は0.600%です。総合出現確率（天井を含めて）は1.600%です。最大90連祈願で必ず★5キャラクターを獲得できます。」
    - `pickup_share` = 0.55 ← 「る際に、今期のピックアップ★5キャラクター「隙を過ぐ仙駒、幽隠の泉·兹白(岩)」が出現する総合確率は55.000%となります。\nまた、★5キャラクターを獲得した時に、ピックアップ★5キャラクターを獲得できず、次の規定回数内でピックアップ★5キャラクターを獲得するということ」
    - `hard_pity_pulls` = 90 ← 「ラクターの基礎出現確率は0.600%です。総合出現確率（天井を含めて）は1.600%です。最大90連祈願で必ず★5キャラクターを獲得できます。」
    - `guarantee_after_lost` = True ← 「今回の祈願で獲得した★5キャラクターが今期のピックアップキャラクターではなかった場合、次に当祈願で★5キャラクターを獲得した時に必ず今期のピックアップ★5キャラクターを獲得できます。」

- **URL**: https://webstatic.mihoyo.com/static/mihoyo-nap-official-gacha-probability-fe/index.html?lang=ja-jp
  - 取得日時: 2026-12-10T18:16:41+09:00 / HTTP 200 / 1,702 bytes
  - 保存: `raw/gacha_a/zzz_prob2.html`  SHA256: `622f312b4e4a75e87884ff1c43b0ce082d9ac04f132617b0428ec8a7046b4532`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webstatic.mihoyo.com/static/mihoyo-nap-official-gacha-probability-fe/bundle_49928d019f87eaff532a.js
  - 取得日時: 2026-12-10T18:16:49+09:00 / HTTP 200 / 59,102 bytes
  - 保存: `raw/gacha_a/zzz_bundle.js`  SHA256: `53a0be8b43e7cb5e9c6b5678111abb9c2a2354b5d1ea15d9e5c2d988dff20307`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://operation-webstatic.mihoyo.com/gacha_info/nap/prod_gf_cn/gacha/list.json
  - 取得日時: 2026-12-10T18:16:56+09:00 / HTTP 200 / 1,168 bytes
  - 保存: `raw/gacha_a/zzz_list.json`  SHA256: `a0e06df03f4c4a9ad01686cda9b4ca8f9848c61b3c66f23f559146d715c7c602`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://operation-webstatic.mihoyo.com/gacha_info/nap/prod_gf_cn/658a4de1f8a8d6c8204c0989e107e621c1ac0b17/ja-jp.json
  - 取得日時: 2026-12-10T18:17:03+09:00 / HTTP 200 / 25,688 bytes
  - 保存: `raw/gacha_a/zzz_exclusive_ja-jp.json`  SHA256: `75e24c35358a53dcdf93c24d688ab749fb103d66d3f16117fcfd2ce752295723`（再計算: 一致）
  - 検証済み抜粋（7件）:
    - `copies_for_max` = 7 ← 「同じS級エージェントを2～7回重複して招集した時、該当エージェントの[クローズアップ]×1と[余波シグナル]×40に変換されます。」
    - `top_rarity_rate` = 0.006 ← 「今期の独占チャンネルにおいて、変調によるS級エージェントの基礎受信確率は0.600%、最大90回の変調で確定排出が発動し、必ずS級エージェントを招集できます。S級エージェントの総合受信確率（確定排出を含む）は1.600%です。今期の限」
    - `consolidated_top_rate` = 0.016 ← 「最大90回の変調で確定排出が発動し、必ずS級エージェントを招集できます。S級エージェントの総合受信確率（確定排出を含む）は1.600%です。今期の限定S級エージェントの総合受信確率（確定排出を含む）は1.067%です。」
    - `pickup_share` = 0.5 ← 「変調でS級エージェントを招集した場合、50.000%の確率で今期の期間限定S級エージェントを招集できます。変調で招集したS級エージェントが今期の期間限定S級エージェントではない場合、変調で次にS級エージェントを招集した時、必ず今期の期間限定S級エージェン」
    - `hard_pity_pulls` = 90 ← 「独占チャンネルにおいて、変調によるS級エージェントの基礎受信確率は0.600%、最大90回の変調で確定排出が発動し、必ずS級エージェントを招集できます。S級エージェントの総合受信確率（確定排出を含む）は1.600%です。今期の限定S級エージェントの総合受信確率（確定排出を含む）は1.067%です。」
    - `guarantee_after_lost` = True ← 「ントが今期の期間限定S級エージェントではない場合、変調で次にS級エージェントを招集した時、必ず今期の期間限定S級エージェント[サンブリンガー]を招集できます。」
    - `copies_for_max` = 7 ← 「• 同じS級エージェントを2～7回重複して招集した時、該当エージェントの[クローズアップ]×1と[余波シグナル]×40に変換されます。8回目以降の招集では、[特別招待状]×1と[余波シグナル]×100に」

- **URL**: https://operation-webstatic.mihoyo.com/gacha_info/nap/prod_gf_cn/658a4de1f8a8d6c8204c0989e107e621c1ac0b17/en-us.json
  - 取得日時: 2026-12-10T18:17:04+09:00 / HTTP 200 / 23,403 bytes
  - 保存: `raw/gacha_a/zzz_exclusive_en-us.json`  SHA256: `2a282e2daba0d0e4f14fb5a11fdbb625c2813b34d4faf15dd25feca790d37492`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://operation-webstatic.mihoyo.com/gacha_info/nap/prod_gf_cn/658a4de1f8a8d6c8204c0989e107e621c1ac0b17/zh-cn.json
  - 取得日時: 2026-12-10T18:17:04+09:00 / HTTP 200 / 22,109 bytes
  - 保存: `raw/gacha_a/zzz_exclusive_zh-cn.json`  SHA256: `743863fdfca9ef18e8c86f3898171cc571796dbefff10252874e3c873efa6f04`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://sdk.hoyoverse.com/payment/zenless/ja
  - 取得日時: 2026-12-10T18:17:31+09:00 / HTTP 200 / 38,067 bytes
  - 保存: `raw/gacha_a/zzz_pay.html`  SHA256: `8631c3cfa888e284a2a447f146fdfae82906ea8c018e96c04377b74ab309bfef`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://sdk.hoyoverse.com/payment/zenless/ja/index.html
  - 取得日時: 2026-12-10T18:17:41+09:00 / HTTP 200 / 38,067 bytes
  - 保存: `raw/gacha_a/zzz_pay2.html`  SHA256: `8631c3cfa888e284a2a447f146fdfae82906ea8c018e96c04377b74ab309bfef`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://play.google.com/store/apps/details?id=com.HoYoverse.hkrpgoversea&hl=ja
  - 取得日時: 2026-12-10T18:18:16+09:00 / HTTP 200 / 1,315,131 bytes
  - 保存: `raw/gacha_a/starrail_gplay.html`  SHA256: `8b9ebf8bbbe05266da9f48635f5f2a6cd71010794e7ee807e02e2f93b08055ba`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://store.playstation.com/ja-jp/product/EP7476-PPSA08458_00-HSRPSVC6THTIER60
  - 取得日時: 2026-12-10T18:18:42+09:00 / HTTP 200 / 307,350 bytes
  - 保存: `raw/gacha_a/starrail_ps6480.html`  SHA256: `f215843871b7d78964687dee5c53daa79775fc6484425ff06dd044a170971c89`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 12068 ← 「¥12,068」
    - `pack_currency_amount` = 6480 ← 「『崩壊：スターレイル』でこのアイテムを購入して「往日の夢華」×6480を獲得できます。」

- **URL**: https://store.playstation.com/ja-jp/product/EP7711-PPSA20599_00-NAPPS5VC1USD9999
  - 取得日時: 2026-12-10T18:18:43+09:00 / HTTP 200 / 307,042 bytes
  - 保存: `raw/gacha_a/zzz_ps6480.html`  SHA256: `86258995ee3c994d3ac45588396b67a170624ca3893611d26b1d8f9f89e492c9`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 12068 ← 「¥12,068」
    - `pack_currency_amount` = 6480 ← 「『ゼンレスゾーンゼロ』• モノクローム6480枚」

- **URL**: https://webusstatic.yo-star.com/bluearchive_jp_web/js/view-newsJump-vue.232a176e.js
  - 取得日時: 2026-12-10T18:18:55+09:00 / HTTP 200 / 10,649 bytes
  - 保存: `raw/gacha_a/blue_newslist_chunk.js`  SHA256: `0349a73f92365865ff71b4c6a226c9bc88e58f07d865b23ac92ef38f9b56a5ea`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/news/list?typeId=0&pageNum=16&pageIndex=1
  - 取得日時: 2026-12-10T18:19:06+09:00 / HTTP 200 / 201,832 bytes
  - 保存: `raw/gacha_a/blue_newslist.json`  SHA256: `acd11458f849911f359f7897647664444d8be44f5187d881e074c1137c1606fa`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/news/detail?id=719
  - 取得日時: 2026-12-10T18:19:11+09:00 / HTTP 200 / 11,238 bytes
  - 保存: `raw/gacha_a/blue719_api.json`  SHA256: `b698ac2e6234dedb6e5df6c9f525c1e5da46aafcdb141239c35a00ca91a1322a`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/bluearchive_jp_web/js/view-help-list-vue.2e000eb7.js
  - 取得日時: 2026-12-10T18:19:17+09:00 / HTTP 200 / 22,213 bytes
  - 保存: `raw/gacha_a/blue_help_chunk.js`  SHA256: `f36e96ad630dfaa9a173a994e9595654fa8badfe7807a0d6b34e45151b8c268e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/proj-medium-other
  - 取得日時: 2026-12-10T18:19:22+09:00 / HTTP 200 / 307 bytes
  - 保存: `raw/gacha_a/blue_faq_medium.json`  SHA256: `8f75ad50f9b3bf16efc3287663a85dbe0474d84d9ed22537edf1f39c8bcc759d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E5%8B%9F%E9%9B%86%E7%A2%BA%E7%8E%87
  - 取得日時: 2026-12-10T18:19:30+09:00 / HTTP 200 / 77 bytes
  - 保存: `raw/gacha_a/blue_faq_search.json`  SHA256: `8d237f9b0696ec5405396dfd2235aeb199884a9462f869ea65380aa276956093`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E7%A2%BA%E7%8E%87
  - 取得日時: 2026-12-10T18:19:34+09:00 / HTTP 200 / 9,541 bytes
  - 保存: `raw/gacha_a/blue_faq_search2.json`  SHA256: `1e24e7391bd46589af0488d12affa7533c35cec60c9dd44bdceccfe4fdde2d81`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/search?word=%E3%83%94%E3%83%83%E3%82%AF%E3%82%A2%E3%83%83%E3%83%97%E5%8B%9F%E9%9B%86
  - 取得日時: 2026-12-10T18:19:38+09:00 / HTTP 200 / 77 bytes
  - 保存: `raw/gacha_a/blue_faq_search3.json`  SHA256: `8d237f9b0696ec5405396dfd2235aeb199884a9462f869ea65380aa276956093`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/bluearchive_jp_web/js/view-help-index-vue.ce1fd899.js
  - 取得日時: 2026-12-10T18:19:48+09:00 / HTTP 200 / 11,211 bytes
  - 保存: `raw/gacha_a/blue_helpindex_chunk.js`  SHA256: `5f0490c9e6c4b6433f3a6f14d0f48e4d81849ca116d1dc34f83b6e27d9d0f00d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://payment.yostar.co.jp/index
  - 取得日時: 2026-12-10T18:19:48+09:00 / HTTP 200 / 880 bytes
  - 保存: `raw/gacha_a/yostar_pay.html`  SHA256: `025ab24f53bc5c8a3dd3ff25ba0eaaed24b57664ed80d670e4549e760a0cc3ef`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/proj-large?type=1
  - 取得日時: 2026-12-10T18:19:52+09:00 / HTTP 200 / 1,536 bytes
  - 保存: `raw/gacha_a/blue_faq_large.json`  SHA256: `7a05533b984646b364d503e9437765ee0baed0dbe44c9a9ba6d25e58c9cdd4f7`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/proj-medium?projLargeId=bedEEbnL1
  - 取得日時: 2026-12-10T18:19:57+09:00 / HTTP 200 / 144 bytes
  - 保存: `raw/gacha_a/blue_faq_shop.json`  SHA256: `cd6f379be739a9db8401cc7754b8bbc5dbd2832b0dd18a9ba376efa684be5302`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/proj-detail?projSmallId=mGxYFB8Fl&tree=1
  - 取得日時: 2026-12-10T18:20:01+09:00 / HTTP 200 / 66 bytes
  - 保存: `raw/gacha_a/blue_faq_shop_detail.json`  SHA256: `3c58f3c3b513610085d3a0183fcf979bad4d95f4963b062ca46e41dfa0a9e76e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://api-web.bluearchive.jp/api/faq/proj-small?projMediumId=mGxYFB8Fl
  - 取得日時: 2026-12-10T18:20:05+09:00 / HTTP 200 / 206 bytes
  - 保存: `raw/gacha_a/blue_faq_shop_small.json`  SHA256: `830240db16beec7eb7c1dca82c317d832b4717031b211867096f01b7cd6e2aae`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://webusstatic.yo-star.com/bluearchive_jp_web/js/view-system-vue.076bffaf.js
  - 取得日時: 2026-12-10T18:20:11+09:00 / HTTP 200 / 4,328 bytes
  - 保存: `raw/gacha_a/blue_system_chunk.js`  SHA256: `7a343a2fdb0124c507a26bafe90f5caaf431e4aae8dc0ecc230c0a125095f645`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/_nuxt/js/entry-n_Fo9yT9.js
  - 取得日時: 2026-12-10T18:20:23+09:00 / HTTP 200 / 481,285 bytes
  - 保存: `raw/gacha_a/uma_entry.js`  SHA256: `44e93da672ee092aff858226954fb37acdcaecb429f4f22af9bfe291bfd8949e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3300
  - 取得日時: 2026-12-10T18:20:28+09:00 / HTTP 200 / 249 bytes
  - 保存: `raw/gacha_a/uma_api_try.json`  SHA256: `8a5c5cf4b3cb3b2736ea28b5df80b3d1a1fa49e7b4ba550e480a426428c3d244`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&id=3567
  - 取得日時: 2026-12-10T18:20:29+09:00 / HTTP 200 / 249 bytes
  - 保存: `raw/gacha_a/uma_api_try.json`  SHA256: `8a5c5cf4b3cb3b2736ea28b5df80b3d1a1fa49e7b4ba550e480a426428c3d244`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://umamusume.jp/api/ajax/pr_info_detail?format=json&announce_id=3567
  - 取得日時: 2026-12-10T18:20:35+09:00 / HTTP 200 / 9,769 bytes
  - 保存: `raw/gacha_a/uma3567_api.json`  SHA256: `6fcf5d90eded2ff4d3c224c2b4551b88128f78dffc6d8ea634a2416a8413ff88`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `exchange_pulls` = 200 ← 「3\u4e2d\u306b\u4f7f\u7528\u3057\u306a\u304b\u3063\u305f200Pt\u672a\u6e80\u306e\u300c\u80b2\u6210\u30a6\u30de\u5a18\u4ea4\u63dbPt\u」
    - `exchange_pulls` = 200 ← 「06b\u4f7f\u7528\u3057\u306a\u304b\u3063\u305f200Pt\u672a\u6e80\u306e\u300c\u80b2\u6210\u30a6\u30de\u5a18\u4ea4\u63dbPt\u300d\」

- **URL**: https://webstore.cygames.com/umamusume/
  - 取得日時: 2026-12-10T18:20:49+09:00 / HTTP 200 / 81,107 bytes
  - 保存: `raw/gacha_a/uma_webstore.html`  SHA256: `720ce76b8ecd7cd40cae652cc9e6c9305af6c14a325fa478c9aeb455957a0329`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/pages/?p=64475
  - 取得日時: 2026-12-10T18:20:59+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/gacha_a/gbf64475.html`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://online.aniplex.co.jp/info/guide_saint_quartz.html
  - 取得日時: 2026-12-10T18:21:03+09:00 / HTTP 200 / 532,292 bytes
  - 保存: `raw/gacha_a/fgo_shop_guide.html`  SHA256: `acc6a2cfec7e6b8d87ce77665ca5e5a38a8b8cdf4b5655fb945eefea95772781`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://news.fate-go.jp/info/servant_coin/
  - 取得日時: 2026-12-10T18:21:12+09:00 / HTTP 200 / 26,354 bytes
  - 保存: `raw/gacha_a/fgo_coin.html`  SHA256: `2683c8108d7589987275f58806a27dc1d00bbdbbe1edfee5224334a840bcba74`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.jp/wp-json/wp/v2/search?search=%E3%83%AC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%89%E3%83%95%E3%82%A7%E3%82%B9
  - 取得日時: 2026-12-10T18:21:24+09:00 / HTTP 200 / 31,027 bytes
  - 保存: `raw/gacha_a/gbf_wp.json`  SHA256: `9e7b8b82b4cd2ec7a7c297ec7631c61f7dc11c6086f37b1e2e26b0f09a902209`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://wutheringwaves.kurogames.com/en/main/news/detail/762
  - 取得日時: 2026-12-10T18:21:24+09:00 / HTTP 200 / 8,852 bytes
  - 保存: `raw/gacha_a/wuwa762en.html`  SHA256: `63402157dda64d8bce153b05c0e86eb3614e212302b5375d5ea27508fb755eda`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/news/64475
  - 取得日時: 2026-12-10T18:21:29+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/gacha_a/gbf_try.html`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 上書き済み（後続の取得で同一パスに保存、現在 1d581575af62a045…））
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/news/detail/64475
  - 取得日時: 2026-12-10T18:21:30+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/gacha_a/gbf_try.html`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 上書き済み（後続の取得で同一パスに保存、現在 1d581575af62a045…））
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.jp/news/64475
  - 取得日時: 2026-12-10T18:21:30+09:00 / HTTP 200 / 31,027 bytes
  - 保存: `raw/gacha_a/gbf_try.html`  SHA256: `9e7b8b82b4cd2ec7a7c297ec7631c61f7dc11c6086f37b1e2e26b0f09a902209`（再計算: 上書き済み（後続の取得で同一パスに保存、現在 1d581575af62a045…））
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/news
  - 取得日時: 2026-12-10T18:21:31+09:00 / HTTP 200 / 16,879 bytes
  - 保存: `raw/gacha_a/gbf_try.html`  SHA256: `1d581575af62a0459901cb31091169260c608ec78294f974702f13b3becf66f6`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.jp/
  - 取得日時: 2026-12-10T18:21:35+09:00 / HTTP 200 / 31,027 bytes
  - 保存: `raw/gacha_a/gbf_home.html`  SHA256: `9e7b8b82b4cd2ec7a7c297ec7631c61f7dc11c6086f37b1e2e26b0f09a902209`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/ja/news/
  - 取得日時: 2026-12-10T18:21:39+09:00 / HTTP 200 / 17,196 bytes
  - 保存: `raw/gacha_a/gbf_newslist.html`  SHA256: `4e596c773a2f7b36e85237c2c29c0f00b7e2116160a4e765f8fd693835bda979`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/ja/news/__data.json
  - 取得日時: 2026-12-10T18:21:43+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/gacha_a/gbf_newsdata.json`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/_app/immutable/chunks/news_text_16.JqEfOfoW.js
  - 取得日時: 2026-12-10T18:21:48+09:00 / HTTP 200 / 963 bytes
  - 保存: `raw/gacha_a/gbf_newstext16.js`  SHA256: `263454fd21d2602eaaa85a43ea637b25ee1879f45d569eafd058858390d970eb`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/_app/immutable/nodes/13._qUXEK8w.js
  - 取得日時: 2026-12-10T18:21:56+09:00 / HTTP 200 / 5,456 bytes
  - 保存: `raw/gacha_a/gbf_node13.js`  SHA256: `b3f1d1563cd0d8f8e57b6a2f6bb191b04d9966a9f9d23767f69f55958019034c`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/ja/news/p64475/
  - 取得日時: 2026-12-10T18:22:01+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/gacha_a/gbf_legfest2025.html`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/_app/immutable/chunks/page_settings.wQR04nIy.js
  - 取得日時: 2026-12-10T18:22:16+09:00 / HTTP 200 / 7,557 bytes
  - 保存: `raw/gacha_a/gbf_pagesettings.js`  SHA256: `58b60526e82aa8c14a23e7cd687fd9464f55c4dce02c300630d248de117616cf`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/_app/immutable/chunks/Loading.SFBe-MN4.js
  - 取得日時: 2026-12-10T18:22:17+09:00 / HTTP 200 / 2,228 bytes
  - 保存: `raw/gacha_a/gbf_loading.js`  SHA256: `0a4f8a94de7178971a223f2b699f19ef462465078fe667ebb8c8d7b6c0d1d76f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/rcms-api/news/1?cnt=10&pageID=1&_lang=ja
  - 取得日時: 2026-12-10T18:22:22+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/gacha_a/gbf_rcms_list.json`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.jp/news/index.php
  - 取得日時: 2026-12-10T18:22:33+09:00 / HTTP 200 / 17,196 bytes
  - 保存: `raw/gacha_a/gbf_oldnews.html`  SHA256: `4e596c773a2f7b36e85237c2c29c0f00b7e2116160a4e765f8fd693835bda979`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://granbluefantasy.com/ja/news/p49518/
  - 取得日時: 2026-12-10T18:22:34+09:00 / HTTP 200 / 4,504 bytes
  - 保存: `raw/gacha_a/gbf_old49518.html`  SHA256: `241cec99a347e22abf577b6c9c12723c5f0f6c7315ac85b4783248836087243f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://wutheringwaves.kurogames.com/static4.0/assets/index-2c038a32.js
  - 取得日時: 2026-12-10T18:22:39+09:00 / HTTP 200 / 1,674,964 bytes
  - 保存: `raw/gacha_a/wuwa_index.js`  SHA256: `c9a32aefb0d6293b151cc5907a4b6a13298736a13f83ae760715db20f4345023`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://wiki.hoyolab.com/pc/genshin/entry/2952?lang=ja-jp
  - 取得日時: 2026-12-10T18:23:06+09:00 / HTTP 200 / 7,389 bytes
  - 保存: `raw/gacha_a/genshin_wiki_fate.html`  SHA256: `0853b3d7314eec3e228e9297ec804b48baf5833e978269aca7e3514f6a9f625f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.hoyolab.com/article/47507076
  - 取得日時: 2026-12-10T18:23:12+09:00 / HTTP 200 / 7,213 bytes
  - 保存: `raw/gacha_a/zzz_hoyolab_tool.html`  SHA256: `827050803b9257ec696b7b0ad7f720623566eee7c2e17063f7d61755fd6363a3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://wiki.hoyolab.com/pc/genshin/entry/3485?lang=ja-jp
  - 取得日時: 2026-12-10T18:23:12+09:00 / HTTP 200 / 7,389 bytes
  - 保存: `raw/gacha_a/genshin_wiki_primo.html`  SHA256: `0853b3d7314eec3e228e9297ec804b48baf5833e978269aca7e3514f6a9f625f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://genshin.hoyoverse.com/_nuxt/ecc9222.js
  - 取得日時: 2026-12-10T18:23:24+09:00 / HTTP 200 / 3,107 bytes
  - 保存: `raw/gacha_a/genshin_nuxt_ecc9222.js`  SHA256: `4d0d1b9dd76f5e69a00fbd08f3019508136b08eef466339b12fe82b0391d4001`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://genshin.hoyoverse.com/_nuxt/7bc7a21.js
  - 取得日時: 2026-12-10T18:23:25+09:00 / HTTP 200 / 353,392 bytes
  - 保存: `raw/gacha_a/genshin_nuxt_7bc7a21.js`  SHA256: `86fb6648de741f4047c3e73e6d2507d20fe8fbecf3bb2da088462cdc8ed69b74`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://genshin.hoyoverse.com/_nuxt/fd75b4a.js
  - 取得日時: 2026-12-10T18:23:25+09:00 / HTTP 200 / 3,821,312 bytes
  - 保存: `raw/gacha_a/genshin_nuxt_fd75b4a.js`  SHA256: `8f8902e931a143854224d7fca7fc7b4f9fb8e22064d5cca9bcd9616121a3628f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://genshin.hoyoverse.com/_nuxt/fcae9db.js
  - 取得日時: 2026-12-10T18:23:26+09:00 / HTTP 200 / 145,923 bytes
  - 保存: `raw/gacha_a/genshin_nuxt_fcae9db.js`  SHA256: `653aea465f9f1bc3fbe1f6550e6bd755ee60961d24ec3f73764b00e20cc782c6`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://sg-public-api-static.hoyoverse.com/content_v2_user/app/a1b1f9d3315447cc/getContent?iAppId=32&iInfoId=5551&sLangKey=ja-jp
  - 取得日時: 2026-12-10T18:23:33+09:00 / HTTP 200 / 56 bytes
  - 保存: `raw/gacha_a/genshin_faq_api.json`  SHA256: `8b0f85108af02b3cd3a7ef7d2e29a23be57c736bed89339c5ad82de643a8cc00`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://genshin.hoyoverse.com/ja/shop
  - 取得日時: 2026-12-10T18:23:47+09:00 / HTTP 200 / 11,355 bytes
  - 保存: `raw/gacha_a/genshin_shop_try.html`  SHA256: `d928e9f141d12d5d48b258661bdeac9e90ec91bb5841f0a6b93baad3fb78fae3`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://store.playstation.com/ja-jp/product/EP7711-PPSA20599_00-OSSIEEZENLESS000
  - 取得日時: 2026-12-10T18:23:48+09:00 / HTTP 200 / 500,752 bytes
  - 保存: `raw/gacha_a/zzz_ps_main.html`  SHA256: `981980761b3b5835bb94e418d2b8482d43f350207389d084749340e233eb5e95`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## ソシャゲ ガチャ（後半）（worker: `gacha_b`）

- **URL**: https://www.monster-strike.com/news/20240929_8.html
  - 取得日時: 2026-12-10T18:13:04+09:00 / HTTP 200 / 70,342 bytes
  - 保存: `raw/gacha_b/monster_gen20240929.html`  SHA256: `ef19940e964780b41fc5072d3f90b6b117b7e61d291837826db0200184cd6546`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `top_rarity_rate` = 0.12 ← 「＜★5-6:12.0%＞」
    - `pickup_rate` = 0.006 ← 「ウリエル:0.6 %」

- **URL**: https://arknights.jp/news/360
  - 取得日時: 2026-12-10T18:13:37+09:00 / HTTP 200 / 3,544 bytes
  - 保存: `raw/gacha_b/arknights_360.html`  SHA256: `baed935a89762b99831608cf76911e6ff2c2d07e16c603d8bc667335c7449ced`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pad.gungho.jp/member/raregacha/light/2508/
  - 取得日時: 2026-12-10T18:14:29+09:00 / HTTP 200 / 5,587 bytes
  - 保存: `raw/gacha_b/pad_raregacha_light2508.html`  SHA256: `99a63d10d1543ef5d7bb99a4b9d9e52fa7f68e207b7f6dc136f47c48a69d5a42`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000006832.000005397.html
  - 取得日時: 2026-12-10T18:14:30+09:00 / HTTP 200 / 287,711 bytes
  - 保存: `raw/gacha_b/pjsekai_prtimes6832.html`  SHA256: `55b78f3976186cfc18bc3ddeda3599f0aca96a4bb85f5ff951a3e199457f5510`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `top_rarity_rate` = 0.03 ← 「本ガチャでは、★4メンバーのレアリティ別の提供割合が通常3%の2倍の6%となります。」
    - `top_rarity_rate` = 0.06 ← 「★4メンバーのレアリティ別の提供割合が通常3%の2倍の6%となります」

- **URL**: https://pjsekai.sega.jp/
  - 取得日時: 2026-12-10T18:14:40+09:00 / HTTP 200 / 21,057 bytes
  - 保存: `raw/gacha_b/pjsekai_home.html`  SHA256: `f6d3c49658b8f68929c9230efeb44bc03f81d5f74754a67d728c3d238daaa4f1`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/news/index.html
  - 取得日時: 2026-12-10T18:14:53+09:00 / HTTP 200 / 15,266 bytes
  - 保存: `raw/gacha_b/pjsekai_news.html`  SHA256: `9873ba1f970053fc5d8c5935d2e44495b552404ec6aa79392f77dbd187308923`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.arknights.jp/api/resource/news/detail?id=360
  - 取得日時: 2026-12-10T18:15:36+09:00 / HTTP 200 / 41,555 bytes
  - 保存: `raw/gacha_b/arknights_news360.json`  SHA256: `17b70454ecf9342a92b7b431c96f2d548bbe2c79603cc04456e67b31c2af0b70`（再計算: 一致）
  - 検証済み抜粋（10件）:
    - `soft_pity_start` = 51 ← 「50回連続で「★6オペレーター」をスカウトできなかった場合、51回目の【中堅スカウト】では「★6オペレーター」の提供割合が2%から4%まで上昇します」
    - `soft_pity_step` = 0.02 ← 「52回目では提供割合が6%となり、以後「★6オペレーター」が提供されるまで1回毎に提供割合が2%ずつ上昇していき、99回目で100%となり」
    - `top_rarity_rate` = 0.02 ← 「【中堅スカウト】全体の提供割合はリセットされて2%に戻ります」
    - `hard_pity_pulls` = 99 ← 「99回目で100%となり「★6オペレーター」を確実にスカウトできます」
    - `currency_per_pull` = 600 ← 「合成玉 × 600、またはスカウト券 × 1、もしくは中堅スカウト券 × 1を消費して1回スカウトできます」
    - `guarantee_after_lost` = True ← 「連続で150回スカウトを行ってもピックアップ中の「★6オペレーター」をスカウトできなかった場合、次に「★6オペレーター」をスカウトした際は必ずピックアップ中の「★6オペレーター」になります」
    - `top_rarity_rate` = 0.02 ← 「「★6オペレーター」の提供割合が2%から4%まで上昇します」
    - `hard_pity_pulls` = 99 ← 「99回目で100%となり「★6オペレーター」を確実にスカウトできます」
    - `currency_per_pull` = 600 ← 「合成玉 × 600、またはスカウト券 × 1、もしくは中堅スカウト券 × 1を消費して1回スカウトできます」
    - `guarantee_after_lost` = True ← 「次に「★6オペレーター」をスカウトした際は必ずピックアップ中の「★6オペレーター」になります」

- **URL**: https://pjsekai.sega.jp/master-data/json/news/index.json
  - 取得日時: 2026-12-10T18:15:54+09:00 / HTTP 200 / 147,678 bytes
  - 保存: `raw/gacha_b/pjsekai_news_index.json`  SHA256: `b54db8f9ac8adae50219385db244d9595805fc9f8d403280b27dbc3f97cd825d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/news/archive/index.html
  - 取得日時: 2026-12-10T18:16:08+09:00 / HTTP 200 / 15,645 bytes
  - 保存: `raw/gacha_b/pjsekai_news_archive.html`  SHA256: `e4ebc5c181838146f01180704c9fa8ddb4c186b357ccab02a9d521ce45a0d446`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/c00ed5749eb00c75cbfc704d915a4cba96528204.json
  - 取得日時: 2026-12-10T18:16:57+09:00 / HTTP 200 / 3,289 bytes
  - 保存: `raw/gacha_b/pjsekai_news44.json`  SHA256: `d71c3d774cfd7d16ef7ab735a95f23978be79edc3fffe80c4452aa1463f6507f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/news/8d123ce418bb427fb60f4a1afaf10f0481149c3c.json
  - 取得日時: 2026-12-10T18:17:03+09:00 / HTTP 200 / 14,793 bytes
  - 保存: `raw/gacha_b/pjsekai_news146.json`  SHA256: `4d0ecfc8cb06c7cdd2c64e62c9dd81e3ef27e73981928e1c0c7c0f5586948292`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/system/index.html
  - 取得日時: 2026-12-10T18:17:11+09:00 / HTTP 200 / 25,177 bytes
  - 保存: `raw/gacha_b/pjsekai_system.html`  SHA256: `082f7d5a40d9089378d208660f623882ef77621f3e4f745e4c8da7215d596a91`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/faq/index.html
  - 取得日時: 2026-12-10T18:17:21+09:00 / HTTP 200 / 19,028 bytes
  - 保存: `raw/gacha_b/pjsekai_faq.html`  SHA256: `a8721586cc2f24f451d5b334932c1ebcb05c1e8e3b2be3b7301a3eeb7a8b5587`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/master-data/json/faq/index.json
  - 取得日時: 2026-12-10T18:17:50+09:00 / HTTP 200 / 274,135 bytes
  - 保存: `raw/gacha_b/pjsekai_faq.json`  SHA256: `463b248c84dbde82c635509e2c53d418b5d1217968e1440b8dd1d4083369c79a`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://pjsekai.sega.jp/webstore
  - 取得日時: 2026-12-10T18:18:04+09:00 / HTTP 200 / 70,309 bytes
  - 保存: `raw/gacha_b/pjsekai_webstore.html`  SHA256: `ac7a8fda3b986412fb3bcdddb82b37e393f90a1068443e4f1dc123c3f375ed5e`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「￥10,000」
    - `pack_price_yen` = 10000 ← 「￥10,000」

- **URL**: https://webstore.game-gakuen-idolmaster.jp/
  - 取得日時: 2026-12-10T18:19:50+09:00 / HTTP 200 / 3,936 bytes
  - 保存: `raw/gacha_b/gakumas_webstore.html`  SHA256: `df68cbb70547ce888359a494449cee16e92efd306c69aae778b7674a07d9fe3e`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://idolmaster-official.jp/news/01_20075
  - 取得日時: 2026-12-10T18:19:54+09:00 / HTTP 200 / 151,955 bytes
  - 保存: `raw/gacha_b/gakumas_portal20075.html`  SHA256: `1b7c439dd41f40699093d8ac1e21dd86b584ca9b74c42579943e08e565a5f537`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `pack_price_yen` = 9800 ← 「ジュエル 12,300個 を9,800円で販売！（1人1回まで）」
    - `pack_currency_amount` = 12300 ← 「ジュエル 12,300個 を9,800円で販売！（1人1回まで）」
    - `pack_price_yen` = 9800 ← 「ジュエル 12,300個 を9,800円で販売！（1人1回まで）」
    - `pack_currency_amount` = 12300 ← 「ジュエル 12,300個 を9,800円で販売！（1人1回まで）」

- **URL**: https://prtimes.jp/main/html/rd/p/000001946.000051316.html
  - 取得日時: 2026-12-10T18:19:55+09:00 / HTTP 200 / 260,662 bytes
  - 保存: `raw/gacha_b/gakumas_prtimes1946.html`  SHA256: `3415e838d9cbb359ece96e918bccd60f3ff735e6967670837e1ce45e18e6e96a`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://idolmaster-official.jp/news/01_18914
  - 取得日時: 2026-12-10T18:20:07+09:00 / HTTP 200 / 128,768 bytes
  - 保存: `raw/gacha_b/gakumas_portal18914.html`  SHA256: `1ff1ca8ace08fb553e9bed51c85540ca294d378bf0393952acffcbf7093a4f07`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000001257.000051316.html
  - 取得日時: 2026-12-10T18:20:07+09:00 / HTTP 200 / 264,354 bytes
  - 保存: `raw/gacha_b/gakumas_prtimes1257.html`  SHA256: `c46ad68e18973dbdbde1c1de2f37e0711e92d1fddebd5edc2383fdf05ff94fcf`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 250 ← 「10連分のガシャが回せるジュエル・2500個をプレゼント！」

- **URL**: https://pad.gungho.jp/member/common/gacha/
  - 取得日時: 2026-12-10T18:20:16+09:00 / HTTP 200 / 4,106 bytes
  - 保存: `raw/gacha_b/pad_gacha_caution.html`  SHA256: `ed107284a9836eb24fedfa1781b2234248df709c23e69eb2785bfcdf6f84cfc4`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://apps.apple.com/jp/app/%E3%83%91%E3%82%BA%E3%83%AB-%E3%83%89%E3%83%A9%E3%82%B4%E3%83%B3%E3%82%BA/id493470467
  - 取得日時: 2026-12-10T18:20:24+09:00 / HTTP 200 / 910,843 bytes
  - 保存: `raw/gacha_b/pad_appstore.html`  SHA256: `cff901d5ff04f0b93c39a350a59dd1734ff4bd301fb3e1f809a0cfb2a270a4ec`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 5000 ← 「魔法石 85個 ¥5,000」
    - `pack_currency_amount` = 85 ← 「魔法石 85個 ¥5,000」

- **URL**: https://pad.gungho.jp/member/raregacha/godfes/2604/
  - 取得日時: 2026-12-10T18:20:36+09:00 / HTTP 200 / 16,383 bytes
  - 保存: `raw/gacha_b/pad_godfes2604.html`  SHA256: `a408ffbdcf1f6eb914d4c5fb017e2b05802f4be14ae30f596afecc58b3aa0fde`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 5 ← 「魔法石5個で1回まわすことができる「ゴッドフェス」が開催！」

- **URL**: https://app-ptcgp.pokemon-support.com/hc/ja
  - 取得日時: 2026-12-10T18:20:49+09:00 / HTTP 200 / 96,057 bytes
  - 保存: `raw/gacha_b/pokepoke_support.html`  SHA256: `30c318658706a544828546b95356128c1db191e0531378912716417339af13a1`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://app-ptcgp.pokemon-support.com/hc/ja/articles/39080370063001-%E3%83%91%E3%83%83%E3%82%AF%E9%96%8B%E5%B0%81%E3%83%9D%E3%82%A4%E3%83%B3%E3%83%88%E3%81%AF-%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E6%8B%A1%E5%BC%B5%E3%83%91%E3%83%83%E3%82%AF%E3%81%A7%E5%85%B1%E9%80%9A%E3%81%A7%E3%81%99%E3%81%8B
  - 取得日時: 2026-12-10T18:21:02+09:00 / HTTP 200 / 26,033 bytes
  - 保存: `raw/gacha_b/pokepoke_support_points.html`  SHA256: `95ddb36c44457e6c57cc062000c60ab25a3b6ce009ddd8c56d5907381eac4a8f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://apps.apple.com/jp/app/pok%C3%A9mon-tcg-pocket/id6479970832
  - 取得日時: 2026-12-10T18:21:16+09:00 / HTTP 200 / 1,099,758 bytes
  - 保存: `raw/gacha_b/pokepoke_appstore.html`  SHA256: `776ab597ad65d3893c73ab1297847017c236917ee21c55f8c77b6526ec462e8e`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 14000 ← 「ポケゴールド(有償)×500 ¥14,000」
    - `pack_currency_amount` = 500 ← 「ポケゴールド(有償)×500 ¥14,000」

- **URL**: https://app-ptcgp.pokemon-support.com/hc/ja/articles/39079577308441-%E3%83%9D%E3%82%B1%E3%82%B4%E3%83%BC%E3%83%AB%E3%83%89%E3%81%8C%E6%AE%8B%E3%81%A3%E3%81%A6%E3%81%84%E3%82%8B%E3%81%AE%E3%81%AB%E3%83%91%E3%83%83%E3%82%AF%E3%82%92%E9%96%8B%E5%B0%81%E3%81%99%E3%82%8B%E3%81%93%E3%81%A8%E3%81%8C%E3%81%A7%E3%81%8D%E3%81%AA%E3%81%8F%E3%81%AA%E3%82%8A%E3%81%BE%E3%81%97%E3%81%9F
  - 取得日時: 2026-12-10T18:21:21+09:00 / HTTP 200 / 27,083 bytes
  - 保存: `raw/gacha_b/pokepoke_support_gold.html`  SHA256: `6a7e0be889fcf041d3e059758a86a77407d2d2b341c46a1a6f49e38cfbefd770`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://nikke-jp.com/
  - 取得日時: 2026-12-10T18:21:28+09:00 / HTTP 200 / 89,300 bytes
  - 保存: `raw/gacha_b/nikke_home.html`  SHA256: `d8049d865b1d8b7dfd155ce46edebf8631ee1cf009e152cb7929ef9f0e35ae1d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://play.google.com/store/apps/details?id=com.proximabeta.nikke&hl=ja&gl=jp
  - 取得日時: 2026-12-10T18:21:57+09:00 / HTTP 200 / 1,297,438 bytes
  - 保存: `raw/gacha_b/nikke_googleplay.html`  SHA256: `6bda001a4d103b6caf3fbdf736e432afb204258d411d518edc432ba682f54fdd`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://apps.apple.com/jp/app/%E3%82%A2%E3%83%BC%E3%82%AF%E3%83%8A%E3%82%A4%E3%83%84/id1478990007
  - 取得日時: 2026-12-10T18:22:06+09:00 / HTTP 200 / 804,489 bytes
  - 保存: `raw/gacha_b/arknights_appstore.html`  SHA256: `7f2ea94f14b9716193b805e3e040e8e1c6f5a1b158af5e1620fb9b9a9d1152d2`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「純正源石採掘プランⅥ ¥10,000」
    - `pack_price_yen` = 10000 ← 「純正源石採掘プランⅥ ¥10,000」

- **URL**: https://www.arknights.jp/api/resource/news/detail?id=274
  - 取得日時: 2026-12-10T18:22:14+09:00 / HTTP 200 / 11,607 bytes
  - 保存: `raw/gacha_b/arknights_news274.json`  SHA256: `dd820f65c3f6377ad67fef148ab311da1fff6dcf46e5b9546c99e632ac99042d`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_currency_amount` = 84 ← 「純正源石採掘プランⅥ：純正源石250個（有償分84個＋無償分166個）」
    - `pack_currency_amount` = 84 ← 「純正源石採掘プランⅥ：純正源石250個（有償分84個＋無償分166個）」

- **URL**: https://apps.apple.com/jp/app/id1489932710
  - 取得日時: 2026-12-10T18:22:19+09:00 / HTTP 200 / 961,910 bytes
  - 保存: `raw/gacha_b/pjsekai_appstore.html`  SHA256: `cbfc527a3a605f84582fa1a6f98fc72864de838a6980b03a86bc5ab19165da8f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://apps.apple.com/jp/app/%E3%83%A2%E3%83%B3%E3%82%B9%E3%82%BF%E3%83%BC%E3%82%B9%E3%83%88%E3%83%A9%E3%82%A4%E3%82%AF/id658511662
  - 取得日時: 2026-12-10T18:22:29+09:00 / HTTP 200 / 798,104 bytes
  - 保存: `raw/gacha_b/monster_appstore.html`  SHA256: `135752c886e9ee3b2725f6348948dfe34b15c20c03fa588770883845f821b2d4`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://support.monster-strike.com/hc/ja/articles/40959199772057-%E3%83%8E%E3%83%BC%E3%83%9E%E3%83%AB%E3%82%AF%E3%82%A8%E3%82%B9%E3%83%88%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6
  - 取得日時: 2026-12-10T18:22:41+09:00 / HTTP 200 / 20,397 bytes
  - 保存: `raw/gacha_b/monster_support_orb.html`  SHA256: `08c10258f9395ed02a52d831c62c7f3f10f7357087655cd5c7ca7edeb33bda66`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `currency_per_pull` = 5 ← 「合計でオーブを180個（ガチャ36連分）獲得することができます」

- **URL**: https://nikke-jp.com/newsdetail.html?content_id=4a0d890ca6701a4a05aa58aa0c8356d329e4
  - 取得日時: 2026-12-10T18:22:58+09:00 / HTTP 200 / 27,577 bytes
  - 保存: `raw/gacha_b/nikke_newsdetail_test.html`  SHA256: `adf3eb30b2ba436dbc8afd01ff4c4ee4d41fae86f5bbb6019a55b5677915db26`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://prtimes.jp/main/html/rd/p/000000150.000145037.html
  - 取得日時: 2026-12-10T18:23:25+09:00 / HTTP 200 / 279,488 bytes
  - 保存: `raw/gacha_b/nikke_prtimes150.html`  SHA256: `22f650512b444f97169eed5481d9f3c1e6e34fe9afa211805c8c47a8ff81f303`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://apps.apple.com/jp/app/id1585915174?mt=8
  - 取得日時: 2026-12-10T18:23:31+09:00 / HTTP 200 / 997,603 bytes
  - 保存: `raw/gacha_b/nikke_appstore2.html`  SHA256: `7e7f414991472f4659eeeefd7a740fe1f3669e16a60aab879b0fc966e552d23c`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://dbz-dokkan.bn-ent.net/
  - 取得日時: 2026-12-10T18:23:40+09:00 / HTTP 200 / 22,297 bytes
  - 保存: `raw/gacha_b/dokkan_home.html`  SHA256: `4e79488dc86d390214f776841c2c43e48aeab5d0086aa416c93f9c20667c8253`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://support.monster-strike.com/hc/ja/articles/38309292618649--%E6%9C%88%E3%82%A4%E3%83%81%E3%81%8A%E5%BE%97%E3%82%AA%E3%83%BC%E3%83%96-%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6
  - 取得日時: 2026-12-10T18:23:53+09:00 / HTTP 200 / 11,248 bytes
  - 保存: `raw/gacha_b/monster_support_monthly.html`  SHA256: `65e75052e02aa62c0586d109fced49091e50d1ef439e37bf2bfe037a0d1f6a64`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `pack_price_yen` = 10000 ← 「アプリ内（10,000円で180個）」
    - `pack_currency_amount` = 180 ← 「アプリ内（10,000円で180個）」

- **URL**: https://prtimes.jp/main/html/rd/p/000007618.000005397.html
  - 取得日時: 2026-12-10T18:24:01+09:00 / HTTP 200 / 266,606 bytes
  - 保存: `raw/gacha_b/pjsekai_prtimes7618.html`  SHA256: `e1342baaea1553aa4b2d462a3d017227193ae58923205b0b8f677cd3c5db459f`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## JRA（中央競馬）（worker: `jra`）

- **URL**: https://www.jra.go.jp/kouza/baken/index.html
  - 取得日時: 2026-12-10T18:12:36+09:00 / HTTP 200 / 72,694 bytes
  - 保存: `raw/jra/baken_index.html`  SHA256: `b43217185fb93b51bd1013ae6735e9c84cbafb2343bc95cdcc71007da5370161`（再計算: 一致）
  - 検証済み抜粋（9件）:
    - `payout_rate` = 0.8 ← 「| 単勝 | 複勝 | 枠連 | 馬連 | ワイド | 馬単 | 3連複 | 3連単 | WIN5 | 設定払戻率 | 80.00％」
    - `payout_rate` = 0.8 ← 「| 複勝 | 枠連 | 馬連 | ワイド | 馬単 | 3連複 | 3連単 | WIN5 | 設定払戻率 | 80.00％ | 80.00％」
    - `payout_rate` = 0.775 ← 「| 枠連 | 馬連 | ワイド | 馬単 | 3連複 | 3連単 | WIN5 | 設定払戻率 | 80.00％ | 80.00％ | 77.50％」
    - `payout_rate` = 0.775 ← 「| 馬連 | ワイド | 馬単 | 3連複 | 3連単 | WIN5 | 設定払戻率 | 80.00％ | 80.00％ | 77.50％ | 77.50％」
    - `payout_rate` = 0.775 ← 「| ワイド | 馬単 | 3連複 | 3連単 | WIN5 | 設定払戻率 | 80.00％ | 80.00％ | 77.50％ | 77.50％ | 77.50％」
    - `payout_rate` = 0.75 ← 「| 馬単 | 3連複 | 3連単 | WIN5 | 設定払戻率 | 80.00％ | 80.00％ | 77.50％ | 77.50％ | 77.50％ | 75.00％」
    - `payout_rate` = 0.75 ← 「| 3連複 | 3連単 | WIN5 | 設定払戻率 | 80.00％ | 80.00％ | 77.50％ | 77.50％ | 77.50％ | 75.00％ | 75.00％」
    - `payout_rate` = 0.725 ← 「| 3連単 | WIN5 | 設定払戻率 | 80.00％ | 80.00％ | 77.50％ | 77.50％ | 77.50％ | 75.00％ | 75.00％ | 72.50％」
    - `payout_rate` = 0.7 ← 「| WIN5 | 設定払戻率 | 80.00％ | 80.00％ | 77.50％ | 77.50％ | 77.50％ | 75.00％ | 75.00％ | 72.50％ | 70.00％」

- **URL**: https://www.jra.go.jp/kouza/win5/
  - 取得日時: 2026-12-10T18:12:50+09:00 / HTTP 200 / 62,223 bytes
  - 保存: `raw/jra/win5_top.html`  SHA256: `7c73488e9e4fae3dd8488048d4b1e8557dcf26c21d1afcda92cb87ccdcefbb19`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.jra.go.jp/kouza/win5/basic/
  - 取得日時: 2026-12-10T18:12:50+09:00 / HTTP 200 / 64,983 bytes
  - 保存: `raw/jra/win5_basic.html`  SHA256: `843c88564d7a864c3251489e51aa4eb7596f8a744e4b01774333faef4532e287`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `win5_races` = 5 ← 「JRAが指定する5つのレースそれぞれで1着になると思う馬を選び、5レース全ての1着馬を当てる馬券です。」

- **URL**: https://www.jra.go.jp/kouza/beginner/baken/
  - 取得日時: 2026-12-10T18:12:51+09:00 / HTTP 200 / 75,437 bytes
  - 保存: `raw/jra/beginner_baken.html`  SHA256: `9c1b298d2484c1750dc51ad4d620d00d498d9d6438311205cbe4d9f73fcc62a4`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://hondanokeiba.com/jra/stats/ninki?year=2025
  - 取得日時: 2026-12-10T18:13:07+09:00 / HTTP 200 / 37,975 bytes
  - 保存: `raw/jra/honda_ninki_2025.html`  SHA256: `11a1f4dccc21a4bc286d60affcc9af4b995df62ae2dda184ca79baee318b53de`（再計算: 一致）
  - 検証済み抜粋（54件）:
    - `win_rate` = 0.329 ← 「| 1 | 3,455 | 1,138 | 32.9%」
    - `place_rate` = 0.649 ← 「| 1 | 3,455 | 1,138 | 32.9% | 52.4% | 64.9%」
    - `tansho_return_rate` = 0.776 ← 「| 1 | 3,455 | 1,138 | 32.9% | 52.4% | 64.9% | 77.6%」
    - `win_rate` = 0.212 ← 「| 2 | 3,455 | 731 | 21.2%」
    - `place_rate` = 0.531 ← 「| 2 | 3,455 | 731 | 21.2% | 39.7% | 53.1%」
    - `tansho_return_rate` = 0.854 ← 「| 2 | 3,455 | 731 | 21.2% | 39.7% | 53.1% | 85.4%」
    - `win_rate` = 0.131 ← 「| 3 | 3,455 | 451 | 13.1%」
    - `place_rate` = 0.409 ← 「| 3 | 3,455 | 451 | 13.1% | 27.5% | 40.9%」
    - `tansho_return_rate` = 0.766 ← 「| 3 | 3,455 | 451 | 13.1% | 27.5% | 40.9% | 76.6%」
    - `win_rate` = 0.081 ← 「| 4 | 3,455 | 279 | 8.1%」
    - `place_rate` = 0.336 ← 「| 4 | 3,455 | 279 | 8.1% | 20.0% | 33.6%」
    - `tansho_return_rate` = 0.654 ← 「| 4 | 3,455 | 279 | 8.1% | 20.0% | 33.6% | 65.4%」
    - …ほか 42 件（data/verified/jra.json 参照）

- **URL**: https://www.jra.go.jp/datafile/seiseki/g1/yasuda/result/yasuda2025.html
  - 取得日時: 2026-12-10T18:13:29+09:00 / HTTP 200 / 83,634 bytes
  - 保存: `raw/jra/yasuda2025.html`  SHA256: `69c00c0ef3b16e054d408e92bf2459442cf77c56429d795c0000a9d6cbf441cb`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `max_runners` = 18 ← 「フルゲート18頭の戦いとなった安田記念（GⅠ）では」

- **URL**: https://www.jra.go.jp/faq/pop03/1_17.html
  - 取得日時: 2026-12-10T18:13:30+09:00 / HTTP 200 / 59,754 bytes
  - 保存: `raw/jra/faq_payout.html`  SHA256: `44bc83aeb9c151352a279bd3b9490b647a02a8ce10246878d77657eae71fbd53`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

## 宝くじ（worker: `lottery`）

- **URL**: https://www.takarakuji-official.jp/about/proceeds/top.html
  - 取得日時: 2026-12-10T18:12:32+09:00 / HTTP 200 / 212 bytes
  - 保存: `raw/lottery/proceeds.html`  SHA256: `d02032286070b4dd9d8fbd985a7bdca8af8edf52b89ff177db3bfcb2c8a9c43d`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://laws.e-gov.go.jp/law/323AC0000000144
  - 取得日時: 2026-12-10T18:12:42+09:00 / HTTP 200 / 800 bytes
  - 保存: `raw/lottery/law.html`  SHA256: `d984761fd993755a45405911992cb80826830d21b38ade13fe8216a12910dad7`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.takarakuji-official.jp/schedule/kanto.html
  - 取得日時: 2026-12-10T18:12:51+09:00 / HTTP 200 / 948 bytes
  - 保存: `raw/lottery/schedule_kanto.html`  SHA256: `bb2c819ae56ca8dcc815e5ae31f121839b961a6003865c08a09ab14123f3b276`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.takarakuji-official.jp/brand/suji/lineup-loto7/
  - 取得日時: 2026-12-10T18:12:51+09:00 / HTTP 200 / 951 bytes
  - 保存: `raw/lottery/loto7.html`  SHA256: `5ee1f60b8d6552ee2cf5e5dfa2f98c69a44671003803ce0cd1d2f66503c5a8cf`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: http://www.takarakuji-official.jp/schedule/kanto.html
  - 取得日時: 2026-12-10T18:12:59+09:00 / HTTP 200 / 952 bytes
  - 保存: `raw/lottery/schedule_kanto_http.html`  SHA256: `6c73b00158b0cf26594530f99d74d73298affb1601aa37f9e2bd76852bd11e97`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.soumu.go.jp/main_content/000781378.pdf
  - 取得日時: 2026-12-10T18:13:00+09:00 / HTTP 200 / 1,393,159 bytes
  - 保存: `pdfs/lottery/soumu_outline.pdf`  SHA256: `308abcef7bee0acaec2195c5508b6056b68febf5b3d4bf0e82dab11e19ff11b5`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `payout_share` = 0.47 ← 「3,839億円（47.0％）」
    - `legal_payout_cap` = 0.5 ← 「当せん金 発売総額の５割以下 当せん金付証票法第５条」
    - `max_prize_multiple` = 500000 ← 「１枚あたり単価の50万倍以下」
    - `max_prize_multiple_designated` = 2500000 ← 「① 総務大臣が指定する当せん金付証票 → 250万倍以下」

- **URL**: https://www.smbc.co.jp/kojin/takarakuji/beginner/index01.html
  - 取得日時: 2026-12-10T18:13:13+09:00 / HTTP 200 / 70,178 bytes
  - 保存: `raw/lottery/smbc_beginner.html`  SHA256: `21a57765e74be8aa3a819051ead19f78ad4a6a12d32c863803be68d79125ea26`（再計算: 一致）
  - 検証済み抜粋（48件）:
    - `prob` = 9.713007815474609e-08 ← 「| 1/10,295,472」
    - `theoretical_prize_yen` = 700000000 ← 「| 7億円」
    - `prob` = 1.359821094166445e-06 ← 「| 14/10,295,472」
    - `theoretical_prize_yen` = 6000000 ← 「| 約600万円」
    - `prob` = 1.9037495318330233e-05 ← 「| 196/10,295,472」
    - `theoretical_prize_yen` = 500000 ← 「| 50万円」
    - `prob` = 0.0008872832639436055 ← 「| 9,135/10,295,472」
    - `theoretical_prize_yen` = 6500 ← 「| 6,500円」
    - `prob` = 0.01380218410578942 ← 「| 142,100/10,295,472」
    - `theoretical_prize_yen` = 1400 ← 「| 1,400円」
    - `prob` = 0.023558900456433662 ← 「| 242,550/10,295,472」
    - `theoretical_prize_yen` = 1000 ← 「| 1,000円」
    - …ほか 36 件（data/verified/lottery.json 参照）

- **URL**: https://www.smbc.co.jp/kojin/takarakuji/numbers/numbers3.html
  - 取得日時: 2026-12-10T18:13:14+09:00 / HTTP 200 / 14,569 bytes
  - 保存: `raw/lottery/smbc_numbers3.html`  SHA256: `d2280b5a2ab33bf8904c59e2b0e7ff7b9e20ac52198228e024ad89b547861a3b`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `ticket_price_yen` = 200 ← 「1口あたり200円で、最高10口まで購入することができます。」

- **URL**: https://www.pref.fukuoka.lg.jp/contents/nenmatsu-2026.html
  - 取得日時: 2026-12-10T18:13:27+09:00 / HTTP 200 / 71,668 bytes
  - 保存: `raw/lottery/fukuoka_jumbo2026.html`  SHA256: `79fa575ebdda7be28efa784409b6d27053d07eb6dcad6a29eb4714e9043d71bc`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `ticket_price_yen` = 300 ← 「「年末ジャンボ宝くじ」及び「年末ジャンボミニ」はいずれも価格は１枚３００円で、発売期間は１１月２４日火曜日から１２月２５金曜日までとなっています。」
    - `ticket_price_yen` = 300 ← 「「年末ジャンボ宝くじ」及び「年末ジャンボミニ」はいずれも価格は１枚３００円で、発売期間は１１月２４日火曜日から１２月２５金曜日までとなっています。」

- **URL**: http://www.pref.kagoshima.jp/ab05/nennmatu2026.html
  - 取得日時: 2026-12-10T18:13:31+09:00 / HTTP 200 / 23,220 bytes
  - 保存: `raw/lottery/kagoshima_jumbo2026.html`  SHA256: `eee39290e193830a19e5e450080327e4423e74111f149e1fe2d71b737f1fa466`（再計算: 一致）
  - 検証済み抜粋（38件）:
    - `tickets_per_unit` = 20000000 ← 「年末ジャンボ宝くじ（発売総額：1380億円・23ユニットの場合（1ユニット2,000万枚））」
    - `units` = 23 ← 「年末ジャンボ宝くじ（発売総額：1380億円・23ユニットの場合（1ユニット2,000万枚））」
    - `total_sale_amount_yen` = 138000000000 ← 「年末ジャンボ宝くじ（発売総額：1380億円・23ユニットの場合（1ユニット2,000万枚））」
    - `prize_yen` = 700000000 ← 「| 700,000,000円（23本）」
    - `count_per_unit` = 1 ← 「| 700,000,000円（23本）」
    - `prize_yen` = 150000000 ← 「| 150,000,000円（46本）」
    - `count_per_unit` = 2 ← 「| 150,000,000円（46本）」
    - `prize_yen` = 100000 ← 「| 100,000円（4,577本）」
    - `count_per_unit` = 199 ← 「| 100,000円（4,577本）」
    - `prize_yen` = 100000000 ← 「| 100,000,000円（23本）」
    - `count_per_unit` = 1 ← 「| 100,000,000円（23本）」
    - `prize_yen` = 10000000 ← 「| 10,000,000円（46本）」
    - …ほか 26 件（data/verified/lottery.json 参照）

- **URL**: https://www.smbc.co.jp/kojin/takarakuji/loto/loto7.html
  - 取得日時: 2026-12-10T18:14:11+09:00 / HTTP 200 / 11,810 bytes
  - 保存: `raw/lottery/smbc_loto7.html`  SHA256: `cb96c0c2df329f822f5aa822f7ab5c409398d14007926379bdea83219f4521a1`（再計算: 一致）
  - 検証済み抜粋（3件）:
    - `ticket_price_yen` = 300 ← 「１口あたり300円で、最高10口まで購入できます。」
    - `carryover_max_prize_yen` = 1200000000 ← 「1等の当せん金は、最高7億円※（理論値）です。キャリーオーバーが発生した場合、1等の当せん金は最高12億円です。」
    - `theoretical_max_prize_yen` = 700000000 ← 「1等の当せん金は、最高7億円※（理論値）です。キャリーオーバーが発生した場合、1等の当せん金は最高12億円です。」

- **URL**: https://www.smbc.co.jp/kojin/takarakuji/loto/loto6.html
  - 取得日時: 2026-12-10T18:14:12+09:00 / HTTP 200 / 12,126 bytes
  - 保存: `raw/lottery/smbc_loto6.html`  SHA256: `87fafc3f8fa9417069bbfc9bb701880a2a3f47dce21eaadd4e269877e928d701`（再計算: 一致）
  - 検証済み抜粋（3件）:
    - `ticket_price_yen` = 200 ← 「1口あたり200円で、最高10口まで購入できます。」
    - `carryover_max_prize_yen` = 600000000 ← 「1等の当せん金は、最高2億円（理論値※1）。キャリーオーバーが発生した場合、1等の当せん金は最高6億円※2です。」
    - `theoretical_max_prize_yen` = 200000000 ← 「1等の当せん金は、最高2億円（理論値※1）。キャリーオーバーが発生した場合、1等の当せん金は最高6億円※2です。」

- **URL**: https://www.smbc.co.jp/kojin/takarakuji/loto/miniloto.html
  - 取得日時: 2026-12-10T18:14:13+09:00 / HTTP 200 / 11,701 bytes
  - 保存: `raw/lottery/smbc_miniloto.html`  SHA256: `52b09b0f2e1df8c359e114ad2cca45ea929bca2bbafae90371eb457fece81d5f`（再計算: 一致）
  - 検証済み抜粋（2件）:
    - `ticket_price_yen` = 200 ← 「1口あたり200円で、最高10口まで購入できます。」
    - `theoretical_max_prize_yen` = 10000000 ← 「1等当せん金は、約1,000万円*、2等約15万円*、3等1万円*、4等1,000円*です。（*理論値）」

- **URL**: https://www.smbc.co.jp/kojin/takarakuji/numbers/numbers4.html
  - 取得日時: 2026-12-10T18:14:15+09:00 / HTTP 200 / 14,244 bytes
  - 保存: `raw/lottery/smbc_numbers4.html`  SHA256: `e65bf1bd48dcbf4164cedf72dc47840bea67c63cfd72b7ac8d5838f0d4c11069`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `ticket_price_yen` = 200 ← 「1口あたり200円で、最高10口まで購入することができます。」

## 公営競技・スポーツくじ（worker: `public`）

- **URL**: https://www.boatrace.jp/owpc/pc/extra/enjoy/guide/jiten/26/y_213.html
  - 取得日時: 2026-12-10T18:13:39+09:00 / HTTP 200 / 26,373 bytes
  - 保存: `raw/public/boatrace_haraimodoshi.html`  SHA256: `8e356c29a587defd35fa4594caa6bc884b82495b0340d796e97b74005b7e0854`（再計算: 一致）
  - 検証済み抜粋（7件）:
    - `payout_rate` = 0.75 ← 「売上金（返還金を除く）の額の100分の75（正式には100分の75以上で施行者の定める率）に相当する金額を的中者に按分して払戻金とする」
    - `payout_rate` = 0.75 ← 「売上金（返還金を除く）の額の100分の75（正式には100分の75以上で施行者の定める率）に相当する金額を的中者に按分して払戻金とする」
    - `payout_rate` = 0.75 ← 「売上金（返還金を除く）の額の100分の75（正式には100分の75以上で施行者の定める率）に相当する金額を的中者に按分して払戻金とする」
    - `payout_rate` = 0.75 ← 「売上金（返還金を除く）の額の100分の75（正式には100分の75以上で施行者の定める率）に相当する金額を的中者に按分して払戻金とする」
    - `payout_rate` = 0.75 ← 「売上金（返還金を除く）の額の100分の75（正式には100分の75以上で施行者の定める率）に相当する金額を的中者に按分して払戻金とする」
    - `payout_rate` = 0.75 ← 「売上金（返還金を除く）の額の100分の75（正式には100分の75以上で施行者の定める率）に相当する金額を的中者に按分して払戻金とする」
    - `payout_rate` = 0.75 ← 「売上金（返還金を除く）の額の100分の75（正式には100分の75以上で施行者の定める率）に相当する金額を的中者に按分して払戻金とする」

- **URL**: https://www.boatrace.jp/owpc/pc/extra/enjoy/guide/faq/buy_ticket/f_05_05.html
  - 取得日時: 2026-12-10T18:13:56+09:00 / HTTP 200 / 26,811 bytes
  - 保存: `raw/public/boatrace_ticket_types.html`  SHA256: `7c32a9665d36ae90a9ae2da9d6ca7fb5dc443e8ba86a9f4fa527e7fde05c2bda`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `bet_type_count` = 7 ← 「舟券には「単勝、複勝、2連単、2連複、3連単、3連複、拡連複」の7つの種類があり」

- **URL**: https://boatrace.jp/owsp/sp/extra/enjoy/guide/level1/l1_01_01_01.html
  - 取得日時: 2026-12-10T18:14:05+09:00 / HTTP 200 / 18,805 bytes
  - 保存: `raw/public/boatrace_level1_6boats.html`  SHA256: `3ea928c51db11174396948e6cdc109694d02c3d840a79c7fe3f1c1264179519f`（再計算: 一致）
  - 検証済み抜粋（8件）:
    - `runners` = 6 ← 「ボートレースは6艇で競われる競技で、それぞれのボートには番号（艇番）と色が決められている」
    - `uniform_prob` = 0.16666666666666666 ← 「単勝＝1／6、複勝＝1／3、2連複＝1／15、2連単＝1／30、」
    - `uniform_prob` = 0.3333333333333333 ← 「単勝＝1／6、複勝＝1／3、2連複＝1／15、2連単＝1／30、」
    - `uniform_prob` = 0.03333333333333333 ← 「単勝＝1／6、複勝＝1／3、2連複＝1／15、2連単＝1／30、」
    - `uniform_prob` = 0.06666666666666667 ← 「単勝＝1／6、複勝＝1／3、2連複＝1／15、2連単＝1／30、」
    - `uniform_prob` = 0.008333333333333333 ← 「3連複＝1／20、3連単＝1／120、拡連複＝3／15」
    - `uniform_prob` = 0.05 ← 「3連複＝1／20、3連単＝1／120、拡連複＝3／15」
    - `uniform_prob` = 0.2 ← 「3連複＝1／20、3連単＝1／120、拡連複＝3／15」

- **URL**: https://keirin.jp/pc/static/beginner/basics/wager-types.html
  - 取得日時: 2026-12-10T18:14:21+09:00 / HTTP 200 / 12,481 bytes
  - 保存: `raw/public/keirin_wager_types.html`  SHA256: `484975e28cb9edbdb0e8d512b50c8620240e97657766d9fe911e9e7d99c95c7d`（再計算: 一致）
  - 検証済み抜粋（9件）:
    - `runners_max` = 9 ← 「確率は9車立ての場合です。」
    - `bet_type_count` = 7 ← 「競輪の賭式は全部で7種類あります。」
    - `uniform_prob` = 0.001984126984126984 ← 「賭け方： - - 確率：1/504」
    - `uniform_prob` = 0.011904761904761904 ← 「賭け方： - - ※順不同 確率：1/84」
    - `uniform_prob` = 0.013888888888888888 ← 「賭け方： - 確率：1/72」
    - `uniform_prob` = 0.027777777777777776 ← 「賭け方： - ※順不同 確率：1/36」
    - `uniform_prob` = 0.030303030303030304 ← 「賭け方： - 確率：1/33」
    - `uniform_prob` = 0.05555555555555555 ← 「賭け方： - ※順不同 確率：1/18」
    - `uniform_prob` = 0.08333333333333333 ← 「賭け方： - 、 - 、 - 確率：3/36」

- **URL**: https://keirin.jp/pc/static/beginner/ways-to-bet/dokanto.html
  - 取得日時: 2026-12-10T18:14:22+09:00 / HTTP 200 / 20,540 bytes
  - 保存: `raw/public/keirin_dokanto.html`  SHA256: `b025118f635ee8dbfc83ac5667d227a2df8e10419f95e0ebb4dcec3a6c64b433`（再計算: 一致）
  - 検証済み抜粋（8件）:
    - `ticket_price_yen` = 200 ← 「1ベット（1口）200円で、払戻金額は最大12億円！」
    - `payout_rate` = 0.75 ← 「発売金額の75%配分」
    - `first_prize_prob` = 2.0907515812876897e-07 ← 「「Dokanto! 7」の的中確率は9車立で1/4,782,969、7車立で1/823,543。同様のサービス比較で高い的中確率となっております。」
    - `first_prize_max_yen` = 1200000000 ← 「1ベット（1口）200円で、払戻金額は最大12億円！」
    - `ticket_price_yen` = 200 ← 「1ベット（1口）200円で、払戻金額は最大12億円！」
    - `payout_rate` = 0.75 ← 「発売金額の75%配分」
    - `first_prize_prob` = 5.953741807651273e-07 ← 「「Dokanto! 4 two」の的中確率は9車立で1/1,679,616、7車立で1/194,481。同様のサービス比較で高い的中確率となっております。」
    - `first_prize_max_yen` = 1200000000 ← 「1ベット（1口）200円で、払戻金額は最大12億円！」

- **URL**: https://keirin.jp/pc/dfw/portal/guest/guide/question/keirinjo_wide.html
  - 取得日時: 2026-12-10T18:14:30+09:00 / HTTP 200 / 5,700 bytes
  - 保存: `raw/public/keirin_wide_calc.html`  SHA256: `cba58112430bed52ab167b31953889ef06e9c7c2cbb1ee371f4f2aa64e79afce`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.keirin-autorace.or.jp/documents/www/regulation/keirin/kisoku.pdf
  - 取得日時: 2026-12-10T18:14:34+09:00 / HTTP 200 / 660,893 bytes
  - 保存: `pdfs/public/keirin_kisoku.pdf`  SHA256: `2d3bf4277fbf2941e7ae804c9d9447efe483ca22c914231b26ac648f9d736bfd`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.city.hiroshima.lg.jp/tourism-culture/sports/1026899/1017431.html
  - 取得日時: 2026-12-10T18:15:13+09:00 / HTTP 200 / 46,454 bytes
  - 保存: `raw/public/keirin_hiroshima_mechanism.html`  SHA256: `5b3e06bbc564cdbab33737a119dee04c12ebfa2cec0987d5ebdd90271c8f4df4`（再計算: 一致）
  - 検証済み抜粋（7件）:
    - `payout_rate` = 0.75 ← 「75%は的中車券に対する払戻金となり、残りの25％が施行者の粗収入となります」
    - `payout_rate` = 0.75 ← 「75%は的中車券に対する払戻金となり、残りの25％が施行者の粗収入となります」
    - `payout_rate` = 0.75 ← 「75%は的中車券に対する払戻金となり、残りの25％が施行者の粗収入となります」
    - `payout_rate` = 0.75 ← 「75%は的中車券に対する払戻金となり、残りの25％が施行者の粗収入となります」
    - `payout_rate` = 0.75 ← 「75%は的中車券に対する払戻金となり、残りの25％が施行者の粗収入となります」
    - `payout_rate` = 0.75 ← 「75%は的中車券に対する払戻金となり、残りの25％が施行者の粗収入となります」
    - `payout_rate` = 0.75 ← 「75%は的中車券に対する払戻金となり、残りの25％が施行者の粗収入となります」

- **URL**: https://sp.atrc.jp/column/top/group_id/238/column_id/334
  - 取得日時: 2026-12-10T18:15:26+09:00 / HTTP 200 / 5,641 bytes
  - 保存: `raw/public/autorace_column334.html`  SHA256: `bd52416dee56a625f11393a303d7c4d50d8171d510d81bc5848159f21ba306a9`（再計算: 一致）
  - 検証済み抜粋（12件）:
    - `payout_rate` = 0.7 ← 「売上金の70%が払い戻しに充てられ、残りは開催経費や主催者である自治体の収入や補助事業の財源として公共のために役立てられる」
    - `payout_rate` = 0.7 ← 「売上金の70%が払い戻しに充てられ、残りは開催経費や主催者である自治体の収入や補助事業の財源として公共のために役立てられる」
    - `payout_rate` = 0.7 ← 「売上金の70%が払い戻しに充てられ、残りは開催経費や主催者である自治体の収入や補助事業の財源として公共のために役立てられる」
    - `combinations` = 56 ← 「1着と2着の選手の車（枠）番号を、順位どおり当てる （56通り）」
    - `payout_rate` = 0.7 ← 「売上金の70%が払い戻しに充てられ、残りは開催経費や主催者である自治体の収入や補助事業の財源として公共のために役立てられる」
    - `combinations` = 28 ← 「1着と2着の選手の車（枠）番号を、順位に関らず当てる車券（28通り）」
    - `payout_rate` = 0.7 ← 「売上金の70%が払い戻しに充てられ、残りは開催経費や主催者である自治体の収入や補助事業の財源として公共のために役立てられる」
    - `combinations` = 336 ← 「1着と2着、3着の選手の車（枠）番号を順番どおりに当てる車券（336通り）」
    - `payout_rate` = 0.7 ← 「売上金の70%が払い戻しに充てられ、残りは開催経費や主催者である自治体の収入や補助事業の財源として公共のために役立てられる」
    - `combinations` = 56 ← 「1着と2着、3着の選手の車（枠）番号を順位に関わらず当てる車券（56通り）」
    - `payout_rate` = 0.7 ← 「売上金の70%が払い戻しに充てられ、残りは開催経費や主催者である自治体の収入や補助事業の財源として公共のために役立てられる」
    - `combinations` = 28 ← 「1着～3着内に入着した2車を着順に関わらず当てる車券（28通り）」

- **URL**: https://autorace.jp/autorace_guide/index.php
  - 取得日時: 2026-12-10T18:15:27+09:00 / HTTP 200 / 20,293 bytes
  - 保存: `raw/public/autorace_guide_index.html`  SHA256: `4c97d6a87b54c4ba8bcddd2b0369b91a2cc79d697f492a41312cf656305bf7e2`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `runners_max` = 8 ← 「オートレースは、１周500ｍの走路を通常8車が6周回して順位を競い合います」

- **URL**: https://autorace.jp/news/2026/04/09/037994/
  - 取得日時: 2026-12-10T18:15:28+09:00 / HTTP 200 / 25,170 bytes
  - 保存: `raw/public/autorace_grade7_2026.html`  SHA256: `f96b98d73cbb87f1c8297df33437da1ce2254a4c5d11cd263b7ec6de68550f71`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `payout_rate_grade7` = 0.8 ← 「全てのグレードレース（SG･特別GI･GI･GII）の第7Rにおいて、2連勝単式の払戻率が80%となる｢グレードレース7｣を2026年度も引き続き実施いたします！」

- **URL**: https://www.toto-dream.com/big/about/index.html
  - 取得日時: 2026-12-10T18:15:46+09:00 / HTTP 200 / 70,370 bytes
  - 保存: `raw/public/toto_big_lineup.html`  SHA256: `0771912dbad95d09bde05c1f6da16bb43137daf44c49d189550f570a580b160b`（再計算: 一致）
  - 検証済み抜粋（10件）:
    - `payout_rate` = 0.5 ← 「当せん金(売上金額の50％)配分割合」
    - `payout_rate` = 0.5 ← 「当せん金(売上金額の50％)配分割合」
    - `ticket_price_yen` = 100 ← 「1口 100円」
    - `payout_rate` = 0.5 ← 「当せん金(売上金額の50％)配分割合」
    - `ticket_price_yen` = 200 ← 「1口 200円」
    - `payout_rate` = 0.5 ← 「当せん金(売上金額の50％)配分割合」
    - `first_prize_theoretical_yen` = 10000000 ← 「1等 約1,000万円※4」
    - `ticket_price_yen` = 200 ← 「1口 200円」
    - `payout_rate` = 0.5 ← 「当せん金(売上金額の50％)配分割合」
    - `first_prize_theoretical_yen` = 1000000 ← 「1等 約100万円※4」

- **URL**: https://www.toto-dream.com/toto/about/index.html
  - 取得日時: 2026-12-10T18:15:46+09:00 / HTTP 200 / 59,882 bytes
  - 保存: `raw/public/toto_toto_lineup.html`  SHA256: `518fdba92d1083a965032722833ef5579da074f71cbf2566eb90442e6c54bd82`（再計算: 一致）
  - 検証済み抜粋（8件）:
    - `payout_rate` = 0.5 ← 「当せん金(売上金額の50％)配分割合」
    - `first_prize_prob` = 6.272254743863069e-07 ← 「1等…･1/1,594,323」
    - `ticket_price_yen` = 100 ← 「1口 100円」
    - `payout_rate` = 0.5 ← 「当せん金(売上金額の50％)配分割合」
    - `first_prize_theoretical_yen` = 10000 ← 「1等 約 1万円※3」
    - `ticket_price_yen` = 100 ← 「1口 100円」
    - `payout_rate` = 0.5 ← 「当せん金(売上金額の50％)配分割合」
    - `first_prize_theoretical_yen` = 100000 ← 「1等 約10万円※3」

- **URL**: https://www.jpnsport.go.jp/sportspromotion/category/toto.html
  - 取得日時: 2026-12-10T18:15:55+09:00 / HTTP 200 / 137,278 bytes
  - 保存: `raw/public/jsc_toto.html`  SHA256: `49adab30f63b42c66cf81be1421d528a4305324f34af49a1a8539afc405e1908`（再計算: 一致）
  - 検証済み抜粋（6件）:
    - `first_prize_max_yen` = 500000000 ← 「1億円（キャリーオーバー発生時は5億円）」
    - `first_prize_max_no_carryover_yen` = 100000000 ← 「1億円（キャリーオーバー発生時は5億円）」
    - `first_prize_max_yen` = 200000000 ← 「1億円（キャリーオーバー発生時は2億円）」
    - `first_prize_prob` = 0.000244140625 ← 「1等…4,096分の1」
    - `first_prize_max_yen` = 200000000 ← 「1億円（キャリーオーバー発生時は2億円）」
    - `first_prize_max_yen` = 200000000 ← 「1億円（キャリーオーバー発生時は2億円）」

- **URL**: https://www.jpnsport.go.jp/sportspromotion/category/big.html
  - 取得日時: 2026-12-10T18:15:55+09:00 / HTTP 200 / 143,342 bytes
  - 保存: `raw/public/jsc_big.html`  SHA256: `aa6a1e814133dae4d9b129ca19d4ab3c4a72d8dd277b5b33aa4cf53e1c19b71d`（再計算: 一致）
  - 検証済み抜粋（5件）:
    - `first_prize_prob` = 2.0907515812876897e-07 ← 「1等…4,782,969分の1」
    - `first_prize_prob` = 5.960464477539063e-08 ← 「1等…16,777,216分の1」
    - `first_prize_prob` = 2.0907515812876897e-07 ← 「1等…4,782,969分の1」
    - `first_prize_prob` = 5.645029269476762e-06 ← 「1等…177,147分の1」
    - `first_prize_prob` = 5.080526342529086e-05 ← 「1等…19,683分の1」

- **URL**: https://www.toto-dream.com/big/how/index.html
  - 取得日時: 2026-12-10T18:16:14+09:00 / HTTP 200 / 63,848 bytes
  - 保存: `raw/public/toto_big_how.html`  SHA256: `032da6af0c893d7ac22385443c26d89c0afad6c5cc7464ea025b4d552903e39d`（再計算: 一致）
  - 検証済み抜粋（8件）:
    - `ticket_price_yen` = 300 ← 「BIG・MEGA BIGは一口300円となります。」
    - `first_prize_max_yen` = 600000000 ← 「キャリーオーバーあり 1等最高6億円！」
    - `first_prize_max_no_carryover_yen` = 300000000 ← 「キャリーオーバーなし 1等最高3億円！」
    - `ticket_price_yen` = 300 ← 「BIG・MEGA BIGは一口300円となります。」
    - `first_prize_max_yen` = 1200000000 ← 「キャリーオーバーあり 1等最高12億円！」
    - `first_prize_max_no_carryover_yen` = 700000000 ← 「キャリーオーバーなし 1等最高7億円！」
    - `first_prize_max_yen` = 200000000 ← 「キャリーオーバーあり 1等最高2億円！」
    - `first_prize_max_no_carryover_yen` = 100000000 ← 「キャリーオーバーなし 1等最高1億円！」

- **URL**: https://www.keiba.go.jp/whatsnew/140303_whatsnew.html
  - 取得日時: 2026-12-10T18:16:26+09:00 / HTTP 200 / 6,033 bytes
  - 保存: `raw/public/chiho_payout_notice.html`  SHA256: `1ccbba836d528f9006e95e66603f878507be09691fe1112bab83746013578c61`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://www.keiba.go.jp/beginner/step2.html
  - 取得日時: 2026-12-10T18:16:27+09:00 / HTTP 200 / 29,435 bytes
  - 保存: `raw/public/chiho_beginner_step2.html`  SHA256: `3f0987b3c77a3fa5636fb06758e135a335a9c7b82e4e31e699929603485e3dbd`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `payout_rate_setting` = 各競馬場、賭式ごとに定められた払戻率 ← 「各競馬場、賭式ごとに定められた払戻率」

- **URL**: https://www.toto-dream.com/toto/buy/shop/index.html
  - 取得日時: 2026-12-10T18:17:19+09:00 / HTTP 200 / 54,093 bytes
  - 保存: `raw/public/toto_shop.html`  SHA256: `ad79831ce08ec13ee665514b345d0252b861d8cac39e63eb9b6fcd4de7ef4b83`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `ticket_price_yen` = 100 ← 「1口100円で、全試合を1通りで予想するシンプルな買い方」

- **URL**: https://store.toto-dream.com/dcs/subos/screen/ps01/spsl000/PGSPSL00001InitBig.form
  - 取得日時: 2026-12-10T18:17:20+09:00 / HTTP 200 / 83,440 bytes
  - 保存: `raw/public/toto_store_big.html`  SHA256: `26404c0553efd248e7a4750dfd91d67a3de0a7fd27c073732a411966d7573f13`（再計算: 一致）
  - （数値の根拠としては未使用：探索・参照用）

- **URL**: https://sp.toto-dream.com/toto/about/mini.html
  - 取得日時: 2026-12-10T18:17:55+09:00 / HTTP 200 / 8,658 bytes
  - 保存: `raw/public/toto_mini_sp.html`  SHA256: `9b35f4af0f489c653010508fcd34c519a8468abc0f54d5fe775f6e88f1ec4132`（再計算: 一致）
  - 検証済み抜粋（1件）:
    - `first_prize_prob` = 0.00411522633744856 ← 「当せん確率1/243※１」

- **URL**: https://www.toto-dream.com/toto/about/goal2.html
  - 取得日時: 2026-12-10T18:18:53+09:00 / HTTP 200 / 49,853 bytes
  - 保存: `raw/public/toto_goal2.html`  SHA256: `dc9d3828f3f162ffdea52d89902e058f8ee527c3ca28f10e58d7fc8465063769`（再計算: 一致）
  - 検証済み抜粋（4件）:
    - `ticket_price_yen` = 100 ← 「| 1口 100円」
    - `payout_rate` = 0.5 ← 「(販売金額の50％)」
    - `first_prize_prob` = 0.00390625 ← 「| 1等…1/256」
    - `first_prize_theoretical_yen` = 10000 ← 「| 1等 約1万円」

## 検証サマリ

| ファイル | ファクト数 | 検証済み | 不合格（不採用） |
|---|---:|---:|---:|
| jra.json | 65 | 65 | 0 |
| lottery.json | 102 | 102 | 0 |
| public_gamble.json | 98 | 98 | 0 |
| gacha_a.json | 30 | 29 | 1 |
| gacha_b.json | 22 | 19 | 3 |
| fill_hoyo.json | 8 | 8 | 0 |
| fill_fgo_ba.json | 13 | 13 | 0 |
| fill_uma_gbf.json | 9 | 9 | 0 |
| fill_sekai_gm.json | 8 | 7 | 1 |
| fill_misc.json | 12 | 12 | 0 |
| c_fgo_uma.json | 5 | 5 | 0 |
| c_gbf_sekai.json | 3 | 2 | 1 |
| c_ba_genshin.json | 3 | 2 | 1 |
| c_misc2.json | 7 | 7 | 0 |
| d_fgo.json | 3 | 3 | 0 |
| d_uma.json | 2 | 2 | 0 |
| d_ba.json | 2 | 2 | 0 |

一次資料 364 件（うち数値の根拠として引用 113 件）、SHA256 不一致 0 件（探索用ファイルの同一パス上書き 3 件は別計上・数値根拠には未使用）。

## 除外項目（推測で補完せず除外したもの）

- toto/BIG の生存シミュレーション: 1等以外の等級別配分が未取得のため、払戻率（期待値）のみ使用
- gacha gakuen_idolmaster pack_price_yen (gacha_b.json): 意味検品で不採用: 「1人1回まで」の限定パックで通常価格ではない
- gacha gakuen_idolmaster pack_currency_amount (gacha_b.json): 意味検品で不採用: 「1人1回まで」の限定パックで通常価格ではない
- gacha puzzle_and_dragons currency_per_pull (gacha_b.json): 意味検品で不採用: 確率1.5%の根拠（スーパーゴッドフェス=魔法石10個）と別バナー（ゴッドフェス）の値
- gacha genshin currency_per_pull (fill_hoyo.json): 意味検品で不採用: 根拠文は報酬の列挙（原石×1600、運命×10）で交換レートを示していない
- gacha genshin pickup_rate (fill_hoyo.json): 意味検品で不採用: 50%は★5内の基礎ピックアップ割合（pickup_share）であり排出率ではない
- gacha bluearchive pickup_rate (fill_fgo_ba.json): 意味検品で不採用: グローバル版（Nexon）の韓国語確率表で日本版（Yostar）と同一仕様の明記なし
- gacha arknights currency_per_pull (fill_misc.json): 意味検品で不採用: 合成玉600は有償通貨（純正源石）と単位が異なり換算レート未検証
- gacha arknights guarantee_after_lost (fill_misc.json): 意味検品で不採用: 150回ルール（ピックアップ確定）は『すり抜け後次回確定』とは別仕様
- gacha fategrandorder pickup_rate (c_fgo_uma.json): 意味検品で不採用: 韓国版（Netmarble運営）の提供割合で日本版と同一仕様の明記なし
- gacha umamusume top_rarity_rate (c_fgo_uma.json): 意味検品で不採用: 韓国版コミュニティ（daum cafe）掲載値で日本版の一次資料ではない
- gacha umamusume pickup_rate (c_fgo_uma.json): 意味検品で不採用: 韓国版コミュニティ（daum cafe）掲載値で日本版の一次資料ではない
- gacha genshin: missing verified: ['yen_per_pull']
- gacha fategrandorder: missing verified: ['target_rate']
- gacha bluearchive: missing verified: ['target_rate', 'yen_per_pull']
- gacha umamusume: missing verified: ['target_rate']
- gacha pjsekai: missing verified: ['target_rate', 'yen_per_pull']
- gacha arknights: missing verified: ['target_rate']
- gacha gakuen_idolmaster: missing verified: ['target_rate']
- gacha pokemon_tcg_pocket: missing verified: ['target_rate', 'yen_per_pull']
- gacha granblue: missing verified: ['target_rate', 'yen_per_pull']
- gacha nikke: missing verified: ['yen_per_pull']
- [gacha_a] グランブルーファンタジー: 公式サイト（granbluefantasy.com/jp）がCSR化されfetch_sourceで記事テキストを取得できず、公式一次資料として保存できる根拠が得られなかったためタイトルごと除外
- [gacha_a] 鳴潮: 時間内にfetch_sourceで取得可能な公式テキスト（確率JSON・ニュース本文）が得られなかったため除外（任意タイトル）
- [gacha_b] 勝利の女神：NIKKE: 公式サイトはJS/CMS API描画で指定スクリプトの抽出テキストに提供割合・マイレージ・消費量の数値が無く、公式プレスリリースにも数値が無いため未取得（ゲーム内表示のみ）
- [gacha_b] ドラゴンボールZ ドッカンバトル: 任意タイトル。公式サイトはJS描画で抽出テキストに数値が無く未取得
- [jra] popularity_stats fukusho_return_rate（複勝回収率）: 出典（ホンダの競馬 2025年人気別成績）の表に複勝回収率列がなく、勝率・複勝率・単勝回収率のみ掲載されていたため
- [lottery] 宝くじ公式サイト（takarakuji-official.jp）収益金ページの令和6年度当せん金割合（46.5%）直接取得: takarakuji-official.jpはfetch_source.py（urllib）でIncapsulaのブロックページ（Request unsuccessful）を返し本文を取得できないため、発売元（福岡県・鹿児島県）、受託販売銀行（三井住友銀行）、総務省公式資料で代替した。令和2年度実績47.0%をpayout_shareとして採用
- [lottery] ロト7・ロト6・ミニロト・ナンバーズの宝くじ公式サイトブランドページ掲載値の直接取得: 同上Incapsulaブロックのため取得不可。三井住友銀行（受託金融機関）の公式販売ページの理論値・確率で代替。ロト7の2等理論値はSMBC表示「約600万円」を採用（公式ブランドページの約610万円とは丸め差がある可能性）
- [lottery] ミニロトの1口あたり当せん金額最高額（4,000万円）: 取得したSMBCページに記載がなく、宝くじ公式サイトもIncapsulaブロックで取得不可のため除外
- [public_gamble] keirin 券種別払戻率の公式な券種別表: KEIRIN.JP「賭式を知る」ページに券種別払戻率の記載がなく、自転車競技法上は施行者が定める率（100分の70以上）。広島市（施行者）公式ページの一般説明75%を一律として記録したが、券種別に異なる率の公式表は取得できなかった
- [public_gamble] 地方競馬 券種別払戻率の数値一覧: keiba.go.jp公式（地方競馬の払戻率の設定について）では「主催者ごとに設定を行っています」「各主催者の公式サイトをご確認ください」とあり、全国共通の数値一覧は掲載されていない。主催者別の数値は今回取得対象外のため除外

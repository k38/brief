# ガリア戦記 開発用ファイル

公開中のゲーム（リポジトリ直下の `index.html`）の元になるファイル一式です。
次のゲームは、ここを出発点にして別のリポジトリで作る想定です。

## ファイル

| ファイル | 内容 |
|---|---|
| `src.html` | ゲームの全ソース（1ファイル）。陸地データの所だけ `%%LAND%%` になっている |
| `build.py` | `src.html` に `geo/land.txt` を埋めこみ、`index.html`（公開用）と `test.html`（テスト用）を作る |
| `three.local.js` | three.js r149。`test.html` はこれを読む（公開用は CDN） |
| `geo/ext2.js` | 地図の陸地データ（`land2.txt`）を作るスクリプト。範囲は経度 -10〜40、緯度 27〜56.5 |
| `geo/land.txt` | 今使っている陸地データ |
| `tests/` | Playwright のテスト用スクリプト（下記） |

曲はリポジトリ直下の `bgm/` にあります（`ink`=ガリア戦記, `shields`=戦闘, `marble`=政敵, `victory`, `defeat`）。

## ビルドと確認

```
python3 build.py                     # index.html と test.html ができる
node --check /tmp/g.js               # build.py が書き出す JS の文法チェック
python3 -m http.server 8765          # このフォルダで起動
```

公開：`index.html` をリポジトリ直下にコピーして push。

### テスト（Playwright, 390×760, SwiftShader）
- `s26.py 場面,変化,ミリ秒 ...` 場面の画面写真（`/tmp/s_場面_変化.png`）。例：`afr,thap,2500`、`map,munda45,4000`
- `tx.py cN 枚数 写真の番号` 第N章の物語を進める（作業の場面で止まる）
- `tx2.py bN` 戦闘のあとの物語（`__win('ok')` で勝ったことにする）
- `u3.py bN` 戦闘の盤面の写真
- `bot23r.py` / `bot25s.py` 戦闘を最後まで自動で遊ぶ（ターンごとの位置と評価を出力）。デバッグボタンを押さないよう `#dbgB` を隠している
- `wk26.py` 作業を最後まで進める（`__works.名前()`）
- `fail.py` 失敗画面、`chart.py` 関係図（`/tmp/save.json` に全員見た状態のセーブを作ってから）、`fin.py` 終章の最後の演出
- `test.html` には `window.__gal()`, `__works`, `__show(場面,変化)`, `__fin()`（アニメを飛ばす）, `__win()`, `__lose()` がある

## しくみ（src.html の中）

- **章** `CH=[{short,sub,name,year,pre,battle,post,did,learn,next}]`。`battle:null` なら戦闘なし（序章・終章）
- **物語の1ページ** `{bg:'場面:変化', tag:[年, 場所], t:'文', sp:'話す人', nm:'名前だけの人', right:1, pp:['立ち絵'], ev:'出来事ID', work:'作業名', bgm:'曲', fb:1(回想)}`
- **場面** `scXxx()` が `{g, cam, pose(v), setVariant(v,nc), update(t), api}` を返す。登録は `key==='xxx'?scXxx():` の並び。
  - 兵士 `soldier(kind)` は **-z が正面**。トガの人 `toga()` とエジプトの人 `egyFig()` は **+z が正面**。馬・象も -z が正面。向きをまちがえると後ろ歩きになる
  - `crowd(群, 種類, 数, x0,x1, z0,z1, 向き)`、`riderP()`、`horse()`、`elephantM()`、`tent()`、`standard()`
- **地図** 場面 `map` の変化。`routes`（`route([[経度,緯度],...], 色)`）、`labels`（`L(文字,経度,緯度,種類,高さ,'変化|変化')`）、`CAM`（`[目標x,y,z, 差x,y,z]`, x=(経度-3.5)*.682, z=47.25-緯度）。広い地図は `RVARS` に入れる。前の地図の位置から次の地図へカメラが動く（`LASTMAP`, `prevChapMap`）。近すぎると動かさない（snap）
- **戦闘** `BD={id:{name,era,par,map,pre,units,note,goal,...特別ルール}}`。盤面は8×10の文字列（`TER` に地形：P平地 F森 H丘 S丘の上 r小川 など）。部隊は `mkUnitsX()`。敵の動き `mode`：atk（せめる）/ hold（1マスだけ出る）/ wait（動かず反撃）
- **作業** `WORKS.名前=async function(){...}`。`wkSet`（画面）, `wkWait`（選ぶのを待つ）, `wkGauge`（タイミング）, `wkFx`（○×の表示）。場面の `api` で工事の進み具合を動かす
- **記録** `PEOPLE`（人物, `ch` で登場章）, `POR`（立ち絵SVG）, `NAMES`, `CHART`（章ごとの関係図, 配列の番号＝章）, `EVENTS`（出来事, **章の順にならべる**）
- **曲** `BGM.src`、物語のページごとに `bgm:` で上書き
- **失敗画面** `FAIL`（ガリア戦争中は解任）, `FAILC`（内乱編）
- **セーブ** localStorage `gallia_v1`（クリア, 最高評価, 見た人物・出来事）

## グラフィックの作り直し（2026-12-23、源平合戦と同じ作り）
- **部品をまとめる `baked(名前, 作る関数)`**：人・馬・建物を1つの形にまとめ、色を頂点に入れる。同じ名前は使い回すので、形を変えるときは名前も変える。戦闘の駒は `vmt(mat)` で駒ごとの材料を使う。
- `soldier(種類)`：r ローマ兵、q 百人隊長、s 作業中の兵（槍なし）、p ポンペイウス側、t その降伏した兵、c カエサル（冠なし）、g/b ガリア・ブリタニア、z ゲルマン、k アリオウィストゥス、x エジプト・ヌミディア、o オルゲトリクス、w ウェルキンゲトリクス、v かぶとの長。馬に `add` すると、またがる形に変わる。`userData.shield` は取りはずせる盾。
- `horse(色)` は、場面の中で動いた分だけ足が走る。
- 小物：`kusa` 草、`hitoP` 手前の人、`pilaR` `fukuro` `marutaP` `sukoP`、`saku` さく、`dorui` 土の壁、`yagR` 見はり塔、`koJin` 小さな陣、`kabeG` `touG` ガリアの町の壁と塔、`semeT` 攻城塔、`itaM` 橋の板、`nami` `awa` 水、`yukiF` 雪と雨、`asi` あし、`rock5` 石。
- 建物：`house` `insulaB` 集合住宅、`sindenR` 神殿、`curiaB` 元老院、`bldg` `lighthouse` アレクサンドリア、`hasiraB` 柱。船：`galley` `vship` `maruki`。`elephantM` 象、`chariot` 戦車。
- 立ち絵は `kao`・`kami`・`togaP`・`yoroR`・`kinP`・`kataG` などの部品の組み合わせ。`caesar_t` は月桂冠と紫のトガ（凱旋式と終章だけ。台本の行に `por:'caesar_t'`）。
- **体つき（頭身）**：場面の兵士・村人・エジプトの人は、トガの人と同じ約6頭身（`hosoG` で足と胴をのばし、頭を小さくする）。戦闘の駒だけ約4頭身のまま。`soldier(種類, mat)` は mat が駒の材料なら駒、それ以外は場面用。戦場の背景に置く人は `soldier(種類, mat, true, 1)`。

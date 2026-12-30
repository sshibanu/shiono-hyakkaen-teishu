# 塩野百花園 亭主の語り

浅間山南麓・御代田町塩野の庭「塩野百花園」が、どこから来て、どこへ向かうのか。
亭主が来訪者に語るための、スマホで章ごとに読める手帳サイトです。

**▶ ブラウザで開く：https://sshibanu.github.io/shiono-hyakkaen-teishu/**

**▶ 副読本『亭主の語り』を深く読む：https://sshibanu.github.io/shiono-hyakkaen-teishu/kyohon/**（原稿は vault の `600_出力/記事・デック/亭主の語り_教本/`。`python3 ../亭主の語り_教本/build.py kyohon/index.html` で組み直す）

**▶ 別冊『茶華の語り』：https://sshibanu.github.io/shiono-hyakkaen-teishu/chaka/**（深い読み物は chaka/yomu/。原稿は vault の `600_出力/記事・デック/茶華の語り/`。そこで `python3 build.py` を実行すると、このリポジトリの chaka/ に組み直される。分類＝茶・華・庭・思想・宗教・美意識・人物・地理・風土 ごとにも読める）

**▶ 『塩野百花園 基礎資料』（増補版）：https://sshibanu.github.io/shiono-hyakkaen-teishu/kiso/**（原稿は vault の `600_出力/記事・デック/塩野百花園_基礎資料/基礎資料_増補版.html`。直したら `cp ../塩野百花園_基礎資料/基礎資料_増補版.html kiso/index.html` で差し替える。A4で印刷可）

**▶ 『四季の花と茶の湯の美学』：https://sshibanu.github.io/shiono-hyakkaen-teishu/shiki/**（椿・梅・桜・菊。A4で印刷可。元のHTMLに共通のタブと目次を足したもの）

**▶ 『花と季節の歳時記』：https://sshibanu.github.io/shiono-hyakkaen-teishu/saijiki/**（二十四節気・七十二候と塩野の花ごよみ。元のHTMLに共通のタブと目次を足したもの）

**▶ 『茶の湯 私の通読テキスト』：https://sshibanu.github.io/shiono-hyakkaen-teishu/chanoyu/**（序章から会記の読解、確認問題40問まで。元のHTMLに共通のタブと目次を足したもの）

**▶ 『京都検定 自習テキスト』：https://sshibanu.github.io/shiono-hyakkaen-teishu/kyoto/**（全6章の要点、混同対策、確認問題40問。検索と暗記モードつき。元のHTMLに共通のタブと目次を足したもの）

スマホではこのURLを開き、共有メニューの「ホーム画面に追加」でアプリのように使えます。

| 章 | 内容 |
|---|---|
| 序 亭主の語り | 五分で語る全体像、相手別の入口、語りの作法、統一した数値 |
| 一 大地の来歴 | 星の元素、フォッサマグナ、浅間、黒ボク土、霜と水 |
| 二 人の来歴 | 縄文、塩野牧、中山道、草刈り、天明噴火、戦後 |
| 三 庭の誕生 | 2022年の出会い、場づくり、2026年の植栽、五つの約束、五人の系譜 |
| 四 植物と学び | 植物の四億年、共進化、12ヶ月の学び |
| 五 これから | 来春の植栽、2027年の庭の巡り、観測、百年後の気候 |

## 構成

```
chapters/        各章の原稿（Markdown）。ここを編集する
template.html    ページの見た目と動き
build.py         chapters/*.md → index.html を組み立てる（Python 3 標準ライブラリのみ）
index.html       組み立て済みのページ。GitHub Pages はこのファイルをそのまま配信する
.nojekyll        Pages に Jekyll 変換をさせないための空ファイル
icons/, manifest.webmanifest   ホーム画面アイコン（make_icons.py で描き直せる。Pillow が必要）
```

## 更新のしかた

1. `chapters/` の Markdown を編集する（Obsidian からそのまま編集できます）
2. `python3 build.py` を実行して `index.html` を組み立て直す（ブラウザで開いて確認できる）
3. コミットして `main` に push すると、数分で GitHub Pages に反映される

```bash
python3 build.py
git add -A
git commit -m "第三章の語りを更新"
git push
```

### 原稿の書式

```markdown
# 第N章 タイトル
## 章の一言（亭主が30秒で語る版）
## 節1: 節タイトル
### 語り
### 要点
### 庭で指させるもの
### 出典  確度: 高／中／要検証
## 年表データ        ← 「年表」「ロードマップ」を含む見出しは通し年表ページに集約
## 未解明の問い      ← 「問い」「宿題」を含む見出しは問いページに集約
```

数値と表記の基準は vault の `000_はじめに/08_表記の統一.md` に従います。

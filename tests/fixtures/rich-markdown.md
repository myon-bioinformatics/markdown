# 📗 書き方の手引き

このポートフォリオのページは、どれも Markdown＋TOON の原稿から作ります。直したいところの原稿を開き、文章は Markdown、表・図・カードは `toon` フェンスで書きます。この手引きも原稿から作っているので、原稿を直すと次のビルドでここも変わります。📂 の 📗 で開けば、このまま書き換えて 💾 で保存できます。

## 🗺️ どこを直すと何が変わるか

```toon
gather:
  manuscripts: site
```

## 🧰 道具のページを足す・作り直す

```toon
checklist:
  title: 道具のページは原稿1枚
  sections[1]:
    - heading: 足す順番
      items[4]{label,state,note}:
        1. カードを足す,done,docs/intro.md の 🧰 Tools の tools に1行（id・名前・説明）。words に訳語の1行。
        2. ページを足す,done,同じ TOON の pages に1行（id・原稿のパス・作りに使ったリポジトリ）。
        3. 原稿を書く,done,docs/*.md の1行目を「# 」とカードの名前にし、あとは文章と toon フェンス。
        4. 動く道具なら,todo,道具を置きたい場所に app: <id> のフェンスを1つ。その上と下の文章が道具の上と下に出る。道具の言葉は同じフェンスの app: の下に TOON で書ける（📍 地図は words と tokyo）。
```

動く道具の原稿は、こう書きます（📍 地図の例）。

````markdown
# 📍 地図URL・座標ピン留め

実在の緯度・経度から地図の URL を作ります。

```toon
app: maps
```

ここに書いた文章は道具の下に出ます。
````

使い方とヒントは、原稿の中の `## ❓` と `## 💡` の節に書きます。ページの中には出ず、サイドの ❓ と 💡 から開きます（そのページを見ているあいだだけ出ます）。💡 は `toon` フェンスに、指したい場所（CSS のセレクター）・題・説明を1行ずつ。

````markdown
## ❓ 使い方

| 操作 | できること |
| --- | --- |
| 📍 | 緯度・経度からピンを立てる |

## 💡 ヒント

```toon
hints[1]{target,title,text}:
  "#maps-lat",緯度,ここに緯度を入れます。
```
````

ノートにある図を集めたページは `gather:` で作れます（🪄 は `kind: ffss` で、ノートの回路をすべて並べています）。

## 🧩 図・表・数式の書き方

`toon` フェンスの最初のキーが図の種類です（`checklist:`・`graph:`・`multi-series:` など）。📝 Better than Word では最初に出来上がりが表示されます。「✍️ Markdown 原稿を編集」で原稿を開くと、仕上がりと見比べて直せます。🔍 中間データでブロックや HTML も見られます。

## Markdown と TOON で書く

文章は Markdown、図と数式の構造は TOON で指定できます。以下は同じ既存の描画部品を使う模式例です。配列の `[n]` は要素数、表形式のヘッダーは列名です。HTML・SVG・MathML は専門部品が生成します。

画像を1枚置くには `scene` を使います。下の見本は `text` 列を直すと見出しと日付が変わります。サイトの本文にも工房の説明にも同じブロックを貼れます。複数枚を順に見せる `slides` の原稿は 📝 Better than Word の ❓ にあります。

```toon
scene:
  width: 400
  height: 120
  background: "#13324A"
  layers[2]{id,kind,x,y,w,h,text,fontSize,fill}:
    title,text,24,16,352,48,観測記録,28,"#FFFFFF"
    date,text,24,68,352,32,2026年12月16日,18,"#93E8CF"
```

```toon
math:
  frac[2]: x,2
```

```toon
"multi-series":
  title: 復元の完全性（TOON）
  x_title: セクション番号
  series[2]:
    - name: 正常
      color: "#15803d"
      x[5]: -0.5,0.5,null,2.5,4.5
      y[5]: 0,0,null,0,0
    - name: 異常
      color: "#b91c1c"
      x[8]: 0.5,0.5,2.5,2.5,null,4.5,4.5,5.5
      y[8]: 0,1,1,0,null,0,1,1
  shapes[2]{type,xref,x0,x1,yref,y0,y1,fillcolor,opacity}:
    rect,x,0.5,2.5,y domain,0,1,"#dc2626",0.12
    rect,x,4.5,5.5,y domain,0,1,"#dc2626",0.12
```

```toon
diagram:
  title: ワークフローの部分再実行（TOON）
  layout: cards
  connections: lines
  appearance: tinted
  nodes[6]{id,label,tone}:
    input,入力・変更確認,neutral
    py,Python検査,warning
    js,JS検査,success
    rerun,関連テスト再実行,warning
    restore,検証済み結果復元,success
    join,検証結果の統合,neutral
  rows[4]:
    - [1]: input
    - [2]: py,js
    - [2]: rerun,restore
    - [1]: join
  edges[6]{source,target}:
    input,py
    input,js
    py,rerun
    js,restore
    rerun,join
    restore,join
```

先頭に `math`・`diagram`・`multi-series` など表示の名前を一つ書き、その下に内容を直接置きます。`renderer`・`value`・`schema`・`kind`・`data`・`args` を重ねて指定する必要はありません。複数の図を並べる `panel` も、各図の名前と内容だけで書けます。

📂 既存の入力メニューから `.toon`・`.mathml` / `.mml` を読み込むと、そのまま対応するフェンスとして編集できます。GraphML・SBML・CellML・phyloXML・MusicXML・SSML・KML・GPX・SVGなどはIronmateの既存XML識別を使い、ルートによる形式候補と原文を表示します。候補はXSD・意味・実行の検証結果ではありません。MathMLは既存の安全な表示経路へ、それ以外のXMLはエスケープしたコードへ渡します。Mermaid等の別レンダラーをこの入口に追加したわけではありません。

## 手順と状態を並べる

架空の申請フローを使った表示の見本です。以下の状態や数値はサンプル入力です。

```toon
checklist:
  title: 申請の進め方
  sections[1]:
    - heading: 確認すること
      items[3]{label,state,note}:
        原稿を用意,done,説明と根拠を同じ文書にまとめる。
        内容を審査,doing,関係図と表で確認する。
        結果を共有,todo,原稿を渡して再利用する。
```

## 関係を図で読む

長い日本語ラベルや、戻り・分岐を含む図です。
小さい画面では図の中を横に動かして読めます。

```toon
graph:
  nodes[3]: a,b,c
  edges[3]:
    - [2]: a,b
    - [2]: b,a
    - [2]: b,c
  positions:
    a[2]: 0,0
    b[2]: 3,0
    c[2]: 3,2
  node_labels:
    a: 申請状態ABC123長い日本語ラベル
    b: 審査
    c: 根拠
  edge_labels[3]: 提出,差戻し,参照
  directed: true
  margin:
    l: 128
    r: 48
    t: 96
    b: 80
  title: 申請・審査・根拠の関係
```

中心と周辺、変更前後の対応も、同じ関係図の配置を変えて表せます。

### 中心と周辺

青い中心点がOLNM、周囲の30点がリポジトリです。既存機能を共通操作窓口から利用する考え方を表します。点と線は説明用の模式表現で、実際の依存関係を測定した図ではありません。

```toon
graph:
  nodes[31]: OLNM,r01,r02,r03,r04,r05,r06,r07,r08,r09,r10,r11,r12,r13,r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30
  edges[30]:
    - [2]: OLNM,r01
    - [2]: OLNM,r02
    - [2]: OLNM,r03
    - [2]: OLNM,r04
    - [2]: OLNM,r05
    - [2]: OLNM,r06
    - [2]: OLNM,r07
    - [2]: OLNM,r08
    - [2]: OLNM,r09
    - [2]: OLNM,r10
    - [2]: OLNM,r11
    - [2]: OLNM,r12
    - [2]: OLNM,r13
    - [2]: OLNM,r14
    - [2]: OLNM,r15
    - [2]: OLNM,r16
    - [2]: OLNM,r17
    - [2]: OLNM,r18
    - [2]: OLNM,r19
    - [2]: OLNM,r20
    - [2]: OLNM,r21
    - [2]: OLNM,r22
    - [2]: OLNM,r23
    - [2]: OLNM,r24
    - [2]: OLNM,r25
    - [2]: OLNM,r26
    - [2]: OLNM,r27
    - [2]: OLNM,r28
    - [2]: OLNM,r29
    - [2]: OLNM,r30
  center: OLNM
  labels: none
  title: OLNM：共通操作窓口
  node_colors[31]: "#2563eb","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#64748b"
```

### 前後の対応

緑のAはAへ、青のBはBへ対応します。位置が入れ替わっても同じ対象を照合する、という意味を破線で示します。画像比較の実行結果を示す図ではありません。

```toon
graph:
  nodes[4]: before-a,before-b,after-b,after-a
  edges[2]:
    - [2]: before-a,after-a
    - [2]: before-b,after-b
  positions:
    "before-a"[2]: 0,1
    "before-b"[2]: 0,0
    "after-b"[2]: 2,1
    "after-a"[2]: 2,0
  node_labels:
    "before-a": A
    "before-b": B
    "after-b": B
    "after-a": A
  node_colors[4]: "#16a34a","#2563eb","#2563eb","#16a34a"
  edge_colors[2]: "#16a34a","#2563eb"
  edge_dashes[2]: dash,dash
  annotations[2]{x,y,text}:
    0.05,0.97,変更前
    0.95,0.97,変更後
  margin:
    l: 64
    r: 64
    t: 64
    b: 48
```

### 📨 手順ごとに点が進む

`steps` に「どこからどこへ、何を」を順に書くと、図の下の帯を横にスクロールするたびに点が辺の上を進みます。`to` に複数の節点を並べると、同時に全員へ送る動きになります。点が通れるのは書いた辺だけです。以下は ARP（IPアドレスから相手の MAC アドレスを調べる）の模式です。

```toon
graph:
  nodes[4]: pc-a,sw,pc-b,pc-c
  edges[4]:
    - [2]: pc-a,sw
    - [2]: sw,pc-b
    - [2]: sw,pc-c
    - [2]: pc-b,sw
  positions:
    "pc-a"[2]: 0,1
    sw[2]: 2,1
    "pc-b"[2]: 4,2
    "pc-c"[2]: 4,0
  node_labels:
    "pc-a": PC-A .10
    sw: スイッチ
    "pc-b": PC-B .20
    "pc-c": PC-C .30
  directed: true
  title: ARP：問い合わせは全員へ、返事は本人だけ
  steps[4]:
    - from: pc-a
      to: sw
      text: 🔍 .20 の MAC は誰？
      color: "#f97316"
    - from: sw
      to[2]: pc-b,pc-c
      text: 📢 全員へ届ける
      color: "#f97316"
    - from: pc-b
      to: sw
      text: 🙋 自分です（PC-B だけが返事）
      color: "#16a34a"
    - from: sw
      to: pc-a
      text: ✅ PC-A が MAC を覚える
      color: "#16a34a"
```

端末では同じ手順が `1. PC-A .10 → スイッチ: 🔍 .20 の MAC は誰？` のように番号付きの行になります。

### 画像の四隅を保って本文や図を囲む

TOON の `frame:` の下に、2文字ずつ字下げして `image: /assets/trim.png`、`slice: 8`、`markdown: "**確認** 本文"` を1行ずつ書きます。画像は自分のサイト内のファイルに差し替えるか、`"data:image/png;base64,…"` の形で埋め込めます。`markdown` の代わりに `math` や `bar` などの図を一つ置くこともできます。

四辺を8ピクセルずつ切り分け、角を保って辺の模様を並べます。模様の大きさを保つには `repeat: repeat`、引き伸ばすには `repeat: stretch`、中央にも模様を敷くには `fill: true` を加えます。端末では枠を省いて中身を表示します。

### 🗂 何枚も1枚に並べる

`montage` の `items` に図を並べると、カードが格子に並び、右上に `tag`（札）が付きます。中の図は `graph` や `caption` などいつもの名前で書き、1枚に3つまで重ねられます。横幅が狭いと列は自動で減ります。端末では `── ① [L2] ──` の区切りで順に出ます。

```toon
montage:
  title: ネットワークの動き
  columns: 2
  items[4]:
    - tag: L2
      graph:
        title: ARP
        nodes[3]: pc-a,sw,pc-b
        edges[2]:
          - [2]: pc-a,sw
          - [2]: sw,pc-b
        positions:
          "pc-a"[2]: 0,0
          sw[2]: 2,0
          "pc-b"[2]: 4,0
        directed: true
        steps[2]:
          - from: pc-a
            to: sw
            text: 🔍 .20 の MAC は誰？
            color: "#f97316"
          - from: sw
            to: pc-b
            text: 📢 全員へ届ける
            color: "#f97316"
    - tag: L4
      graph:
        title: TCP 3ウェイハンドシェイク
        nodes[2]: client,server
        edges[2]:
          - [2]: client,server
          - [2]: server,client
        positions:
          client[2]: 0,0
          server[2]: 4,0
        directed: true
        steps[3]:
          - from: client
            to: server
            text: SYN
          - from: server
            to: client
            text: SYN+ACK
            color: "#16a34a"
          - from: client
            to: server
            text: ACK
    - tag: L7
      graph:
        title: DHCP
        nodes[2]: pc,dhcp
        edges[2]:
          - [2]: pc,dhcp
          - [2]: dhcp,pc
        positions:
          pc[2]: 0,0
          dhcp[2]: 4,0
        node_labels:
          pc: PC
          dhcp: DHCPサーバ
        directed: true
        steps[4]:
          - from: pc
            to: dhcp
            text: Discover
          - from: dhcp
            to: pc
            text: Offer
            color: "#16a34a"
          - from: pc
            to: dhcp
            text: Request
          - from: dhcp
            to: pc
            text: ✅ Ack（IP が決まる）
            color: "#16a34a"
    - tag: L7
      graph:
        title: DNS
        nodes[3]: pc,resolver,auth
        edges[4]:
          - [2]: pc,resolver
          - [2]: resolver,auth
          - [2]: auth,resolver
          - [2]: resolver,pc
        positions:
          pc[2]: 0,0
          resolver[2]: 2,0
          auth[2]: 4,0
        node_labels:
          pc: PC
          resolver: リゾルバ
          auth: 権威サーバ
        directed: true
        steps[4]:
          - from: pc
            to: resolver
            text: 🔍 example.com は？
          - from: resolver
            to: auth
            text: 問い合わせを代行
          - from: auth
            to: resolver
            text: 93.184.215.14
            color: "#16a34a"
          - from: resolver
            to: pc
            text: ✅ 答えを返す
            color: "#16a34a"
```

## 区間ごとの変化を比べる

同じ座標配置で系譜の関係を比較する模式図です。緑の破線は区間2で異なる関係を示します。注釈は表示専用であり、節点や辺を追加しません。

```toon
graph:
  nodes[15]: s1r,s1m,s1a,s1b,s1c,s2r,s2m,s2a,s2b,s2c,s3r,s3m,s3a,s3b,s3c
  edges[12]:
    - [2]: s1r,s1m
    - [2]: s1m,s1a
    - [2]: s1m,s1b
    - [2]: s1r,s1c
    - [2]: s2r,s2m
    - [2]: s2m,s2a
    - [2]: s2m,s2c
    - [2]: s2r,s2b
    - [2]: s3r,s3m
    - [2]: s3m,s3a
    - [2]: s3m,s3b
    - [2]: s3r,s3c
  positions:
    s1r[2]: 0,3
    s1m[2]: -0.6,1.5
    s1a[2]: -1.2,0
    s1b[2]: 0,0
    s1c[2]: 1.2,0
    s2r[2]: 5,3
    s2m[2]: 4.4,1.5
    s2a[2]: 3.8,0
    s2b[2]: 5,0
    s2c[2]: 6.2,0
    s3r[2]: 10,3
    s3m[2]: 9.4,1.5
    s3a[2]: 8.8,0
    s3b[2]: 10,0
    s3c[2]: 11.2,0
  labels: none
  edge_colors[12]: "#64748b","#64748b","#64748b","#64748b","#64748b","#64748b","#15803d","#64748b","#64748b","#64748b","#64748b","#64748b"
  edge_dashes[12]: solid,solid,solid,solid,solid,solid,dash,solid,solid,solid,solid,solid
  annotations[3]{x,y,text}:
    0.16,0.98,区間1
    0.5,0.98,区間2
    0.84,0.98,区間3
  title: 区間ごとの構造（模式）
```

## 分光・共振を観測位置で読む

図の下の読み値を横に動かすと、縦線と各系列の点が対応する標本に移ります。各図の表示領域の幅に応じて数値が折り返されます。端末では同じ原稿を表として読みます。

以下は [SSISの解析モデル](https://github.com/myon-bioinformatics/SciSeqInfSuites/blob/4dbcde58de8676aa4a04100fbc0f239d34560261/ssislib/exam_science_catalog.py) と [FFSSのスイープ式](https://github.com/myon-bioinformatics/FluidFullSpeedSimulation/blob/c42109ed170d1556c2f627b337cdafa6c4f9cf59/fluidlib/generalized_exam_suite.py) に基づき別途計算して有効数字9桁程度に丸めた **表示用の理論標本** です。CIの実測出力ではありません。モデルの横断検証は [SSIS #242](https://github.com/myon-bioinformatics/SciSeqInfSuites/pull/242) と [#244](https://github.com/myon-bioinformatics/SciSeqInfSuites/pull/244) が担当します。

### Fabry–Pérot干渉計

反射率0.1では透過率が半値に達しません。反射率0.9の狭い共振を読むため中心付近の標本を密にしています。半値全幅が定義できる下限は約0.1715728753です。

```toon
"multi-series":
  title: "反射率と半値"
  x_title: "離隔 (FSR比)"
  y_title: "透過率"
  series[4]:
    - name: "R=0.1"
      x[21]: -0.5,-0.4,-0.3,-0.2,-0.15,-0.1,-0.075,-0.05,-0.025,-0.0125,0,0.0125,0.025,0.05,0.075,0.1,0.15,0.2,0.3,0.4,0.5
      y[21]: 0.669421488,0.691242235,0.755735614,0.85425322,0.907621042,0.954967279,0.973793304,0.988059488,0.996969297,0.999239427,1,0.999239427,0.996969297,0.988059488,0.973793304,0.954967279,0.907621042,0.85425322,0.755735614,0.691242235,0.669421488
    - name: "R=0.2"
      x[21]: -0.5,-0.4,-0.3,-0.2,-0.15,-0.1,-0.075,-0.05,-0.025,-0.0125,0,0.0125,0.025,0.05,0.075,0.1,0.15,0.2,0.3,0.4,0.5
      y[21]: 0.444444444,0.469343509,0.550013975,0.698390165,0.79514376,0.893364144,0.936223586,0.970318277,0.99236397,0.998077038,1,0.998077038,0.99236397,0.970318277,0.936223586,0.893364144,0.79514376,0.698390165,0.550013975,0.469343509,0.444444444
    - name: "R=0.9"
      x[21]: -0.5,-0.4,-0.3,-0.2,-0.15,-0.1,-0.075,-0.05,-0.025,-0.0125,0,0.0125,0.025,0.05,0.075,0.1,0.15,0.2,0.3,0.4,0.5
      y[21]: 0.0027700831,0.0030616332,0.00422613081,0.0079759483,0.0132981103,0.0282670002,0.0484993674,0.101938596,0.310935732,0.643136478,1,0.643136478,0.310935732,0.101938596,0.0484993674,0.0282670002,0.0132981103,0.0079759483,0.00422613081,0.0030616332,0.0027700831
    - name: "半値"
      x[21]: -0.5,-0.4,-0.3,-0.2,-0.15,-0.1,-0.075,-0.05,-0.025,-0.0125,0,0.0125,0.025,0.05,0.075,0.1,0.15,0.2,0.3,0.4,0.5
      y[21]: 0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5
```

### 黒体放射・Planck分布

分光放射輝度から分光放射発散度への換算はπです。この波長域の積分は全波長の放射発散度とは区別します。

```toon
"multi-series":
  title: "温度と波長スペクトル"
  x_title: "波長 (µm)"
  y_title: "分光放射発散度 (MW/(m² µm))"
  series[2]:
    - name: "3000 K"
      x[29]: 0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3
      y[29]: 0.00004505189,0.0175655414,0.226815583,0.817657104,1.62578454,2.35807196,2.8520501,3.08820631,3.11772702,3.00750326,2.81529814,2.58324655,2.33912668,2.09982475,1.87472567,1.66836096,1.48227675,1.31627702,1.16921857,1.03950296,0.925370815,0.82507061,0.736949541,0.659496979,0.591359937,0.531342603,0.478397346,0.431611674,0.390193747
    - name: "5778 K"
      x[29]: 0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3
      y[29]: 4.57885074,38.264606,72.4521595,82.8616107,77.0601841,65.3499346,53.1614002,42.5077886,33.8241657,26.9566257,21.5893181,17.4051812,14.1355849,11.5677187,9.5379701,7.92215908,6.62641143,5.57970055,4.72808958,4.03040373,3.45501722,2.97747811,2.57875262,2.24392369,1.96122214,1.72130154,1.51669235,1.34138847,1.19053202
```

### 回折格子

格子間隔2 µm、波長0.5 µm。粗い観測格子での最大値を厳密な主極大とみなさず、次数と隣接極小を独立に検査します。

```toon
"multi-series":
  title: "スリット数と回折強度"
  x_title: "回折角 (rad)"
  y_title: "正規化強度"
  series[2]:
    - name: "8本"
      x[49]: 0,0.0125,0.025,0.0375,0.05,0.0625,0.075,0.0875,0.1,0.1125,0.125,0.1375,0.15,0.1625,0.175,0.1875,0.2,0.2125,0.225,0.2375,0.25,0.2625,0.275,0.2875,0.3,0.3125,0.325,0.3375,0.35,0.3625,0.375,0.3875,0.4,0.4125,0.425,0.4375,0.45,0.4625,0.475,0.4875,0.5,0.5125,0.525,0.5375,0.55,0.5625,0.575,0.5875,0.6
      y[49]: 1,0.577538568,0.0565839212,0.0261393588,0.0409918239,0.00000052323830699999997,0.0215207292,0.0070206096,0.00570241232,0.0147185075,0.0000167013343,0.0140300246,0.00687999927,0.00544225744,0.0223275026,0.000368180261,0.0351171624,0.0353367905,0.0255623549,0.457739565,0.977848078,0.734316951,0.149722234,0.00492248185,0.0523367741,0.00849404075,0.0106752211,0.0196276521,0.00013524248,0.013153843,0.00935369656,0.00127093323,0.0159129042,0.00456619354,0.00644981489,0.0225564093,0.00186639434,0.0234332144,0.0497701687,0.000116047332,0.184571967,0.727046415,0.995130066,0.604940123,0.113608092,0.00397202145,0.05187103,0.0212570424,0.0013545278
    - name: "16本"
      x[49]: 0,0.0125,0.025,0.0375,0.05,0.0625,0.075,0.0875,0.1,0.1125,0.125,0.1375,0.15,0.1625,0.175,0.1875,0.2,0.2125,0.225,0.2375,0.25,0.2625,0.275,0.2875,0.3,0.3125,0.325,0.3375,0.35,0.3625,0.375,0.3875,0.4,0.4125,0.425,0.4375,0.45,0.4625,0.475,0.4875,0.5,0.5125,0.525,0.5375,0.55,0.5625,0.575,0.5875,0.6
      y[49]: 1,0.0551611353,0.0370205679,0.0171303902,0.00386405959,0.00000052322955499999998,0.00214530259,0.00451986355,0.00382258929,0.00120607822,0.0000166834828,0.00171963379,0.00412743053,0.00392371085,0.0011065279,0.000363722898,0.00658721848,0.0175505373,0.0209650536,0.00372488253,0.912743517,0.245258882,0.0470852364,0.00466270142,0.000964863095,0.00647818496,0.00640749003,0.0017364861,0.000134252274,0.00279137459,0.00382131289,0.00116769074,0.00023301615,0.00336822728,0.0043313065,0.000731592064,0.00174782905,0.00966744178,0.00840838994,0.000115918563,0.0420474754,0.232770413,0.980405221,0.0772460006,0.0482675639,0.00380526689,0.00469641309,0.0097627921,0.00129265606
```

### 気柱共振

既存FFSSの包絡モデルで有効長により位置を規格化します。端点・節の理論上のゼロはゼロとして記録します。音圧と粒子変位の同一視はしません。

```toon
"multi-series":
  title: "開閉条件と正規化包絡"
  x_title: "位置 / 有効長"
  y_title: "正規化包絡"
  series[2]:
    - name: "片側閉鎖 k=2"
      x[17]: 0,0.0625,0.125,0.1875,0.25,0.3125,0.375,0.4375,0.5,0.5625,0.625,0.6875,0.75,0.8125,0.875,0.9375,1
      y[17]: 0,0.290284677,0.555570233,0.773010453,0.923879533,0.995184727,0.98078528,0.881921264,0.707106781,0.471396737,0.195090322,0.0980171403,0.382683432,0.634393284,0.831469612,0.956940336,1
    - name: "両側開口 k=2"
      x[17]: 0,0.0625,0.125,0.1875,0.25,0.3125,0.375,0.4375,0.5,0.5625,0.625,0.6875,0.75,0.8125,0.875,0.9375,1
      y[17]: 0,0.382683432,0.707106781,0.923879533,1,0.923879533,0.707106781,0.382683432,0,0.382683432,0.707106781,0.923879533,1,0.923879533,0.707106781,0.382683432,0
```

### 直列RLC共振

R=10 Ω、L=0.05 H、C=20 µF。共振角周波数1000 rad/s、半電力幅200 rad/s。半電力は電流振幅の半値ではなく二乗の半値です。

```toon
"multi-series":
  title: "共振と半電力幅"
  x_title: "角周波数 (rad/s)"
  y_title: "共振時に対する電力比"
  series[2]:
    - name: "電力比"
      x[19]: 600,650,700,750,800,850,900,904.987562,950,1000,1050,1100,1104.98756,1150,1200,1250,1300,1350,1400
      y[19]: 0.0339622642,0.0482297333,0.0700750804,0.105186267,0.164948454,0.272882856,0.472992701,0.499999999,0.791558175,1,0.807599863,0.523243243,0.50000001,0.337143995,0.229299363,0.164948454,0.124333272,0.097277011,0.0784
    - name: "半電力"
      x[19]: 600,650,700,750,800,850,900,904.987562,950,1000,1050,1100,1104.98756,1150,1200,1250,1300,1350,1400
      y[19]: 0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5
```

## 状態列を比較する

以下はキャッシュの説明用入力であり、実測結果ではありません。行列の値と表示ラベルを分けて扱います。

```toon
panel:
  title: 正常な再生成と連続MISS
  columns: 1
  figures[2]:
    - grid:
        title: 正常な再生成
        matrix[1]:
          - [6]: 0,1,0,1,0,1
        items[2]{value,char,label,color}:
          0,M,MISS,"#697589"
          1,H,HIT,"#32834a"
        cell_style: blocks
        show_labels: true
        caption: 異常候補なし
    - grid:
        title: 連続したMISS
        matrix[1]:
          - [6]: 1,0,0,0,1,1
        items[2]{value,char,label,color}:
          0,M,MISS,"#697589"
          1,H,HIT,"#32834a"
        cell_style: blocks
        show_labels: true
        caption: 調査候補あり
  caption: 連続MISSは調査候補であり、リークの確定診断ではない。
```

## 異常の位置と継続区間を波形で読む

復元の完全性を 0（完全復元）・1（復元不一致または破損）で示す模式図です。観測列は `[0, 1, 1, 0, 0, 1]`、異常箇所は 1・2・5、連続区間は半開区間 `[1, 3)` と `[5, 6)` です。実測結果ではありません。

既存の `multi-series` で同じ x 座標を繰り返して垂直な変化を描き、`null` で線を分けます。各セクションの幅は1、中心はセクション番号です。矩形は判定済み区間の表示だけを担い、描画側では異常を推論しません。文字数・容量の波形は完全性の信号とは別のものです。

```toon
"multi-series":
  title: 復元の完全性（模式）
  x_title: セクション番号
  y_title: 完全性の異常信号
  series[2]:
    - name: 完全復元
      x[5]: -0.5,0.5,null,2.5,4.5
      y[5]: 0,0,null,0,0
      color: "#15803d"
    - name: 復元不一致・破損
      x[8]: 0.5,0.5,2.5,2.5,null,4.5,4.5,5.5
      y[8]: 0,1,1,0,null,0,1,1
      color: "#b91c1c"
  shapes[2]{type,xref,x0,x1,yref,y0,y1,fillcolor,opacity,line{width}}:
    rect,x,0.5,2.5,y domain,0,1,"#dc2626",0.12,0
    rect,x,4.5,5.5,y domain,0,1,"#dc2626",0.12,0
```

## 分岐と合流を図にする

同一の到達集合に至る方式の模式図です。狭い画面では名前付きの接続を読み取れます。

```toon
diagram:
  title: キャッシュ検査の流れ（模式）
  layout: cards
  connections: lines
  appearance: tinted
  nodes[4]:
    - id: q
      label: 検査方式
    - id: hit
      label: 結果を復元
      tone: success
    - id: miss
      label: 直接探索
      tone: info
    - id: out
      label: 厳密到達集合
  rows[3]:
    - [1]: q
    - [2]: hit,miss
    - [1]: out
  edges[4]:
    - source: q
      target: hit
      label: 保存済み
      tone: success
    - source: q
      target: miss
      label: 未保存
      style: dashed
    - source: hit
      target: out
    - source: miss
      target: out
```

### ワークフローの部分再実行

入力確認から二つの検査に分かれ、検証結果を再び統合する例です。各接続は明示した辺だけを描画します。狭い画面では既存の名前付き接続に切り替わります。

```toon
diagram:
  title: ワークフローの部分再実行（模式）
  layout: cards
  connections: lines
  appearance: tinted
  nodes[6]:
    - id: input
      label: 入力・変更確認
      tone: neutral
    - id: py
      label: Python検査
      tone: warning
    - id: js
      label: JS検査
      tone: success
    - id: rerun
      label: 関連テスト再実行
      tone: warning
      note: 影響あり・再実行
    - id: restore
      label: 検証済み結果復元
      tone: success
      note: 影響なし・再利用候補
    - id: join
      label: 検証結果の統合
  rows[4]:
    - [1]: input
    - [2]: py,js
    - [2]: rerun,restore
    - [1]: join
  edges[6]{source,target}:
    input,py
    input,js
    py,rerun
    js,restore
    rerun,join
    restore,join
  caption: 再利用は入力・依存関係・実行環境と証跡の同一性を検証できる場合に限る。実際のCI判定ではない。
```

## 分類体系と概念の関係を読む

既存の集合模式図とカード接続図を組み合わせます。以下は分類の説明用入力であり、実測・推論結果ではありません。

### 集合の5関係

```toon
panel:
  title: RCC-5の集合関係（模式）
  columns: 2
  figures[5]{"set-relation"{title,a,b,relation}}:
    一致,分類A,分類B,equal
    真部分集合,分類A,分類B,proper_subset
    真上位集合,分類A,分類B,proper_superset
    部分重複,分類A,分類B,overlap
    排他,分類A,分類B,disjoint
  caption: 非空集合の関係を明示する模式図。面積は件数を表さず、未知の所属や排他性を自動判定しません。
```

### 属性表から概念束へ

| 対象 | 弦楽器 | 電子楽器 |
| --- | --- | --- |
| アコースティックギター | ✓ | — |
| エレキギター | ✓ | ✓ |
| シンセサイザー | — | ✓ |

```toon
diagram:
  title: 概念束（模式）
  layout: cards
  connections: lines
  appearance: tinted
  nodes[4]:
    - id: all
      label: 楽器全体
      tone: neutral
      note: 対象3件
    - id: string
      label: 弦楽器
      tone: info
    - id: electronic
      label: 電子楽器
      tone: info
    - id: both
      label: エレキギター
      tone: success
      note: 両方の属性
  rows[3]:
    - [1]: all
    - [2]: string,electronic
    - [1]: both
  edges[4]{source,target}:
    all,string
    all,electronic
    string,both
    electronic,both
  caption: 表は完全な二値属性の模式例。概念束の辺は包含関係を示し、描画側ではFCAを計算しません。
```

### 分類の分割と統合

```toon
diagram:
  title: 分類体系の変遷（模式）
  layout: cards
  connections: lines
  appearance: tinted
  nodes[6]{id,label,tone,note}:
    a,分類A,neutral,変更前
    b,分類B,neutral,変更前
    c,分類C,neutral,変更前
    a1,分類A1,info,変更後
    a2,分類A2,info,変更後
    bc,分類BC,success,変更後
  rows[2]:
    - [3]: a,b,c
    - [3]: a1,a2,bc
  edges[4]{source,target,label}:
    a,a1,分割
    a,a2,分割
    b,bc,統合
    c,bc,統合
  caption: 明示した対応だけを表示。名称変更や所属移動を分割・統合と断定するものではありません。
```

### 専門分野の責務

```toon
diagram:
  title: 3つの専門体系（模式）
  layout: cards
  connections: lines
  appearance: tinted
  nodes[3]{id,label,tone,note}:
    onto,ONTO — 12分類,neutral,汎用グラフアルゴリズム
    tol,TopOntoLogy — 8分類,success,位相・構造・持続性
    too,TaxOntOy — 10分類,info,分類・所属・概念体系
  rows[2]:
    - [1]: onto
    - [2]: tol,too
  edges[2]{source,target}:
    onto,tol
    onto,too
  caption: 機能分類の設計上の整理。実装の網羅性や依存グラフの実測結果を意味しません。
```

## 時間の動きをコマ送りで読む

`terminal` は文字の画面を一コマずつ見せます。上のラベルを押すか矢印キーで、時刻を進めたり戻したりできます。勝手には動かないので、自分のペースで量の移り変わりを追えます。以下は受付の待ち行列の模式で、実測ではありません。

```toon
terminal:
  title: 受付の待ち行列（模式）
  frames[3]:
    - label: ⏱️ 0分
      lines[3]: 🟦🟦🟦🟦🟦🟦⬜⬜⬜⬜  待ち 6人,⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜  対応済み 0人,受付 → 窓口  0人/分
    - label: ⏱️ 5分
      lines[3]: 🟦🟦🟦⬜⬜⬜⬜⬜⬜⬜  待ち 3人,🟦🟦🟦⬜⬜⬜⬜⬜⬜⬜  対応済み 3人,受付 → 窓口  0.6人/分
    - label: ⏱️ 10分
      lines[3]:
        - ⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜  待ち 0人
        - text: ✅ 🟦🟦🟦🟦🟦🟦⬜⬜⬜⬜  対応済み 6人
          tone: success
          strong: true
        - 受付 → 窓口  0.6人/分
```

行は文字のままでも、`text` に `tone`（色）と `strong: true`（強調）を添えても書けます。同じ図を端末で読むと、色と太字は ANSI で出ます。

### 回路から好きな2つの量をグラフにする

「コンデンサの放電と一次の緩和」の原稿を開き、`ffss:` の直下で縦軸、`x:` の中で横軸を選びます。`label` は軸の名前、`unit` は自由に書ける単位です。値を換算するときは各軸に正の倍率 `scale` を書きます。単位名を変えるだけでは数値は変わりません。例えば秒をミリ秒で描く横軸には `unit: ms` と `scale: 1000` を指定します。

| quantity | observe | グラフの値 |
| --- | --- | --- |
| volume | 状態の名前 | 蓄積量（残高、在庫、電荷など） |
| head | 状態の名前 | ポテンシャル。容量係数が一定なら蓄積量 ÷ 容量係数。水位や電位など |
| flow | 移送経路の番号（先頭は 0） | 移送率。直前の1ステップに送り出した量 ÷ 刻み幅 |
| time | 書かない | 連続進行座標（秒・日・無次元の進行量など）。横軸専用・既定値 |
| step | 書かない | 整数の更新回数（ターン・反復・ラウンドなど）。横軸専用 |

実時間を使わないモデルは、例えば次のように指定します。

```text
  x:
    quantity: step
    label: 経過ターン
    unit: ターン
```

刻み幅が 0.5 でも3回目の更新は3ターンです。単位のない進行座標は time・step の unit を省略できます。表示の変更は計算や移送率の分母 dt を変えません。電位や水位はポテンシャルの例であり、物理法則や異なる次元間の換算を自動で推定する機能ではありません。

放電の例で縦軸を `quantity: flow`、`observe: 0`、`label: 放電電流`、`unit: µA` に変えると、各区間の平均電流（µC/秒）を読めます。横軸も `quantity: volume`、`observe: capacitor`、`label: 残留電荷`、`unit: µC` に変え、時間用の `scale` を外すと、電荷が減るにつれて電流がどう変わるかを追えます。

比較したい計算ステップは、`ffss:` の直下に `checkpoints[3]: 1,3,6` のように進行順で指定できます。表は同じ計算結果から作るため、横軸の切り替えや表示上の単位換算で別のステップを拾うことはありません。移送率を選んだときは、移送前のステップ0を指定できません。

同じ原稿は端末でも読めます。ascii_artist の `figure --to text`（色つきは `--to ansi`）に同じ図を渡すと、各コマを `── ⏱️ 5分 ──` の見出しの下に文字で並べます。

## 中心から枝分かれする地図

`tree` に `layout: branches` を書くと、題を中心に、色のついた分類と、アイコン付きの項目を並べた地図になります。中身はふつうの入れ子のリストなので、読み上げや端末の文字でも同じ順に読めます。以下はこのサイトの道具の分け方の例です。

```toon
tree:
  title: Better than Word の道具
  layout: branches
  nodes[3]:
    - label: 書く
      tone: info
      children[2]{icon,label,note}:
        📝,Markdown,本文
        🧾,TOON,図の値
    - label: 描く
      tone: accent
      children[3]{icon,label,note}:
        🔤,ascii_artist,文字の図
        📈,DRAgoWing,グラフ
        🌊,FFSS,回路の計算
    - label: 組む
      tone: success
      children[2]{icon,label,note}:
        🧩,PySaiyanWeBoo,ページ
        💾,HTML,保存
```

## 表で比べ、カードで補足する

| 観点 | 原稿に書くもの | 表示されるもの |
| --- | --- | --- |
| 本文 | 見出し・段落・リスト | 文書の流れ |
| 状態 | 名前・状態・説明 | 記号付きの一覧 |
| 関係 | 節点・辺・余白 | ラベル付きの図 |
| 補足 | 見出し・説明 | カード |

<article class="ui-card" markdown="1">

### 原稿を持ち運ぶ

文章と図の入力を、一つの Markdown ファイルで保存できます。

</article>

:::details 表示に対応していない場所では？
通常の Markdown ビューアーでは、図や数式の入力がコードとして読めます。この画面では対応する描画部品が表示に変換します。
:::

## 数式を添える

グラフの独立な閉路数を表す式です。E は辺数、V は節点数、C は連結成分数です。

```mathml
<math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>β</mi><mn>1</mn></msub><mo>=</mo><mi>E</mi><mo>−</mo><mi>V</mi><mo>+</mo><mi>C</mi></mrow></math>
```

### TeX で書く

同じ式を TeX で書くこともできます。ビルド時に MathML へ変換するので、ページに数式用の JavaScript は載りません。

```latex
\beta_1 = E - V + C, \qquad x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
```

## コードを色付きで載せる

言語名を付けたコードは、ビルド時に色を付けます。色は明るい画面と暗い画面の両方をあらかじめ持っています。

```python
def 閉路数(辺: int, 節点: int, 成分: int = 1) -> int:
    """グラフの独立な閉路数 β₁ = E − V + C。"""
    return 辺 - 節点 + 成分  # </script> もそのまま文字として表示
```

## 数式の表示例

分数・上下添字・長い数式・行列を同じネイティブMathMLで表示します。幅の狭い画面では縦に並べます。以下は表示検査用の例であり、CIの実測結果ではありません。

<div class="ui-grid rich-markdown-math-grid" markdown="1">

<article class="ui-card" markdown="1">

### 分数

```mathml
<math><mfrac><mrow><mi>a</mi><mo>+</mo><mi>b</mi></mrow><mrow><mi>c</mi><mo>+</mo><mi>d</mi></mrow></mfrac></math>
```

分子と分母の位置関係、文字の重なりを確認する例です。

</article>

<article class="ui-card" markdown="1">

### 上下添字

```mathml
<math><msub><mi>x</mi><mn>1</mn></msub><mo>+</mo><msup><mi>y</mi><mn>2</mn></msup></math>
```

添字の文字寸法と、基準文字に対する上下の配置を確認する例です。

</article>

<article class="ui-card" markdown="1">

### 長い数式

```mathml
<math><mrow><msub><mi>a</mi><mn>1</mn></msub><mo>+</mo><msub><mi>a</mi><mn>2</mn></msub><mo>+</mo><msub><mi>a</mi><mn>3</mn></msub><mo>+</mo><msub><mi>a</mi><mn>4</mn></msub><mo>+</mo><msub><mi>a</mi><mn>5</mn></msub><mo>+</mo><msub><mi>a</mi><mn>6</mn></msub><mo>+</mo><msub><mi>a</mi><mn>7</mn></msub><mo>+</mo><msub><mi>a</mi><mn>8</mn></msub><mo>+</mo><msub><mi>a</mi><mn>9</mn></msub><mo>+</mo><msub><mi>a</mi><mn>10</mn></msub><mo>+</mo><msub><mi>a</mi><mn>11</mn></msub><mo>+</mo><msub><mi>a</mi><mn>12</mn></msub><mo>+</mo><msub><mi>a</mi><mn>13</mn></msub><mo>+</mo><msub><mi>a</mi><mn>14</mn></msub><mo>+</mo><msub><mi>a</mi><mn>15</mn></msub><mo>+</mo><msub><mi>a</mi><mn>16</mn></msub><mo>+</mo><msub><mi>a</mi><mn>17</mn></msub><mo>+</mo><msub><mi>a</mi><mn>18</mn></msub><mo>+</mo><msub><mi>a</mi><mn>19</mn></msub><mo>+</mo><msub><mi>a</mi><mn>20</mn></msub><mo>+</mo><msub><mi>a</mi><mn>21</mn></msub><mo>+</mo><msub><mi>a</mi><mn>22</mn></msub><mo>+</mo><msub><mi>a</mi><mn>23</mn></msub><mo>+</mo><msub><mi>a</mi><mn>24</mn></msub><mo>+</mo><msub><mi>a</mi><mn>25</mn></msub><mo>+</mo><msub><mi>a</mi><mn>26</mn></msub><mo>+</mo><msub><mi>a</mi><mn>27</mn></msub><mo>+</mo><msub><mi>a</mi><mn>28</mn></msub><mo>+</mo><msub><mi>a</mi><mn>29</mn></msub><mo>+</mo><msub><mi>a</mi><mn>30</mn></msub><mo>+</mo><msub><mi>a</mi><mn>31</mn></msub><mo>+</mo><msub><mi>a</mi><mn>32</mn></msub></mrow></math>
```

式を縮小せず、式の領域内を横にスクロールして両端まで読みます。

</article>

<article class="ui-card" markdown="1">

### 行列

```mathml
<math><mo>(</mo><mtable><mtr><mtd><mn>1</mn></mtd><mtd><mn>2</mn></mtd><mtd><mn>3</mn></mtd></mtr><mtr><mtd><mn>4</mn></mtd><mtd><mn>5</mn></mtd><mtd><mn>6</mn></mtd></mtr></mtable><mo>)</mo></math>
```

セルの順序・行列の配置・重なりを確認する例です。

</article>

</div>

## 📏 決まりごと

- 原稿の1行目は `# ` とページの名前。道具のページはカードの名前と同じにします。
- 道具のカードの説明は70字まで。
- 図は動かさず、1枚で変化が分かる形にします（動く GIF は DRAgoWing の書き出しで別に作ります）。
- GIF 工房の残像オプションはコマを増やさず、移動が大きいコマで先端を強調します。確かめるときは GIF 工房で画像を読み込み、残像をオンにして保存します。GIF の容量は絵柄で変わり、この手引きでは自動再生しません。
- 公開している JSON（`profile.json`・`projects.json`）は `docs/intro.md` から作るので、JSON は直接直しません。

## ❓ 使い方

| 見るところ | できること |
| --- | --- |
| 🗺️ どこを直すと何が変わるか | ページごとに、直す原稿の場所が分かる |
| 🧰 道具のページを足す・作り直す | 道具を足す順番と、原稿の形 |
| 🧩 図・表・数式 | どの書き方も、原稿と出来上がりを並べてある |
| 📂 📗 → 💾 | この手引きを 📝 Better than Word で開いて書き換え、保存する |

## 💡 ヒント

```toon
hints[3]{target,title,text}:
  "#handbook table",どこを直すか,ページと、それを作る原稿の一覧です。
  "#handbook .ascii-artist-checklist",道具を足す,カード・ページ・原稿の順に1行ずつ足します。
  "#handbook pre",原稿の例,この形で書くと、すぐ下の出来上がりになります。
```

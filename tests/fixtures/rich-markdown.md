# 📝 リッチMarkdown

文章・表・図・カード・数式を、一つの Markdown 原稿から。
原稿をコピーして、必要な部分から自分の文書に使えます。

## 手順と状態を並べる

架空の申請フローを使った表示の見本です。以下の状態や数値はサンプル入力です。

```ascii-figure
{
  "schema": "ascii-artist-figure/1",
  "kind": "checklist",
  "data": {
    "title": "申請の進め方",
    "sections": [{
      "heading": "確認すること",
      "items": [
        {"label": "原稿を用意", "state": "done", "note": "説明と根拠を同じ文書にまとめる。"},
        {"label": "内容を審査", "state": "doing", "note": "関係図と表で確認する。"},
        {"label": "結果を共有", "state": "todo", "note": "原稿を渡して再利用する。"}
      ]
    }]
  }
}
```

## 関係を図で読む

長い日本語ラベルや、戻り・分岐を含む図です。
小さい画面では図の中を横に動かして読めます。

```dragowing-figure
{
  "kind": "graph",
  "args": {
    "nodes": ["a", "b", "c"],
    "edges": [["a", "b"], ["b", "a"], ["b", "c"]],
    "positions": {"a": [0, 0], "b": [3, 0], "c": [3, 2]},
    "node_labels": {"a": "申請状態ABC123長い日本語ラベル", "b": "審査", "c": "根拠"},
    "edge_labels": ["提出", "差戻し", "参照"],
    "directed": true,
    "margin": {"l": 128, "r": 48, "t": 96, "b": 80},
    "title": "申請・審査・根拠の関係"
  }
}
```

## 区間ごとの変化を比べる

同じ座標配置で系譜の関係を比較する模式図です。緑の破線は区間2で異なる関係を示します。注釈は表示専用であり、節点や辺を追加しません。

```dragowing-figure
{
  "kind": "graph",
  "args": {
    "nodes": [
      "s1r",
      "s1m",
      "s1a",
      "s1b",
      "s1c",
      "s2r",
      "s2m",
      "s2a",
      "s2b",
      "s2c",
      "s3r",
      "s3m",
      "s3a",
      "s3b",
      "s3c"
    ],
    "edges": [
      [
        "s1r",
        "s1m"
      ],
      [
        "s1m",
        "s1a"
      ],
      [
        "s1m",
        "s1b"
      ],
      [
        "s1r",
        "s1c"
      ],
      [
        "s2r",
        "s2m"
      ],
      [
        "s2m",
        "s2a"
      ],
      [
        "s2m",
        "s2c"
      ],
      [
        "s2r",
        "s2b"
      ],
      [
        "s3r",
        "s3m"
      ],
      [
        "s3m",
        "s3a"
      ],
      [
        "s3m",
        "s3b"
      ],
      [
        "s3r",
        "s3c"
      ]
    ],
    "positions": {
      "s1r": [
        0,
        3
      ],
      "s1m": [
        -0.6,
        1.5
      ],
      "s1a": [
        -1.2,
        0
      ],
      "s1b": [
        0,
        0
      ],
      "s1c": [
        1.2,
        0
      ],
      "s2r": [
        5,
        3
      ],
      "s2m": [
        4.4,
        1.5
      ],
      "s2a": [
        3.8,
        0
      ],
      "s2b": [
        5,
        0
      ],
      "s2c": [
        6.2,
        0
      ],
      "s3r": [
        10,
        3
      ],
      "s3m": [
        9.4,
        1.5
      ],
      "s3a": [
        8.8,
        0
      ],
      "s3b": [
        10,
        0
      ],
      "s3c": [
        11.2,
        0
      ]
    },
    "labels": "none",
    "edge_colors": [
      "#64748b",
      "#64748b",
      "#64748b",
      "#64748b",
      "#64748b",
      "#64748b",
      "#15803d",
      "#64748b",
      "#64748b",
      "#64748b",
      "#64748b",
      "#64748b"
    ],
    "edge_dashes": [
      "solid",
      "solid",
      "solid",
      "solid",
      "solid",
      "solid",
      "dash",
      "solid",
      "solid",
      "solid",
      "solid",
      "solid"
    ],
    "annotations": [
      {
        "x": 0.16,
        "y": 0.98,
        "text": "区間1"
      },
      {
        "x": 0.5,
        "y": 0.98,
        "text": "区間2"
      },
      {
        "x": 0.84,
        "y": 0.98,
        "text": "区間3"
      }
    ],
    "title": "区間ごとの構造（模式）"
  }
}
```

## 状態列を比較する

以下はキャッシュの説明用入力であり、実測結果ではありません。行列の値と表示ラベルを分けて扱います。

```ascii-figure
{
  "schema": "ascii-artist-figure/1",
  "kind": "panel",
  "data": {
    "title": "正常な再生成と連続MISS",
    "columns": 1,
    "figures": [
      {
        "schema": "ascii-artist-figure/1",
        "kind": "grid",
        "data": {
          "title": "正常な再生成",
          "matrix": [
            [
              0,
              1,
              0,
              1,
              0,
              1
            ]
          ],
          "items": [
            {
              "value": 0,
              "char": "M",
              "label": "MISS",
              "color": "#697589"
            },
            {
              "value": 1,
              "char": "H",
              "label": "HIT",
              "color": "#32834a"
            }
          ],
          "cell_style": "blocks",
          "show_labels": true,
          "caption": "異常候補なし"
        }
      },
      {
        "schema": "ascii-artist-figure/1",
        "kind": "grid",
        "data": {
          "title": "連続したMISS",
          "matrix": [
            [
              1,
              0,
              0,
              0,
              1,
              1
            ]
          ],
          "items": [
            {
              "value": 0,
              "char": "M",
              "label": "MISS",
              "color": "#697589"
            },
            {
              "value": 1,
              "char": "H",
              "label": "HIT",
              "color": "#32834a"
            }
          ],
          "cell_style": "blocks",
          "show_labels": true,
          "caption": "調査候補あり"
        }
      }
    ],
    "caption": "連続MISSは調査候補であり、リークの確定診断ではない。"
  }
}
```

## 分岐と合流を図にする

同一の到達集合に至る方式の模式図です。狭い画面では名前付きの接続を読み取れます。

```ascii-figure
{
  "schema": "ascii-artist-figure/1",
  "kind": "diagram",
  "data": {
    "title": "キャッシュ検査の流れ（模式）",
    "layout": "cards",
    "connections": "lines",
    "appearance": "tinted",
    "nodes": [
      {
        "id": "q",
        "label": "検査方式"
      },
      {
        "id": "hit",
        "label": "結果を復元",
        "tone": "success"
      },
      {
        "id": "miss",
        "label": "直接探索",
        "tone": "info"
      },
      {
        "id": "out",
        "label": "厳密到達集合"
      }
    ],
    "rows": [
      [
        "q"
      ],
      [
        "hit",
        "miss"
      ],
      [
        "out"
      ]
    ],
    "edges": [
      {
        "source": "q",
        "target": "hit",
        "label": "保存済み",
        "tone": "success"
      },
      {
        "source": "q",
        "target": "miss",
        "label": "未保存",
        "style": "dashed"
      },
      {
        "source": "hit",
        "target": "out"
      },
      {
        "source": "miss",
        "target": "out"
      }
    ]
  }
}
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

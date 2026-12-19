## 👋 Hello

I started in bioinformatics and moved into security and backend development. I build practical command-line and browser tools, mostly in standard-library Python. I focus on reusing tools across projects and verifying that they work together.

## 🗺️ Page

The front page is three pages of this one manuscript, split by `---`: this first page (👋, 🐦 and 🧑‍💻 the profile), then 🚀 the repositories (📦 Projects) and 🧰 the tools, each a 🎮 row of consoles swiped sideways that open their own long screens (GitHub, Pages, a tool). `layout` gives each built-in section (`profile`, `projects`, `tools`, each once, and `intro` if the 👋 above should also stand on the page) its heading (`title`, and `title_ja` when the Japanese differs) and an optional line under it (`note`, `note_ja`); a row with `source` places a reviewed `docs/*.md` (up to eight). Repository search, topic filtering, full descriptions, all GIF links and AI highlights remain available in compact disclosures; the weekly note links to its parent repository. `view` is the first display mode of the profile (`modern`, `xml-like`, `json`, `markdown`, `github-like`); ⚙️ 🎛️ switches it.

```toon
view: modern
layout[3]{id,title,title_ja,note,note_ja,source}:
  profile,🧑‍💻 Profile,🧑‍💻 プロフィール,"","",""
  projects,🚀 Repositories,🚀 リポジトリ,"Swipe sideways: each console is a public repository and opens its Pages (or GitHub).",左右にスワイプ。ゲーム機ひとつが公開リポジトリで、押すと Pages（なければ GitHub）が開きます。,""
  tools,🧰 Tools,🧰 ツール,"Swipe sideways: each console is a browser tool and opens its own screen.",左右にスワイプ。ゲーム機ひとつがブラウザの道具で、押すとその道具の画面が開きます。,""
```

## 🐦 About

The 🐦 at the foot of every page opens a card: the 👋 above (docs/intro.ja.md in Japanese) and these links (`label` is its emoji and name).

```toon
about:
  label: About
  links[4]{label,href}:
    🐙 GitHub,"https://github.com/myon-bioinformatics"
    🔆 lit.link,"https://lit.link/myon123"
    🌳 Linktree,"https://linktr.ee/myon123"
    🐦 X (Twitter),"https://twitter.com/myonitbusiness"
```

## 🧑‍💻 Profile

Headline, about, links, skills, career and current focus for the Profile section. `profile.json` is written from this table (`scripts/project_pages.py --refresh-lock`); the parent repository's `sync_readme.py` reads that file, so its URL and shape stay as they are. Skill levels follow [docs/skills.md](skills.md).

```toon
profile:
  name: myon-bioinformatics
  headline: "Practical tools for security, backend development, and data analysis"
  about: "Bioinformatics was my starting point. My background includes genomic data pipelines, network security tooling, and backend development."
  motto: "I build practical tools and templates you can run today."
  links:
    github: "https://github.com/myon-bioinformatics"
    twitter: "https://twitter.com/myonitbusiness"
    litlink: "https://lit.link/myon123"
    linktree: "https://linktr.ee/myon123"
    portfolio: "https://myon-bioinformatics.github.io/"
  skills[3]:
    - category: Languages
      items[5]:
        - name: Python
          level: 90
        - name: Node.js
          level: 70
        - name: Bash
          level: 70
        - name: TypeScript
          level: 45
        - name: Go
          level: 35
    - category: Domain
      items[4]:
        - name: Bioinformatics
          level: 85
        - name: "Network Security"
          level: 75
        - name: "Backend / API"
          level: 65
        - name: "GUI / Desktop"
          level: 80
    - category: "Tools & Infra"
      items[7]:
        - name: "Linux / CLI"
          level: 85
        - name: Docker
          level: 60
        - name: AWS
          level: 70
        - name: Azure
          level: 70
        - name: "Git / GitHub"
          level: 80
        - name: "Wireshark / Scapy / Ghidra"
          level: 70
        - name: "Flutter / Dart"
          level: 60
  career[5]:
    - year: "2020"
      title: "Started Bioinformatics"
      desc: "Began working with genomic data pipelines and sequence analysis tools."
    - year: "2021"
      title: "Python GUI Tooling"
      desc: "Built beginner-friendly GUI wrappers for network security tools (Nmap, Scapy)."
    - year: "2022"
      title: "Security / Backend Focus"
      desc: "Shifted focus toward security tooling and backend service development."
    - year: "2023"
      title: "Multi-language Engineering"
      desc: "Expanding into Go and TypeScript for backend APIs and developer tooling."
    - year: "2026–"
      title: "Single-file Tools & Verified Workflows"
      desc: "Building standard-library Python tools shared across repositories, cross-browser verification in CI, LLM/MCP tool-call experiments, and question-driven baseball data analysis."
  currentFocus[5]: "Single-file, standard-library Python tools shared across repositories (gh_identity, xprobe, yourself, cli_args, markdown)","Question-driven baseball data analysis (Aoi and its subprojects)","Cross-browser verification with Playwright and CI evidence (BrowserTestKit)","Cross-runtime capability integration, summoning the tools you need (MAKIMONO), and document conversion (Ironmate)","DNA / protein sequence search and analysis (SciSeqInfSuites)"
```

---

## 📦 Projects

Curated descriptions, extra topics and the emoji on each 🚀 console's screen (`name`, `desc`, `topics`, `emoji`; a recorded GIF demo of the repository takes the screen when there is one). Membership and URLs come from the GitHub catalog (`api/repos.json`); `projects.json` is written from this table (`scripts/project_pages.py --refresh-lock`). The optional `project_labels` table gives a console a short name (full names, descriptions and topics stay in Repository details, not on the shelf); canonical names and public JSON remain unchanged.

```toon
projects[21]:
  - name: SciSeqInfSuites
    emoji: 🧬
    desc: "Standard-library Python CLI for DNA and protein sequences: finds patterns whose front and back are fixed while the spacer in between varies, and writes CSV/JSONL. Also reads FASTA/FASTQ/GenBank, compares and translates sequences, gives RNA-fold and protein hints, and fetches from NCBI/PDB. CI-tested on Python 3.12–3.14."
    topics[4]: bioinformatics,dna,protein,cli
  - name: Aoi
    emoji: ⚾
    desc: "Baseball (NPB) research framework that looks for better questions rather than answers: starting from unexplained long-term outcomes, it observes, measures and tests the limits of models, metrics and evaluation. Parent of the six research subprojects below (git subtree)."
    topics[3]: baseball,research,statistics
  - name: QueRyu
    emoji: 📥
    desc: "Reproducible, polite fetching of NPB pages with conditional-GET caching and provenance, used to build observation datasets for Aoi."
    topics[3]: baseball,data-acquisition,reproducibility
  - name: BlueProbe
    emoji: 🔍
    desc: "Observes and extracts the HTML/CSS/DOM structure of NPB pages before any interpretation (observe first, interpret later)."
    topics[3]: baseball,html,data-extraction
  - name: SakAnalytics
    emoji: 📈
    desc: "Team-season metrics, remaining-game and clinch magic-number simulation, and synthetic-league experiments from NPB game records."
    topics[3]: baseball,simulation,statistics
  - name: PythDRagoras
    emoji: 📐
    desc: "Treats explanations as propositions and tests them against counterexamples, with rule search and sensitivity analysis for NPB outcomes."
    topics[3]: baseball,hypothesis-testing,rule-search
  - name: DRAgoWing
    emoji: 🐉
    desc: "Renders research records as Plotly.js HTML reports and proposition tables from one standard-library file, with optional SVG drawn by the parent's standard-library plotly_min (no browser) and no Python plotting libraries."
    topics[3]: baseball,visualization,plotly
  - name: NagoyAction
    emoji: 🏭
    desc: "Defines a research pipeline once in TOML and runs it with the same standard-library command locally and on GitHub Actions, with run receipts, Markdown link checks and publication gates."
    topics[3]: pipeline,github-actions,reproducibility
  - name: gh_identity
    emoji: 🐙
    desc: "Single-file, standard-library Python interface over the GitHub CLI for observing repositories, pull requests, checks and workflow runs, with explicit identity and bounded output."
    topics[3]: github,cli,single-file
  - name: xprobe
    emoji: 🧪
    desc: "Single-file, standard-library toolkit for text search, boundary-case probing and failure-oriented test support, including convention-driven discovery of files and production symbols."
    topics[3]: testing,cli,single-file
  - name: yourself
    emoji: 🪪
    desc: "Single-file, standard-library tool that reports host, OS and runtime facts read-only, as concise copyable text for troubleshooting and AI context."
    topics[3]: diagnostics,cli,single-file
  - name: cli_args
    emoji: ⌨️
    desc: "Single-file, standard-library toolkit for reusable CLI argument definitions, validation, command construction, execution and JSON/text output."
    topics[3]: cli,validation,single-file
  - name: markdown
    emoji: 📝
    desc: "Lightweight, function-focused Markdown utilities built with the Python standard library only."
    topics[3]: markdown,library,single-file
  - name: ascii_artist
    emoji: 🎨
    desc: "Python utilities for ASCII art generation, conversion, layout and text-based diagrams. CI-tested on Python 3.12–3.14."
    topics[3]: ascii-art,diagram,single-file
  - name: Err-o-RoadRunner
    emoji: 🧯
    desc: "Error-triggered triage for Python, Node and CI failures: does nothing until something fails, then prints FOUND / NOT FOUND / HINT reports. Python standard library only."
    topics[3]: debugging,ci,cli
  - name: nvd_nist_known_vulns
    emoji: 🛡️
    desc: "Single-file, standard-library client for the NVD CVE API 2.0: fetches known vulnerabilities for CPE 2.3 names and emits deterministic JSON Lines. CI-tested on Python 3.12–3.14."
    topics[3]: security,cve,cli
  - name: BrowserTestKit
    emoji: 🌐
    desc: "Cross-browser testing reference kit: Playwright Node and Python lanes on Chromium, Firefox and WebKit (desktop and mobile), screenshot evidence and OS/browser matrices on GitHub Actions, plus standard-library engineering utilities."
    topics[3]: playwright,cross-browser,testing
  - name: PySaiyanWeBoo
    emoji: 🧩
    desc: "One standard-library Python module that builds the shared CSS themes, UI components and small browser modules for the static pages of these projects (all kept as Python data, build-free), including layout presets that switch without reloading."
    topics[3]: css,ui-components,static-site
  - name: MAKIMONO
    emoji: 📜
    desc: Cross-runtime capability integration. Summon the tools you need.
    topics[3]: llm,mcp,open-webui
  - name: Ironmate
    emoji: 🛠️
    desc: "Python toolkit for converting documents and images: a Markdown-to-PPTX pipeline, text and color editing of existing PPTX, browser-based Image Studio and Slide Studio, and pixel-grid art prototypes."
    topics[3]: pptx,markdown,image
  - name: TalkCompress
    emoji: 🗜️
    desc: "Experiments in short expressions that keep their meaning for a given reader: which shared knowledge or rules make them understandable. Measures characters, UTF-8 bytes and LLM tokens across shared machine-to-machine rulebooks, human-readable shorthand and multilingual layers."
    topics[4]: llm,compression,tokenizer,multilingual
project_labels[20]{name,label}:
  SciSeqInfSuites,SSIS
  PySaiyanWeBoo,PSWB
  FluidFullSpeedSimulation,FFSS
  BrowserTestKit,BTK
  OneLaunchNumerousModules,OLNM
  Err-o-RoadRunner,EoRR
  nvd_nist_known_vulns,NVD
  myon-bioinformatics,myon
  myon-bioinformatics.github.io,Portfolio
  DRAgoWing,DRAW
  MAKIMONO,makimono
  ascii_artist,ASCIIart
  CaChereCyCle,CaChere
  gh_identity,gh_id
  NagoyAction,NagoyAct
  OnTautoLogy,OnTauto
  PythDRagoras,PythDR
  SakAnalytics,SakAna
  TalkCompress,TalkComp
  TopOntoLogy,TopOnto
```

---

## 🧰 Tools

The 🧰 Tools cards, in shelf order: `title` (an emoji, then its one name), `text` and `text_en` (70 characters at most). A row with `in` is a tool held by that card (its own #panel, switched by the shared group controls). The shelf, Tools Home and Door show one entry per subproject; the first held view is the entrance, and the others remain accessible inside it. `words` are each name in 🌐's other languages (a row with no `tool` is the site's own: 開く, the header's skip link, a repository's 🎥 Pages and the weekly changes; 💾 📂's MusicXML words are the 🎵 music studio page's). `site` is what the one 🧰 screen says of itself (`about`, its home-screen `label`), a card picture's line when its page could not be recorded, and README's table (`readme` heading, `this_site`). Every tool is a page in `pages` with the repositories it is made from (`from`): its page is the one of this manuscript under the card's `# ` title (after a `---` line), then prose and figures (`gather:` fills in what the notes hold). A tool that is a working app also has a row in `scripts/front_page.py` (`WIRING`: `make` or `build`, saves, links), and its manuscript says where the app sits with one `app: <id>` fence, its words around it; any other page is the manuscript alone, so making or remaking it touches no Python. 🪐 gets its internal area names and sample routes from the world, not extra shelf entries. 📗 書き方の手引き (its page below) shows how to write each part.

```toon
tools[15]{id,in,title,text,text_en}:
  documents,"",📝 文書生成工房,"",""
  better-than-word,documents,📝 Better than Word,文章・表・図・数式を Markdown＋TOON で打って表示。📂 と 💾 に同じ形式が並び、Base64 もそろう。,"Write prose, tables, diagrams, and math in Markdown+TOON; open and save the same formats, Base64 included."
  handbook,documents,📗 書き方の手引き,原稿の書き方と出来上がりを並べた手引き。どのページをどの原稿で直すかも一覧に。,Sources beside results and which manuscript makes each page.
  maps,"",📍 地図URL・座標ピン留め,実在の緯度・経度から Apple Maps と Google Maps の URL を作り、地点をピン留め・共有。,"Build Apple Maps and Google Maps URLs from real coordinates, then pin and share locations."
  worlds,"",🪐 仮想・拡張エリア,緯度・経度ではなく、歩いて回る空間。,Walkable virtual spaces beyond coordinates.
  slide-studio,"",📽️ 画像・スライド工房,画像とスライドを1画面で編集し、PNG・SVG・PPTX に出力。,"Edit images and slides in one view; export to PNG, SVG, or PPTX."
  simplex-cells,"",🧮 表作成工房,セルの数値・数式を編集。表を保存・コピーし、ヒートマップをプレビュー。,"Edit cells and formulas, save or copy tables, and preview a heatmap."
  model-studio,"",🧊 3D工房,頂点と三角形の面を編集して立体を回転・拡大。Plotly のメッシュを TOON・JSON で開き、TOON 原本で保存。,"Edit vertices and triangular faces, rotate and zoom the model, open Plotly mesh TOON or JSON and save it as a TOON original."
  chat,"",💬 横断チャット,Markdown・ASCII アート・圧縮・索引・🧯 triage・🔌 MCP・🧾 テスト結果の相談を Python と 🤖 LLM で。,"Cross-repo chat for Markdown, ASCII art, compression, search, triage, MCP, and test results with Python and LLMs."
  motion,"",🎬 動画・GIF工房,Markdown＋TOON の原稿の見出しと図をコマに。読み上げ・効果音と組み、GIF・WebM を端末の中で。,"Turn a Markdown+TOON manuscript's headings and figures into frames, time them with speech, SFX and images, then make a GIF or WebM locally."
  simulation,"",🪄 4次元ポケットシミュレーション,槽と弁の回路で薬・原子核・熱・炭素を並べ、熱拡散・三体・ブラウン運動・森林火災・うなりをその場で動かす。,"Tank-and-valve circuits side by side, plus heat, three bodies, random walks, forest fire and beats live."
  listen,"",🎵 音楽スタジオ,歌詞・コード進行・曲順を組んで作曲。4 種の試験音を無加工・LPF・HPF・BPF で聴き比べる。,"Compose with lyrics, chord progressions, and song order; compare 4 test tones raw or with LPF, HPF, and BPF."
  molecule,"",⚛️ 分子ビューア,PDB・mmCIF・SDF・XYZ か PDB ID の原子を 3Dmol で回し、📏 SSIS が距離を数え図に。ファイルは端末の中だけ。,Rotate PDB/mmCIF/SDF/XYZ structures in 3Dmol and measure atomic contacts with SSIS locally in your browser.
  pyramid-sort-wave,"",🔺 ピラミッドソート・ウェーブ,280本の虹色バーを9種のソートでピラミッドに並べ、完了の白い波を流す。,"Sort 280 rainbow bars into a pyramid with 9 algorithms, then sweep a white completion wave."
  etch-sketch,"",✏️ バーチャル・マジックスケッチ,左右2つのダイヤルで横・縦に線を引き、🫨 振るとアルミ粉が戻って消える。,"Two dials draw X and Y lines; shake to recoat the powder and erase."
words[20]{tool,ja,en,fr,es,pt,ar,zh,ru,id,de,sw}:
  documents,文書生成工房,Document tools,Outils de documents,Herramientas de documentos,Ferramentas de documentos,أدوات المستندات,文档工具,Инструменты для документов,Alat dokumen,Dokumentwerkzeuge,Zana za hati
  better-than-word,Better than Word,Better than Word,Better than Word,Better than Word,Better than Word,Better than Word,Better than Word,Better than Word,Better than Word,Better than Word,Better than Word
  handbook,書き方の手引き,Writing guide,Guide de rédaction,Guía de redacción,Guia de escrita,دليل الكتابة,写作指南,Руководство по написанию,Panduan menulis,Schreibleitfaden,Mwongozo wa kuandika
  maps,地図URL・座標ピン留め,Map URLs & coordinate pins,URL de carte et épingles de coordonnées,URL de mapa y chinchetas de coordenadas,URL de mapa e alfinetes de coordenadas,روابط الخرائط ودبابيس الإحداثيات,地图 URL 与坐标图钉,URL карт и метки координат,URL peta dan penanda koordinat,Karten-URLs und Koordinaten-Pins,URL za ramani na pini za kuratibu
  worlds,仮想・拡張エリア,Virtual & extended areas,Espaces virtuels et étendus,Áreas virtuales y extendidas,Áreas virtuais e estendidas,مناطق افتراضية وموسّعة,虚拟与扩展区域,Виртуальные и расширенные области,Area virtual dan perluasan,Virtuelle und erweiterte Bereiche,Maeneo pepe na yaliyopanuliwa
  slide-studio,画像・スライド工房,Image & slide studio,Atelier image et diapositive,Taller de imágenes y diapositivas,Estúdio de imagens e slides,استوديو الصور والشرائح,图像和幻灯片工坊,Студия изображений и слайдов,Studio gambar dan slide,Bild- und Folienstudio,Studio ya picha na slaidi
  simplex-cells,表作成工房,Table studio,Atelier de tableaux,Taller de tablas,Estúdio de tabelas,استوديو الجداول,表格工坊,Студия таблиц,Studio tabel,Tabellenwerkstatt,Studio ya jedwali
  model-studio,3D工房,3D studio,Atelier 3D,Taller 3D,Estúdio 3D,استوديو ثلاثي الأبعاد,3D 工坊,3D-студия,Studio 3D,3D-Werkstatt,Studio ya 3D
  chat,横断チャット,Cross-repo chat,Chat inter-dépôts,Chat entre repositorios,Chat entre repositórios,دردشة عبر المستودعات,跨仓库聊天,Чат по всем репозиториям,Obrolan lintas repo,Repo-übergreifender Chat,Gumzo la hazina zote
  chat,テスト結果,Test results,Résultats de tests,Resultados de pruebas,Resultados de testes,نتائج الاختبار,测试结果,Результаты тестов,Hasil pengujian,Testergebnisse,Matokeo ya majaribio
  motion,動画・GIF工房,Video & GIF studio,Atelier vidéo et GIF,Taller de vídeo y GIF,Estúdio de vídeo e GIF,استوديو الفيديو وGIF,视频与 GIF 工坊,Студия видео и GIF,Studio video & GIF,Video- und GIF-Werkstatt,Studio ya video na GIF
  simulation,4次元ポケットシミュレーション,4D Pocket Simulation,Simulation de poche 4D,Simulación de bolsillo 4D,Simulação de bolso 4D,محاكاة الجيب رباعية الأبعاد,四次元口袋模拟,Карманная симуляция 4D,Simulasi Saku 4D,4D-Taschensimulation,Uigaji wa Mfukoni wa 4D
  listen,音楽スタジオ,Music studio,Studio de musique,Estudio de música,Estúdio de música,استوديو الموسيقى,音乐工作室,Музыкальная студия,Studio musik,Musikstudio,Studio ya muziki
  molecule,分子ビューア,Molecule viewer,Visionneuse de molécules,Visor de moléculas,Visualizador de moléculas,عارض الجزيئات,分子查看器,Просмотр молекул,Penampil molekul,Molekülbetrachter,Kitazamaji cha molekuli
  pyramid-sort-wave,ピラミッドソート・ウェーブ,Pyramid Sort Wave,Pyramid Sort Wave,Pyramid Sort Wave,Pyramid Sort Wave,موجة فرز الهرم,金字塔排序波,Волна пирамидальной сортировки,Pyramid Sort Wave,Pyramid Sort Wave,Pyramid Sort Wave
  etch-sketch,バーチャル・マジックスケッチ,Virtual Etch A Sketch,Etch A Sketch virtuel,Etch A Sketch virtual,Etch A Sketch virtual,لوحة الرسم السحرية الافتراضية,虚拟神奇画板,Виртуальный волшебный экран,Etch A Sketch virtual,Virtuelle Zaubertafel,Etch A Sketch pepe
  "",開く,Open,Ouvrir,Abrir,Abrir,افتح,打开,Открыть,Buka,Öffnen,Fungua
  "",本文へ移動,Skip to content,Aller au contenu,Saltar al contenido,Ir para o conteúdo,انتقل إلى المحتوى,跳到主要内容,Перейти к содержимому,Langsung ke konten,Zum Inhalt springen,Nenda kwenye maudhui
  "",🎥 {0} の Pages,🎥 {0} Pages,🎥 Pages de {0},🎥 Pages de {0},🎥 Pages de {0},🎥 Pages {0},🎥 {0} 的 Pages,🎥 Pages {0},🎥 Pages {0},🎥 Pages von {0},🎥 Pages za {0}
  "",週次差分,Weekly changes,Changements hebdomadaires,Cambios semanales,Mudanças semanais,التغييرات الأسبوعية,每周变更,Еженедельные изменения,Perubahan mingguan,Wöchentliche Änderungen,Mabadiliko ya kila wiki
pages[14]{tool,from}:
  better-than-word,markdown ascii_artist DRAgoWing Ironmate PySaiyanWeBoo myon-bioinformatics
  handbook,markdown ascii_artist DRAgoWing PySaiyanWeBoo
  maps,PySaiyanWeBoo
  worlds,PySaiyanWeBoo OnTautoLogy
  slide-studio,PySaiyanWeBoo Ironmate
  simplex-cells,DRAgoWing Ironmate PySaiyanWeBoo
  model-studio,MAKIMONO PySaiyanWeBoo
  chat,markdown ascii_artist cli_args xprobe TalkCompress MAKIMONO Err-o-RoadRunner PySaiyanWeBoo
  motion,markdown DRAgoWing MAKIMONO PySaiyanWeBoo
  simulation,FluidFullSpeedSimulation MAKIMONO PySaiyanWeBoo
  listen,SciSeqInfSuites DRAgoWing PySaiyanWeBoo
  molecule,MAKIMONO SciSeqInfSuites DRAgoWing PySaiyanWeBoo
  pyramid-sort-wave,PySaiyanWeBoo
  etch-sketch,PySaiyanWeBoo FluidFullSpeedSimulation DRAgoWing SciSeqInfSuites
site:
  about: myon-bioinformatics の道具を 1 つの画面で。🚪 で道具を選び、🏠 で一覧へ。
  label: 🧰 道具
  not_recorded: このページはまだ撮れていません。次の公開で撮り直します。
  this_site: このサイト
  readme[5]: 🏷️ 道具,📝 説明,🛠️ 組み立てる場所,🧩 部品の提供元,🔗 開く
```

## ❓ 使い方

トップと 🧰 Tools の 🏠 の使い方です。

| 操作 | できること |
| --- | --- |
| 🗒️ | このページの節へ |
| 🏠 の一覧 | 🧰 Tools では、道具の名前を押すとその道具の画面へ |
| 🚪 | 下の一覧から、ほかの道具やページへ |
| 💬 | どのページからでも、道具やリポジトリのことを聞ける |
| 🐦 | どのページでも、下の 🐦 で自己紹介とリンク（GitHub・X など）が開く |
| ❓ 💡 | どのページでも、そのページの使い方とヒントがここに出る |

## 💡 ヒント

```toon
hints[4]{target,title,text}:
  ".ui-chrome [data-menu=spots] > summary",🗒️ このページの中,ページの目次（見出し）が並び、押すとそこへ移ります。
  ".ui-chrome [data-menu=chat] > summary",💬 チャット,道具やリポジトリのことを聞けます。
  "#door",🚪 ほかのページへ,ここから、ほかの道具やページへ移れます。
  ".ui-door-card-open",🐦 自己紹介,作った人のメッセージと、GitHub・X などへのリンクが開きます。
```

---

# 📝 Better than Word

最初に仕上がりを表示します。「✍️ Markdown 原稿を編集」を開くと、Markdown＋TOON を直しながら、右側（狭い画面では下側）で仕上がりを確認できます。📂 の「📗 書き方の手引き」に原稿と出来上がりを並べてあります。

```toon
app: better-than-word
```

## ❓ 使い方

| 操作 | 場所 | できること |
| --- | --- | --- |
| 🔍 | 原稿の上 | 仕上がり・改ページプレビュー・中間データ（ブロック・HTML・見出しとリンク・Base64）を切り替える |
| 📂 | サイド | 📗 手引きと 📚 解説ノートを開く。Markdown・Word・HTML・CSV・JSON・TXT・データ・コード・Base64 を読み込む |
| 💾 | サイド | 📂 と同じ並びで保存し、PowerPoint・Excel にも書き出す |
| 📋 | サイド | 原稿や中間データをコピー |

HTML は貼っても読み込めます（見出し・本文・表・リンクを Markdown に）。Base64 は 📂 で元のファイルに戻し、🔍 で SHA-256 と並べて確かめます。原稿は端末の中で描き、どこにも送りません。

### HTMLをページに分けて保存する

チャットを開かなくても、次の3コマで手順を確認できます。

```toon
frames:
  title: 改ページHTMLの保存
  guide: true
  frames[3]:
    - label: 区切りを入れる
      ui-mock:
        parts[1]:
          - kind: input
            text: "---"
      note: 前後を空行にして「---」だけの行を入れます。通常のプレビューでは水平線です。
    - label: 保存形式を選ぶ
      ui-mock:
        parts[1]:
          - kind: chip
            text: 💾 → HTML（---で改ページ）
      note: サイドの 💾 から「HTML（---で改ページ）」を選ぶと、HTMLを1ファイルで保存できます。
    - label: 保存したHTMLを開く
      ui-mock:
        parts[1]:
          - kind: text
            text: markdown-pages.html
      note: 保存したファイルを開き、区切りの後が次のページに移ったことを確かめます。
```

### 画像とスライドを原稿に入れる

次の原稿を貼り、🔍 で「改ページプレビュー」を選ぶと、1ページ目に画像、2ページ目にスライドが2枚並びます。仕上がりで水平線になる `---` が、保存するHTMLと同じ位置でページを区切ります。コード内の `---` は区切りません。サイトや工房の説明にも、同じ `scene` と `slides` のブロックを置くと、公開時に図が入ります。

````markdown
```toon
scene:
  width: 320
  height: 180
  layers[1]{id,kind,x,y,w,h,text,fontSize,fill}:
    title,text,24,60,272,60,観測記録,28,"#194566"
```

---

```toon
slides[2]:
  - width: 320
    height: 180
    layers[1]{id,kind,x,y,w,h,text,fontSize,fill}:
      a,text,24,60,272,60,変更前,28,"#194566"
  - width: 320
    height: 180
    layers[1]{id,kind,x,y,w,h,text,fontSize,fill}:
      b,text,24,60,272,60,変更後,28,"#157047"
```
````

画像・スライド工房と同じレイヤーを使います。背景は既定で白です。PNGを入れる場合は `kind` を `image` にし、文字用の3列を `src` に替え、`"data:image/png;base64,…"` を指定します。外部画像は読み込みません。

`slides[n]` は同じ寸法で1〜20枚です。`scene` と `slides` には、原稿の読込上限（UTF-8で16 MiB）まで、PNGを含む大きなブロックを使えます。その他のTOONは1ブロック65,536バイトまでです。警告の下に残ったブロックを原稿側で直すと、再び描かれます。再編集するにはMarkdownまたはBase64（復号後16 MiBまで）、表示用には改ページHTMLを保存してください。

## 💡 ヒント

```toon
hints[3]{target,title,text}:
  "#rich-markdown-workspace",原稿,✍️ を開いて Markdown＋TOON を直すと、仕上がりも変わります。閉じると仕上がりを広く表示します。
  "#rich-markdown-layer",🔍 プレビュー・中間データ,改ページプレビューでHTMLの区切りを確認できます。ブロック・HTML・見出しとリンク・Base64 も見られます。
  "#rich-markdown-preview",仕上がり,描けた形です。💾 で Markdown・Word・HTML などに保存できます。
```

---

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
        1. カードを足す,done,docs/site.md の 🧰 Tools の tools に1行（id・名前・説明）。words に訳語の1行。
        2. ページを足す,done,同じ TOON の pages に1行（id・作りに使ったリポジトリ）。
        3. 原稿を書く,done,docs/site.md の最後に --- の行と「# 」とカードの名前の行を足し、あとは文章と toon フェンス。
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
msub [mi: β, mn: 1]
mo: =
mi: E
mo: −
mi: V
mo: +
mi: C
```

タグを1行に1つずつ字下げで書いています（書き方は下の 🌳 にあります）。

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

分数・上下添字・長い数式・行列を同じネイティブMathMLで表示します。原稿はタグを1行ずつ書く形です。幅の狭い画面では縦に並べます。以下は表示検査用の例であり、CIの実測結果ではありません。

<div class="ui-grid rich-markdown-math-grid" markdown="1">

<article class="ui-card" markdown="1">

### 分数

```mathml
mfrac
  mrow [mi: a, mo: +, mi: b]
  mrow [mi: c, mo: +, mi: d]
```

分子と分母の位置関係、文字の重なりを確認する例です。

</article>

<article class="ui-card" markdown="1">

### 上下添字

```mathml
msub [mi: x, mn: 1]
mo: +
msup [mi: y, mn: 2]
```

添字の文字寸法と、基準文字に対する上下の配置を確認する例です。

</article>

<article class="ui-card" markdown="1">

### 長い数式

```mathml
<math><mrow><msub><mi>a</mi><mn>1</mn></msub><mo>+</mo><msub><mi>a</mi><mn>2</mn></msub><mo>+</mo><msub><mi>a</mi><mn>3</mn></msub><mo>+</mo><msub><mi>a</mi><mn>4</mn></msub><mo>+</mo><msub><mi>a</mi><mn>5</mn></msub><mo>+</mo><msub><mi>a</mi><mn>6</mn></msub><mo>+</mo><msub><mi>a</mi><mn>7</mn></msub><mo>+</mo><msub><mi>a</mi><mn>8</mn></msub><mo>+</mo><msub><mi>a</mi><mn>9</mn></msub><mo>+</mo><msub><mi>a</mi><mn>10</mn></msub><mo>+</mo><msub><mi>a</mi><mn>11</mn></msub><mo>+</mo><msub><mi>a</mi><mn>12</mn></msub><mo>+</mo><msub><mi>a</mi><mn>13</mn></msub><mo>+</mo><msub><mi>a</mi><mn>14</mn></msub><mo>+</mo><msub><mi>a</mi><mn>15</mn></msub><mo>+</mo><msub><mi>a</mi><mn>16</mn></msub><mo>+</mo><msub><mi>a</mi><mn>17</mn></msub><mo>+</mo><msub><mi>a</mi><mn>18</mn></msub><mo>+</mo><msub><mi>a</mi><mn>19</mn></msub><mo>+</mo><msub><mi>a</mi><mn>20</mn></msub><mo>+</mo><msub><mi>a</mi><mn>21</mn></msub><mo>+</mo><msub><mi>a</mi><mn>22</mn></msub><mo>+</mo><msub><mi>a</mi><mn>23</mn></msub><mo>+</mo><msub><mi>a</mi><mn>24</mn></msub><mo>+</mo><msub><mi>a</mi><mn>25</mn></msub><mo>+</mo><msub><mi>a</mi><mn>26</mn></msub><mo>+</mo><msub><mi>a</mi><mn>27</mn></msub><mo>+</mo><msub><mi>a</mi><mn>28</mn></msub><mo>+</mo><msub><mi>a</mi><mn>29</mn></msub><mo>+</mo><msub><mi>a</mi><mn>30</mn></msub><mo>+</mo><msub><mi>a</mi><mn>31</mn></msub><mo>+</mo><msub><mi>a</mi><mn>32</mn></msub></mrow></math>
```

式を縮小せず、式の領域内を横にスクロールして両端まで読みます。この例は生のタグのまま書いています（どちらでも書けます）。

</article>

<article class="ui-card" markdown="1">

### 行列

```mathml
mo: (
mtable
  mtr
    mtd [mn: 1]
    mtd [mn: 2]
    mtd [mn: 3]
  mtr
    mtd [mn: 4]
    mtd [mn: 5]
    mtd [mn: 6]
mo: )
```

セルの順序・行列の配置・重なりを確認する例です。

</article>

</div>

## 🌳 タグを1行ずつ書く（MathML・SVG などの XML）

`mathml` フェンスは、生のタグのほかに、タグを1行に1つずつ字下げで書く形も読めます。いちばん外の `math` は省けます。この書き方は Ironmate の XML 処理にあるので、SVG やほかの XML も同じ形で書けます。

| 原稿の行 | 意味 |
| --- | --- |
| `mfrac` | 子を持つタグ。子は次の行から字下げして書く |
| `mi: x` | 中身が文字だけのタグ |
| `msub [mi: a, mn: 1]` | 子を1行に並べる（`,` と `]` を含む文字は `"…"` で囲む） |
| `math display=block` | 属性は `名前=値`。空白を含む値は `"…"` |
| `\| 文字`・`"文字"` | タグとタグのあいだに置く文字 |
| `# メモ` | 行ごとのコメント |

````markdown
```mathml
mfrac
  mrow [mi: a, mo: +, mi: b]
  mi: c
```
````

```mathml
mfrac
  mrow [mi: a, mo: +, mi: b]
  mi: c
```

字下げは空白だけで、深さをそろえます。間違えると「何行目の何が変か」が出ます。手元の XML とこの形は、`python -S ironmate.py xml to-nested 式.xml`（XML → 1行ずつ）と `xml from-nested 式.txt`（その逆）で行き来できます。

## 🧰 書ける部品の一覧（総動員）

いま原稿に書けるものを、ひと通り並べました。`toon` フェンスの最初のキーが種類の名前です（`card-board:` のように `-` を含む名前もそのまま書けます）。どれも文字の図や表としてターミナルにも出ます。数字や文字はすべて見本です。

### ✏️ 文字で組む図（ascii_artist）

#### `algorithm`：疑似コード（字下げ・注目行つき）

```toon
algorithm:
  title: 二分探索
  input: 昇順の配列 a と 探す値 x
  output: x の位置（なければ -1）
  lines[6]{indent,text,mark}:
    0,lo ← 0、hi ← 長さ − 1,""
    0,lo ≤ hi のあいだ繰り返す,""
    1,mid ← (lo + hi) ÷ 2,hot
    1,a[mid] = x なら mid を返す,""
    1,a[mid] < x なら lo ← mid + 1、そうでなければ hi ← mid − 1,""
    0,-1 を返す,""
```

#### `axis`：1本の数直線に区間と目印を並べる

```toon
axis:
  title: 室温の目安
  min: 10
  max: 35
  ticks: 6
  rows[2]:
    - label: 快適
      segments[1]{from,to,tone}:
        20,26,success
      markers[1]{value,label,symbol,tone}:
        23,いま,dot,info
    - label: 暑い
      segments[1]{from,to,tone}:
        28,35,danger
```

#### `bento`：タイルを並べたダッシュボード風の枠

```toon
bento:
  title: 今週のふりかえり
  columns: 4
  cards[3]{id,label,tone,col_span,row_span}:
    done,✅ 完了 12件,success,2,1
    wip,🔄 進行中 3件,info,1,1
    risk,⚠️ 遅れ 1件,warning,1,1
```

#### `bits`：ビット列・バイト列の区切り図

```toon
bits:
  title: 8ビットの内訳
  columns: 8
  rows[1]:
    - label: 値 0xA5
      cells[8]{text,tone}:
        "1",info
        "0",info
        "1",info
        "0",info
        "0",success
        "1",success
        "0",success
        "1",success
  spans[2]{from,to,label,tone}:
    1,4,上位ニブル,info
    5,8,下位ニブル,success
```

#### `card-board`：カードを並べた一覧ボード（凡例・バッジつき）

```toon
card-board:
  title: 公開前チェック
  columns: 2
  legend[2]{key,label,tone,mark}:
    ok,済み,success,✓
    ng,要対応,danger,■
  cards[2]:
    - id: secrets
      title: 秘密情報
      badge: 済み
      badge_tone: success
      lines[1]{text,tone}:
        .env は履歴にない,plain
    - id: license
      title: ライセンス
      badge: 要対応
      badge_tone: danger
      lines[1]{text,tone}:
        LICENSE ファイルが未作成,warn
```

#### `chat-scene`：チャット画面風の会話

```toon
chat-scene:
  title: 道案内
  cast[1]{id,name,icon}:
    guide,案内係,🧭
  messages[3]{who,text}:
    you,名古屋駅から栄まではどう行けばいい？
    guide,地下鉄東山線で2駅、約5分です。
    you,ありがとう！
```

#### `compare`：2つを左右に並べて比べる

```toon
compare:
  title: 書き方の比較
  sides[2]{label,tone,verdict,body{text}}:
    Before,danger,読みにくい,ボタン配置で時刻を切り替える
    After,success,すっきり,x軸の範囲をドラッグで動かす
```

#### `flow`：入力から手順へ流れるカード

```toon
flow:
  title: 記事を公開するまで
  sources_label: 素材
  sources[2]{title,note}:
    原稿,Markdown＋TOON
    画像,/assets 配下
  steps[3]{title,note}:
    下書き,プレビューで確認
    レビュー,CI の回帰チェック
    公開,GitHub Pages
```

#### `frames`：前後・段階をコマ送りで見せる

```toon
frames:
  title: 作業の前と後
  frames[2]:
    - label: 着手前
      checklist:
        sections[1]:
          - heading: 準備
            items[2]{label,state}:
              原稿を書く,todo
              図を入れる,todo
    - label: 完了
      checklist:
        sections[1]:
          - heading: 準備
            items[2]{label,state}:
              原稿を書く,done
              図を入れる,done
```

#### `grid`：値ごとに色と文字を割り当てるマス目

```toon
grid:
  title: 座席表（#=予約済み）
  matrix[3]:
    - [4]: 0,1,1,0
    - [4]: 0,0,1,0
    - [4]: 1,0,0,0
  items[2]{value,char,color}:
    0,.,"#eeeeee"
    1,"#","#27865e"
```

#### `icon-array`：アイコンを並べて割合を見せる

```toon
icon-array:
  title: 10人中3人が利用
  icon: 👤
  total: 10
  lit: 3
  label: 利用者
```

#### `prompt`：指示文（手順と守ること）をそのまま見せる

```toon
prompt:
  title: レビュー依頼の指示
  target: プルリクエスト
  steps[3]: 差分を読む,テストを実行する,気になる点を箇条書きで返す
  guard: マージはしない
```

#### `sequence`：登場人物どうしのやりとり（シーケンス図）

```toon
sequence:
  title: ログインの流れ
  actors[3]{id,label,icon}:
    user,利用者,👤
    web,画面,🖥️
    api,サーバー,🗄️
  messages[3]{from,to,label,reply}:
    user,web,メールアドレスを入力,false
    web,api,確認コードを依頼,false
    api,web,コードを送信済み,true
```

#### `set-relation`：2つの集合の関係（包含・交差など）

```toon
set-relation:
  title: 果物と赤いもの
  a: 果物
  b: 赤いもの
  relation: overlap
  caption: りんごは両方に入る
```

#### `ui-mock`：画面の簡単なモック

```toon
ui-mock:
  title: 検索画面の案
  chrome: window
  window_title: 🔍 さがす
  parts[3]:
    - kind: input
      text: キーワード
      icon: 🔍
    - kind: buttons
      items[2]{label,tone}:
        検索,accent
        クリア,neutral
    - kind: lines
      count: 3
```

### 📈 グラフ（DRAgoWing）

#### `bar`：棒グラフ

```toon
bar:
  labels[3]: 4月,5月,6月
  values[3]: 12,18,9
  title: 月別の記事数
  y_title: 本
  value_suffix: 本
```

#### `clock`：アナログ時計（時刻を明示して描く）

```toon
clock:
  local_time: "2026-12-18T09:30:00+09:00"
  timezone: Asia/Tokyo
  title: 開始時刻
```

#### `matrix`：ヒートマップ

```toon
matrix:
  title: 曜日×時間帯の混雑
  x[3]: 朝,昼,夜
  y[2]: 平日,休日
  z[2]:
    - [3]: 8,5,3
    - [3]: 2,7,9
  colorbar_title: 人数
```

#### `needle`：針メーター

```toon
needle:
  value: 72
  lo: 0
  hi: 100
  title: 進み具合
  unit: "%"
```

#### `series`：折れ線（1系列）

```toon
series:
  x[5]: 0,1,2,3,4
  y[5]: 0,6,12,18,24
  name: 滞留台数
  x_title: 経過時間 (s)
  y_title: 台
  title: 待ち行列の伸び
```

#### `spatial`：基準点と図形の空間図

```toon
spatial:
  title: 部屋の配置
  anchors:
    入口[2]: 0,0
    窓[2]: 4,3
  elements[2]:
    - type: polygon
      points[4]:
        - 入口
        - [2]: 4,0
        - 窓
        - [2]: 0,3
      name: 部屋
    - type: circle
      center[2]: 2,1.5
      rx: 0.5
      name: テーブル
```

#### `stacked-bar`：積み上げ棒グラフ

```toon
stacked-bar:
  labels[2]: 4月,5月
  title: 作業時間の内訳
  x_title: 時間
  series[2]:
    - name: 開発
      values[2]: 30,25
    - name: レビュー
      values[2]: 10,15
```

立体のグラフ（`grid-height`、`graph` の `dims: 3`）は、Plotly を載せたページだけで描けるので、この手引きには置いていません。動く GIF を作る2つの部品（系列が線を引いていくもの、関節つきの鎖が動くもの）もありますが、📏 の決まりどおり手引きは止まった図だけにしています。

### 🧱 そのほかの部品

#### `caption`：画像や枠に重ねるテロップ

```toon
caption:
  runs[2]:
    - text: "速報 "
      tone: red
      size: large
    - text: 新しいページを公開しました
  surface: band
  position: bottom
```

#### `hypothesis`：仮説・変数・軸をまとめた検証計画

```toon
hypothesis:
  title: 水やりと成長
  phenomenon: 水が多いほど早く育つ
  criterion: 2週間で高さの差が1cm以上
  variables[2]{id,label,unit}:
    water,水やり量,mL
    height,高さ,cm
  axes:
    x: water
    y: height
```

#### `preview`：複数の画面を切り替えて見せるプレビュー

サイトでは別のページの同じ部品と名札が重なるので、ここには原稿だけ載せます（📝 Better than Word に貼ると描けます）。

````markdown
```toon
preview:
  revision: demo-1
  frames[2]:
    - label: 前
      screen:
        icon-array:
          title: 3/10
          icon: ●
          total: 10
          lit: 3
    - label: 後
      screen:
        icon-array:
          title: 7/10
          icon: ●
          total: 10
          lit: 7
```
````

#### `frame`：画像の枠（border-image）で中身を囲む

```toon
frame:
  image: "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAMAAAADCAIAAADZSiLoAAAAFklEQVR4nGOQdE2DIAYg/v//P5QFQQCGaQkeKntkzAAAAABJRU5ErkJggg=="
  slice: 1
  markdown: "**お知らせ**：枠の中は普通の Markdown です。"
```

#### `blocks`：PSWB のページ部品（見出し・表・数値タイルなど）

```toon
blocks[3]:
  - type: heading
    text: 今月の数字
    level: 3
  - type: stats
    items[2]:
      - [2]: 記事,12
      - [2]: 閲覧,"1,240"
  - type: kv
    rows[2]:
      - [2]: 更新日,2026-12-18
      - [2]: 担当,Myon
```

#### `slides`：画像・スライド工房のレイヤーでスライドを描く（同じ寸法で1〜20枚）

```toon
slides[2]:
  - width: 320
    height: 180
    layers[1]{id,kind,x,y,w,h,text,fontSize,fill}:
      a,text,24,60,272,60,変更前,28,"#194566"
  - width: 320
    height: 180
    layers[1]{id,kind,x,y,w,h,text,fontSize,fill}:
      b,text,24,60,272,60,変更後,28,"#157047"
```

### 🔤 Markdown の記法

文章の中で使える記法です。上が原稿、下が出来上がりです。

#### 定義リスト

語の行のすぐ下に `: 説明` を書くと、語と説明の組になります。

````markdown
TOON
: 表のように書ける YAML 風の記法

PSWB
: 共通の Web UI 部品
````

TOON
: 表のように書ける YAML 風の記法

PSWB
: 共通の Web UI 部品

#### 表の列揃え

区切り行の `:--` で左、`--:` で右、`:-:` で中央に揃えます。

````markdown
| 項目 | 数 | 備考 |
|:--|--:|:-:|
| 記事 | 12 | 月間 |
````

| 項目 | 数 | 備考 |
|:--|--:|:-:|
| 記事 | 12 | 月間 |

#### 表の番号つき見出し

表のすぐ下（空行なし）に `Table: …` と書くと「表1」の見出しが付きます。

````markdown
| 項目 | 数 |
| --- | --- |
| 記事 | 12 |
Table: 今月の数字
````

| 項目 | 数 |
| --- | --- |
| 記事 | 12 |
Table: 今月の数字

#### 色・バッジ

`[文字]{.success}` で色、`{.badge .warning}` で札になります。色は neutral・accent・info・success・warning・danger。

````markdown
状態は [完了]{.success}、ラベルは [要確認]{.badge .warning} と [メモ]{.badge}。
````

状態は [完了]{.success}、ラベルは [要確認]{.badge .warning} と [メモ]{.badge}。

#### インラインの印

`++キー++` はキー、`==…==` は強調、`^…^` は上付き、`~…~` は下付き、`~~…~~` は取り消し線です。

````markdown
++Ctrl+S++ で保存、==大事なところ==、x^2^ と H~2~O、~~取り消し~~。
````

++Ctrl+S++ で保存、==大事なところ==、x^2^ と H~2~O、~~取り消し~~。

#### 略語

`*[語]: 正式名` の行を置くと、本文のその語に正式名が付きます（この行自体は出ません）。

````markdown
PSWB の部品と FFSS の計算で描きます。

*[PSWB]: PySaiyanWeBoo
*[FFSS]: FluidFullSpeedSimulation
````

PSWB の部品と FFSS の計算で描きます。

*[PSWB]: PySaiyanWeBoo
*[FFSS]: FluidFullSpeedSimulation

#### 画像に説明

画像だけの行に `"説明"` を付けると、説明つきの図になります。画像はサイト内のパスで指します。

````markdown
![サイトのアイコン](/favicon.ico "説明の文字が図の下に出ます")
````

![サイトのアイコン](/favicon.ico "説明の文字が図の下に出ます")

#### 画像の番号つき図

画像のすぐ下に `Figure: …` と書くと「図1」の説明が付きます。

````markdown
![サイトのアイコン](/favicon.ico)
Figure: 番号つきの図
````

![サイトのアイコン](/favicon.ico)
Figure: 番号つきの図

#### 図フェンスの番号つき図

図のフェンスのすぐ下に `Figure: …` と書くと、図全体に番号つきの説明が付きます。

````markdown
```toon
icon-array:
  title: 3/10
  icon: ●
  total: 10
  lit: 3
```
Figure: 利用者の割合
````

```toon
icon-array:
  title: 3/10
  icon: ●
  total: 10
  lit: 3
```
Figure: 利用者の割合

#### ルビ

`{漢字|よみ}` でふりがなが付きます（表のセルの中では使えません）。

````markdown
{名古屋|なごや}の{栄|さかえ}
````

{名古屋|なごや}の{栄|さかえ}

#### GitHub 形式の注意書き

`> [!NOTE]` で注意書きの枠になります。TIP・IMPORTANT・WARNING・CAUTION も使えます。

````markdown
> [!NOTE]
> 公開前に CI を確認します。
````

> [!NOTE]
> 公開前に CI を確認します。

#### Qiita 形式

`:::note info`（`warn`・`alert`）から `:::` までが注意書きになります。

````markdown
:::note warn
注意して書きます。
:::
````

:::note warn
注意して書きます。
:::

#### Zenn 形式

`:::message`（`:::message alert`）から `:::` までが注意書きになります。

````markdown
:::message alert
ここは要確認です。
:::
````

:::message alert
ここは要確認です。
:::

#### 脚注

本文の `[^名前]` と、下の `[^名前]: …` が結ばれます。

````markdown
本文です[^tebiki]。

[^tebiki]: 脚注の中身です。
````

脚注はページの末尾に名札つきで並び、サイトでは同じ手引きを載せたページと名札が重なるので、ここには原稿だけ載せます。

#### 折りたたみ

`:::details 見出し` から `:::` までが、開くと見える本文になります（入れ子にはできません）。

````markdown
:::details くわしく
開くと見える本文です。
:::
````

:::details くわしく
開くと見える本文です。
:::

#### チェックリスト

`- [x]` と `- [ ]` でチェック欄つきの箇条書きになります。

````markdown
- [x] 原稿
- [ ] 図
````

- [x] 原稿
- [ ] 図

#### 自動リンク

`<https://…>` と山かっこで囲むとリンクになります。

````markdown
<https://example.com/>
````

<https://example.com/>

`$$ … $$` は数式になりません。数式は `mathml` フェンス、`latex` フェンス、`math:` の TOON のどれかで書きます。

## 📏 決まりごと

- 原稿の1行目は `# ` とページの名前。道具のページはカードの名前と同じにします。
- 道具のカードの説明は70字まで。
- 図は動かさず、1枚で変化が分かる形にします（動く GIF は DRAgoWing の書き出しで別に作ります）。
- GIF 工房の残像オプションはコマを増やさず、移動が大きいコマで先端を強調します。確かめるときは GIF 工房で画像を読み込み、残像をオンにして保存します。GIF の容量は絵柄で変わり、この手引きでは自動再生しません。
- 公開している JSON（`profile.json`・`projects.json`）は `docs/site.md` のトップから作るので、JSON は直接直しません。

## ❓ 使い方

| 見るところ | できること |
| --- | --- |
| 🗺️ どこを直すと何が変わるか | ページごとに、直す原稿の場所が分かる |
| 🧰 道具のページを足す・作り直す | 道具を足す順番と、原稿の形 |
| 🧩 図・表・数式 | どの書き方も、原稿と出来上がりを並べてある |
| 📂 📗 → 💾 | この手引きを 📝 Better than Word で開いて書き換え、保存する |
| ❓ 💡 の書き方 | 原稿の `## ❓` と `## 💡` に書くと、サイドの ❓ 💡 から開ける。💡 は指す場所（CSS のセレクター）・題・説明を1行ずつ |
| 🧮 数式・コード | MathML（タグを1行ずつでも）か TeX で書き、言語名を付けたコードはビルド時に色が付く |
| 🌳 タグを1行ずつ | MathML・SVG などの XML を、字下げした1行1タグで書く |
| 🧰 書ける部品の一覧 | いま書ける図・グラフ・部品・記法を、原稿と出来上がりで全部見る |
| 📏 | 決まりごと: 1行目はページの名前、道具のカードの説明は70字まで、公開 JSON は直接直さない |

## 💡 ヒント

```toon
hints[4]{target,title,text}:
  "#handbook table",どこを直すか,ページと、それを作る原稿の一覧です。
  "#handbook .ascii-artist-checklist",道具を足す,カード・ページ・原稿の順に1行ずつ足します。
  "#handbook pre",原稿の例,この形で書くと、すぐ下の出来上がりになります。
  "#handbook .ui-math-scroll",数式,TeX で書いてもビルド時に MathML になります。長い式は横に送って読めます。
```

---

# 📍 地図URL・座標ピン留め

緯度・経度から Apple Maps と Google Maps の URL を作り、地点をピン留めします。

```toon
app: maps
words[52]{name,text}:
  title,地点
  lead,地図を開く・地点を共有する操作はサイドの ⋯ にあります。
  place,代表地点
  free,自分で入力
  lat,緯度
  lon,経度
  name,地点名（任意）
  url,地図URLから読み取る（任意。短縮URLは展開しません）
  use,URLから座標を入力
  valid,有効な座標です。
  bad_point,緯度は−90〜90、経度は−180〜180の数値を入力してください。
  bad_url,URLから座標を読み取れませんでした。
  tolerance,範囲
  r0,指定なし（地点のみ）
  r25,GPS
  r100,建物
  r350,駅
  r1000,公園
  r3000,地区
  custom,自由指定
  custom_radius,半径（m、自由指定のとき）
  zoom,タイルのズーム（0〜22）
  open_google,Google Mapsを開く
  open_apple,Apple Mapsを開く
  pin,ピン留め
  repin,ピンを更新
  unpin,解除
  pins,ピン留めした地点
  no_pins,ピンはまだありません。
  pin_note,このブラウザに保存。地点リンクを渡せば、相手も同じ座標を開けます。
  saved,このブラウザに保存しました。
  unsaved,ブラウザに保存できません。この画面を閉じるまでのピン留めです。
  unreadable,保存済みピンを読めませんでした。この画面ではピン留めできます。
  full,ピンは100件までです。不要なピンを解除してください。
  pinned,ピン留めしました。
  copy_google,Google URLをコピー
  copy_apple,Apple URLをコピー
  copy_link,地点リンクをコピー
  share,地点を共有
  share_text,共有テキスト
  copied,コピーしました。
  uncopied,コピーできませんでした。選択したテキストをコピーしてください。
  shared,共有しました。
  nearby,範囲内の代表地点
  within,"{n}件（中心からの直線距離）"
  point_only,地点のみ
  radius,"半径: {n} m"
  link,地点リンク
  details,範囲データ・すべての形式
  json,範囲データ（JSON）
  g_area,Google Maps（範囲）
  a_area,Apple Maps（範囲）
places[8]{id,label,lat,lon}:
  tokyo-station,東京駅,35.681236,139.767125
  nagoya-station,名古屋駅,35.170915,136.881537
  osaka-station,大阪駅,34.702485,135.495951
  kyoto-station,京都駅,34.985849,135.758767
  sapporo-station,札幌駅,43.068661,141.350755
  hakata-station,博多駅,33.589728,130.420727
  nagoya-dome,バンテリンドーム ナゴヤ,35.185833,136.947778
  mount-fuji,富士山（剣ヶ峰）,35.360556,138.727778
tokyo[2]{name,text}:
  link,この地点の地図URL・座標ピン留め
  noscript,座標の入力・ピン留めにはJavaScriptが必要です。
```

代表地点は駅や施設のおおよその中心で、入口の正確な位置ではありません。範囲 URL は地図に見せる広さの指定で、地図の上に円や四角を描くものではありません。🗼 パラレル東京の各地点からも、その場所の座標でこの地図を開けます。

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| 📍 地点 | 緯度・経度・地点名を打つ。よく使う地点は代表地点のプルダウンから選ぶ |
| 📌 ピン留め | 結果領域に並び、このブラウザに残る。押すとその地点に戻る |
| URLから座標を入力 | Apple Maps・Google Maps の URL から座標を読み取る（短縮 URL は展開しない） |
| 範囲 | GPS・建物・駅・公園・地区か自由指定の半径で、地図に見せる広さを決める |
| 📤 共有 | サイドの ⋯ に地点リンク、Google・Apple の URL、共有テキスト、地点の共有が並ぶ |

## 💡 ヒント

```toon
hints[3]{target,title,text}:
  "#map-lat",緯度・経度,行きたい場所の緯度・経度と地点名を打ちます。地図の URL を貼って読み取ることもできます。
  "#map-place",代表地点,よく使う地点はここから選ぶと、緯度・経度と地点名がそろいます。
  ".ui-chrome [data-menu=more] > summary",⋯ この画面の操作,地点リンクや地図の URL はここからコピーして渡せます。
```

---

# 🪐 仮想・拡張エリア

```toon
app: worlds
```

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| 🌍 ワールド | いま歩いている空間。🧑 で主人公の様子 |
| 🐉 竜と秘宝 | 集めた秘宝と、まだの秘宝の取り方 |
| ☰ | この階の場所の一覧。選ぶとそこへ歩く |
| ⭐ 🎒 🕹️ | お気に入り・持ち物・設定（一時停止・絵文字・言語・拡大・名前の出し方） |
| 🛗 | 大阪・東京・ロンドンなどのエリアや階を選んで移る |
| 🚶 歩く | 矢印キー / WASD で歩く。人・落ちもの・宝箱・魔物はクリックでも近づける |
| 📜 ⚔️ | 冒険手帳でクエスト・実績・図鑑・装備を見る。⚔️ 探索で周りの魔物をさがして戦う |
| 📖 | 攻略ガイドで、探索の巻物をいつ使うか、戦闘でぼうぎょと薬草のどちらを先にするか |

## 💡 ヒント

```toon
hints[4]{target,title,text}:
  "#world-switcher",🌍 ワールド,いま歩いている空間と、🧑 主人公・🐉 竜と秘宝がここに出ます。
  "#world-relics-btn",🐉 竜と秘宝,集めた秘宝の数です。開くと、まだの秘宝の取り方が分かります。
  "#overworld-map",地図,場所に近づくとイベントが起きます。🛗 で別の土地へ移れます。
  "#overworld-map [data-rpg-journal-btn]",📜 冒険手帳,クエストの進みと実績・図鑑・装備がここで分かります。まず 🌿 や 🎁 を探してみましょう。
```

---

# 📽️ 画像・スライド工房

画像とスライドを 1 画面で編集します。TOON 原本で保存し、TOON・シーン JSON を取り込み、PNG・SVG・PPTX に出力します。

```toon
app: slide-studio
```

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| 🔤 🔷 😊 (^^) 🕒 | 文字・図形・絵文字・顔文字・時計を足す |
| ↩️ ↪️ 👥 🗑️ | 取り消し・やり直し・複製・削除 |
| ⬆️ ⬇️ ⏫ ⏬ | 重ね順を変える |
| ➕📄 📑 ✖️📄 🗂️ | スライドを足す・写す・消す・一覧 |
| 🆕 📥 📤 | 新しく作る・取り込む・書き出す（PNG・SVG・PPTX） |
| 🔽 🔄 🔼 🎛️ 🔲 | 縮小・元の大きさ・拡大、詳細設定、グリッド |
| 👾 ドット絵 | 形・大きさ・配色から点の絵を作り、画像に重ねる |

## 💡 ヒント

```toon
hints[4]{target,title,text}:
  "#slides-stage",スライド,文字や図形はここで選んで動かします。選んだものは 👥 で複製、🗑️ で削除できます。
  "#slides-toolbar",ツールバー,文字・図形・絵文字を足したり、重ね順を変えたりします。
  "#slides-toolbar-export",📤 書き出し,PNG・SVG・PPTX に書き出します。PPTX は PowerPoint でそのまま開けます。
  "#pixel-editor summary",👾 ドット絵,形・大きさ・配色を選んで点の絵を作り、スライドの上に置けます。
```

---

# 🧮 表作成工房

セルを編集して表を作成します。数値・数式を保持しながらヒートマップをプレビューし、CSV・Excel・行列 JSON・Markdown 表を再利用できます。

```toon
app: simplex-cells
words[5]{name,text}:
  description,セルの数値・数式から表を作成しヒートマップをプレビュー。
  cells,🧮 セル（数値・= で始まる式を直接書ける）
  data,データ入力と配色
  preview,ヒートマップ・統計
  formula_note,式は入力欄にそのまま残ります。
```

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| データ入力 | 数値行列・CSV・TSV・Plotly の heatmap JSON を貼るか、ファイルを開く。サンプルもある |
| 配色・範囲 | 配色パレット・色の段階・zmin と zmax・値の表示・反転・転置・上下反転 |
| 描画 | 描き直す。セルに触れると行・列・値・色が出る |
| 🧮 セル | 先頭の表に数値や `=A1+B1`・`=SUM(A1:C2)` のような式を書く。A1 は最初の数値（ラベルは数えない）。入力欄には式のまま書き戻る。➕ で行・列を足す |
| 保存・コピー | 💾 で CSV・Excel・行列 JSON を保存し、📋 で CSV・Markdown 表をコピー。CSV は表示順の計算値、Excel・行列 JSON は元の行列順の数式とラベルを保持（A1 は Excel の B2） |

設定と入力はこのブラウザに一時保存するだけで、外へは送りません。

## 💡 ヒント

```toon
hints[3]{target,title,text}:
  "#heatmap-form",データと配色,数値の行列か Plotly の heatmap を貼り、パレットと色の段階で見え方を決めます。
  "#cell-info",セルの値,図のセルに触れると、行・列・元の値・色がここに出ます。
  "#data-table",セル,表のセルに数値か = で始まる式を書くと、図と入力欄がその場で変わります。
```

---

# 🧊 3D工房

頂点と三角形の面で立体を作り、ブラウザで回転・拡大して確認する。初期例は四角錐。TOON または Plotly の mesh3d JSON を編集できる。保存は TOON 原本（TOON を扱えないときだけ JSON）。

```toon
app: model-studio
words[14]{name,text}:
  preview,立体プレビュー
  source,メッシュ TOON / JSON
  apply,▶️ プレビュー更新
  sample,四角錐の TOON 例
  open,📂 メッシュ TOON / JSON
  save,💾 メッシュ TOON
  ready,描画中…
  rendered,頂点と三角形を描画しました。
  changed,編集内容をプレビュー更新で反映します。
  invalid,有限の頂点座標と有効な三角形の添字を指定してください。
  unavailable,3D描画を開始できません。TOON・JSON の編集・保存はできます。
  too_large,256 KiB 以下の TOON または JSON を開いてください。
  toon_unavailable,TOON の読み書きを開始できません。JSON は引き続き使えます（💾 も JSON で残します）。
  noscript,3Dプレビューには JavaScript が必要です。
```

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| 頂点 | x・y・z の各配列を同じ長さにする |
| 面 | i・j・k に頂点の添字（0 始まり）を並べる。各面は異なる3頂点 |
| プレビュー更新 | 編集した立体を描画。ドラッグで回転、ホイールやピンチで拡大 |
| 📂 / 💾 | Plotly の mesh3d トレースを TOON・JSON で開き、TOON 原本で保存する |

1,000 頂点・2,000 三角形まで。入力と保存は端末内で完結する。CAD・テクスチャ・リギング・STL/OBJ の入出力は対象外。

## 💡 ヒント

```toon
hints[2]{target,title,text}:
  "#model-view",立体プレビュー,ドラッグで回転し拡大して面を確認する。
  "#model-source",メッシュ TOON / JSON,x・y・z と i・j・k を編集してプレビュー更新。
```

---

# 💬 横断チャット

Markdown・ASCII アート・圧縮・索引・🧯 triage・🔌 MCP・🧾 テスト結果を、Python と 🤖 LLM で相談します。`/help` でコマンドの一覧が出ます。

```toon
app: chat
```

コマンドの名前・引数・説明・例は、この原稿の 💬 横断チャットのコマンドのページにあります。

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| 💬 | サイドの 💬 から話しかける。`/help` でコマンドの一覧、❓ 📍 🤖 のボタンでも打てる |
| 📍 /here | 横で開いている道具が何をするものか、どんな見出しがあるかを出す |
| 📇 道具 | Markdown・ASCII アート・圧縮・MCP・JSON・オントロジーなどの例を選んで試す |
| 🔎 /find 👀 /show | リポジトリ横断で JSON / JSONL を探し、中身を表にまとめる |
| 🧯 /triage 🧭 /guide | 失敗のログを調べ、エラー名から対処の候補と横断 CI の事例を探す（/guide はモデルも通信も使わない） |
| 🤖 /ask | ページの中で動く LLM に聞く。初回だけモデルを読み込む |
| ⌨️ もしかして | コマンドを打ち間違えると、近いものを出す |
| 🧾 テスト結果 | JUnit XML を貼るか選ぶと、前の回と比べて相談できる |
| 💾 📂 | やりとりの記録を JSON で保存・読み込み |

## 💡 ヒント

```toon
hints[4]{target,title,text}:
  ".ui-chrome [data-menu=chat] > summary",💬 チャット,どのページからでも開けます。/help で一覧、打ち間違えると「もしかして」が出ます。
  "#runbook-chat-index-choice",📇 道具,試したい道具を選ぶと、そのまま打てる例が並びます。コピーして 💬 に貼れます。
  "a.ui-button[href='#tools-chat']",📍 /here,道具を開いたまま横の 💬 で /here と打つと、その道具の説明と見出しが分かります。
  "[data-chat-report] > summary",🧾 テスト結果,開いて XML を貼るかファイルを選ぶと、前の回と比べて相談できます。
```

---

# 🎬 動画・GIF工房

📝 原稿 → 🎨 コマ → ▶ 再生 → 🎞 GIF・💾 WebM。ファイルは端末の中だけで、どこにも送りません。

```toon
app: motion
words[81]{name,text}:
  script,📝 原稿
  script_note,Markdown＋TOON。`---` で区切った1枚が1場面、見出しが字幕、`|1500` で長さ（ms）。図（DRAgoWing の棒・折れ線・動く図など）がコマになります。
  draw,🎨 コマにする
  drawing_scenes,⏳ 🐍 描画中…
  drawn,✅ 🎨 {n} 場面 → 🎬 ▶ ・ 🎞 ▶ つくる
  undrawable,"⚠️ 描けませんでした: "
  gif_maker,🎞 GIF
  drawing,対話図
  story,▶ Story
  back,タイムラインに戻る
  story_help,図とStoryを切り替えられます。Storyの指定がない場合は読み上げ欄の文章と時間を字幕に使います。WebMにはStoryの音声が入ります。工房の効果音と読み上げ音声は含みません。
  story_error,図またはStoryを開けませんでした。入力とブラウザの対応状況を確認してください。
  story_ready,Storyを表示中です。WebMでこのStoryを書き出します。
  diagram_ready,対話図を表示中です。Storyに切り替えると動画を書き出せます。
  story_busy,処理中です。停止してから開いてください。
  preview,プレビューと再生
  play,▶ 再生
  stop,■ 停止
  export,💾 WebM
  export_io,WebM を書き出す
  export_tip,タイムラインまたは表示中の Story を WebM にします
  save_plan,🧾 計画
  save_plan_io,計画 TOON を書き出す
  save_plan_tip,中間の計画だけを TOON 原本で残します
  open_plan,📂 計画・図
  open_plan_io,計画（TOON・JSON）または Archify の図（JSON）を読み込む
  ready,📝 原稿 → 🎨 でコマに。▶ で再生、🎞 ▶ つくる で GIF。
  stage,プレビュー
  layers,🔍 中間データ
  layer_done,📄 仕上がり（プレビュー）
  layer_plan,🧱 計画 JSON
  layer_tracks,🎚 トラック要約
  tracks,トラック
  studio_track_choose,トラック
  studio_track_choose_en,Track
  studio_appearance_color,色
  studio_appearance_color_en,Color
  studio_appearance_font,フォント
  studio_appearance_font_en,Font
  studio_appearance_size,サイズ（px）
  studio_appearance_size_en,Size (px)
  studio_appearance_reset,見た目を元に戻す
  studio_appearance_reset_en,Reset appearance
  studio_track_appearance,トラックの見た目
  studio_track_appearance_en,Track appearance
  studio_appearance_all,🌐 全体
  studio_appearance_all_en,🌐 All tracks
  sound,🔊 サウンド
  speech,🗣️ 読み上げ
  speech_note,1行が1フレーズ。任意で `|1200` のように長さ（ms）を付けます。未指定は文字数から見積ります。
  speech_example,"画面右上の共有ボタンを押します|4000\nPDF形式を選んで保存します|4000\n保存したファイルを確認します|4000"
  sfx,💿 効果音
  sfx_note,音声ファイルを追加し、開始時刻（秒）を書きます。端末の中だけです。
  sfx_open,📂 効果音
  sfx_io,効果音を追加
  sfx_list,効果音クリップ
  visual,🎞 映像
  gif,🎞 GIF・画像
  gif_note,追加順がタイムライン上のコマです。各コマの表示時間（ms）を変えられます。
  gif_open,📂 画像・GIF
  gif_io,GIF・画像を追加
  hold,既定の長さ
  clips,映像クリップ
  noscript,▶ と 💾 には JavaScript が必要です。
  captions,表示
  timeline,動画タイムライン
  no_timeline,"タイムラインを表示できません: "
  empty,読み上げか GIF／画像を入れてください。
  exporting,💾 WebM を書き出し中…（読み上げ音声はプレビュー用。書き出しは字幕＋効果音です）
  playing,▶ 再生中
  no_webm,WebM を書けませんでした（このブラウザでは録画できません）。
  saved_webm,💾 video-kobo.webm を書き出しました。
  ended,再生が終わりました。
  cannot_play,"再生できません: "
  hold_of,{name} の表示時間（ms）
  start_of,{name} の開始（秒）
  stopped,停止しました。
  saved_plan,🧾 video-plan.toon を書き出しました。
  saved_plan_json,🧾 TOON を書けなかったので video-plan.json を書き出しました。
  restored,計画の読み上げを復元しました。GIF／効果音ファイルは改めて📂してください。
  unreadable_plan,計画（TOON・JSON）を読めませんでした。
```

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| 📝 原稿 → 🎨 | `---` ごとに1場面。見出しが字幕、図がコマになり、🗣️ 🎞 🎞 GIF にそろって入る |
| 🗣️ 読み上げ | 1行＝1フレーズ。`\|1200` で長さ（ms）を指定 |
| 💿 効果音 | 音声を追加し、開始秒を指定 |
| 🎞 GIF・画像 | コマを追加し、表示時間（ms）を指定 |
| ▶ ■ | タイムライン再生・停止（読み上げはブラウザの音声合成） |
| 🔍 | 計画 JSON など中間データを表示 |
| 🎨 見た目 | 原稿の `video:` TOON に、🗣️ 💿 🎞 のトラックごとに1組（色・書体・大きさ）。🌐 `appearance` は全トラック共通。書かないところは既定（メイリオ）のまま |
| 💾 WebM | 同じタイムラインを WebM に書き出し（字幕＋効果音。合成音声はプレビュー用） |
| 🧾 / 📂 計画 | 計画を TOON 原本で書き出し、TOON・JSON を読み込む（媒体ファイルは再選択） |
| 🎞 GIF | コマを GIF に。📐 大きさ・⏱ 長さ・🔁 順・🏷 字幕・💨 にじみ・👆 指し示し → ▶ つくる → ⬇ 保存 |

## 📝 原稿の例

開いたときの 📝 原稿です。図は [書き方の手引き](#handbook) の DRAgoWing の図がそのまま使えます。DRAgoWing の動く図は、動くまま GIF のコマになります。

````markdown
# 🎬 動画・GIF工房|1500

```toon
video:
  tracks[1]:
    - id: speech
      appearance:
        size: 40
```

---

# 📊 道具の数|2500

```toon
bar:
  labels[3]: 🎬,🎞,📝
  values[3]: 1,1,1
  title: 1つの工房に
```

---

# 📈 コマが増える|2500

```toon
series:
  x[5]: 1,2,3,4,5
  y[5]: 1,2,4,8,16
  title: コマ
```
````

## 対話図と Story

「📂 計画・図」で Archify の図 JSON を開きます。図の検索・拡大や階層の折り畳みは図種に応じて使えます。
Story を選ぶと、読み上げ欄の文章と指定時間を字幕にした動画を確認できます。
場面や注目点を指定する場合は、図を `diagram`、公式の第2版の原稿または第1版のショット計画を `story` に入れた JSON を開きます。
「💾 WebM」で表示中の Story を出力します。HTTPS または localhost で、VP9 と Opus の WebCodecs エンコードに対応したブラウザが必要です。
処理中の「■ 停止」は書き出しを中止します。「タイムラインに戻る」で元の編集内容に戻ります。

## 💡 ヒント

```toon
hints[5]{target,title,text}:
  "#motion-draw",🎨 コマにする,原稿の見出しと図を、読み上げ・映像・GIF に一度に入れます。
  "#gif-make",🎞 ▶ つくる,🎨 のあと押すと、見出しを字幕にした GIF ができます。
  "#video-speech",🗣️ 読み上げ,資料の PDF 保存手順の見本のように、フレーズ単位で字幕と読み上げを進めます。
  "#video-clips",🎞 GIF・画像,音楽工房のトラックと同じく、コマをタイムラインに並べます。
  "#video-export",💾 WebM,動画ファイルが要るときだけ書き出します。普段は ▶ のプレビューで足ります。
```

---

# 🪄 4次元ポケットシミュレーション

ためる所（🫙 槽）と流れる道（🚰 弁）を使い、条件を変えたときの状態と移送を比べます。片方向の弁では、流れ出る速さは元の槽に残る量に比例します。時定数 τ は、弁が全開で流入がないときに量が約37%になるまでの進行量です。数値はモデルの出力で、実測ではありません。総量の誤差欄は、観測点だけでなく出口や移送途中を含む回路全体の帳尻を示します。

| 分野 | 🫙 槽 | 🚰 弁 | 👀 見るもの |
| --- | --- | --- | --- |
| 💊 薬 | 腸・血液・排泄 | 吸収・排泄 | 血中の量 |
| ☢️ 原子核 | 核種A・核種B・安定核種 | 崩壊 | 核種Bの量 |
| 🌡️ 熱 | 暖かい部屋・寒い部屋・外気 | 壁・窓 | 寒い部屋の熱 |
| 🌍 地球 | 大気・表層の海・深海 | 溶け込み・沈み込み | 大気の炭素 |

横軸には連続進行座標や計算ステップ（ターンやラウンドとしても指定可）のほか、別の状態の蓄積量や移送率も使えます。グラフ下の数値を横に送ると、横軸の値が同じ点を比べられます。「—」はその値での観測がない条件です。各実験の見出しの下に横軸の違うグラフが並びます。同じ進行点を比べるときは進行座標かステップのグラフを使います。「状態と移送」では各条件の中身をコマ送りできます。比較表には、同じ計算ステップの観測値が条件ごとに並びます。

原稿を Better than Word に貼り、各回路の TOON の `openings` や `checkpoints` を変えると再計算できます。回路は[このサイトが固定している FFSS](https://github.com/myon-bioinformatics/FluidFullSpeedSimulation/blob/4763673d947f3733502fd675935509ec49c11b9d/fluidlib/moniac_engine.py#L1642) が計算し、既存のグラフとコマ送りで表示します。

## 🧪 巻物の部品で動かす

同じページの中で、巻物（MAKIMONO）が配る部品を使って計算と描画をします。熱は numpy-ts で格子を計算し、星・粒・音の波は Plotly で描き、森林火災は gifenc で GIF に書き出し、うなりは 🎵 音楽スタジオと同じ Tone.js で鳴らします。数を変えて ▶️ を押し、下のつまみで時刻を送ってください。

```toon
app: simulation
words[8]{name,text}:
  run,▶️ 計算
  running,計算中…
  done,✅ 計算しました。つまみで時刻を送れます。
  unavailable,⚠️ この端末では計算または描画を始められません。
  time,⏱️ 時刻
  gif,💾 GIF
  play,🔊 鳴らす
  noscript,動くシミュレーションには JavaScript が必要です。
sims[5]{id,engine,title,text}:
  heat,heat,🌡️ 金属板の熱拡散,真ん中の熱い点が広がり、冷たい縁から逃げて合計が減るのを見よう
  orbit,orbit,🪐 三体の軌道,正三角形の三つ星が崩れて絡み合う3D軌道とエネルギー保存を見る
  brown,brown,🎲 ブラウン運動,原点から散らばる粒のMSDが4Dtの直線に乗るかを見よう
  forest,forest,🌲🔥 森林火災セルオートマトン,中央の火が木を伝って燃え広がり、成長と落雷で森が燃えては茂る波を見る
  beat,beat,🔊 うなり,2つの音の差の回数だけ毎秒ふくらんではしぼむ音量の波を見る
params[26]{sim,name,label,value,min,max,step}:
  heat,n,🔲 格子数,32,16,64,8
  heat,alpha,💧 拡散数,0.2,0.01,0.25,0.01
  heat,hot,🔥 初期温度,100,10,1000,10
  heat,frames,🎞️ コマ数,60,10,120,10
  heat,substeps,⏩ 刻み/コマ,4,1,16,1
  orbit,mass3,⭐ 星3の質量,1,0.1,3,0.1
  orbit,speed,🚀 初速倍率,1,0.5,1.5,0.05
  orbit,tilt,📐 傾き°,10,0,45,5
  orbit,frames,🎞️ コマ数,120,10,120,10
  orbit,substeps,🐸 刻み/コマ,40,1,100,1
  brown,particles,🟣 粒の数,300,10,2000,10
  brown,D,🌡️ 拡散係数,1,0.01,10,0.01
  brown,dt,⏱️ 刻みdt,0.05,0.001,1,0.001
  brown,frames,🎞️ コマ数,60,10,120,10
  brown,seed,🌱 シード,11,1,9999,1
  forest,size,📐 大きさ,96,32,128,8
  forest,density,🌲 木の密度,0.6,0.1,1,0.05
  forest,grow,🌱 成長率,0.01,0,0.1,0.005
  forest,lightning,⚡ 落雷率,0.0001,0,0.01,0.0001
  forest,seed,🎲 シード,7,1,9999,1
  forest,frames,🎞️ コマ数,80,10,120,10
  beat,f1,🎵 音1(Hz),440,100,2000,1
  beat,f2,🎶 音2(Hz),444,100,2000,1
  beat,seconds,⏱️ 長さ(秒),2,0.5,6,0.5
  beat,window,🪟 窓(秒),0.5,0.05,2,0.05
  beat,frames,🎞️ コマ数,40,10,120,10
```

## 💊 飲み薬が血の中で増えて減る

飲んだ薬は腸から血へ吸収され、腎臓から出ていきます。吸収が速いと山は高く早く、遅いと低く長く続きます。出口が細いと、同じ量でも血の中に長く残ります。

初期量100はすべて腸に置き、血液と排泄は0から始めます。吸収の時定数2・排泄の時定数6を基準に、各条件で弁の開きだけを変えます。ステップ2・6・12で血中量を比べると、吸収が遅い条件と排泄が遅い条件の違いを追えます。服薬量の判断には使えません。

```toon
ffss:
  quantity: volume
  unit: 薬の量（モデル量）
  observe: blood
  checkpoints[3]: 2,6,12
  node_labels:
    gut: 腸
    blood: 血液
    urine: 排泄
  circuit:
    dt: 1
    t_end: 24
    tanks[3]{name,area,volume}:
      gut,1,100
      blood,1,0
      urine,1,0
    links[2]{law,src,dst,tau,delay}:
      valve,gut,blood,2,0
      valve,blood,urine,6,0
  cases[3]:
    - label: 速く溶ける錠剤
      openings[2]: 1,1
    - label: ゆっくり溶ける錠剤
      openings[2]: 0.3,1
    - label: 出口が半分
      openings[2]: 1,0.5
```

## ☢️ 放射性崩壊の系列（核種A → 核種B → 安定核種）

放射性核種Aは崩壊して核種Bとなり、Bも崩壊して安定核種となります。Aの半減期がBより長い条件では、十分に進むとBの減少がAに追随します。Bの半減期を長くするとBがたまり、山の位置も変わります。化学の逐次反応 A → B → C も、同じ回路で表せます。

A=100、B=0、安定核種=0から出発し、基準の時定数は両方4です。ステップ4・12・24でBを比べてください。Bの量だけでは崩壊した総量は分からないので、「状態と移送」で安定核種も確認します。

```toon
ffss:
  quantity: volume
  unit: 原子の数（モデル量）
  observe: daughter
  checkpoints[3]: 4,12,24
  node_labels:
    parent: 核種A
    daughter: 核種B
    stable: 安定核種
  circuit:
    dt: 1
    t_end: 30
    tanks[3]{name,area,volume}:
      parent,1,100
      daughter,1,0
      stable,1,0
    links[2]{law,src,dst,tau,delay}:
      valve,parent,daughter,4,0
      valve,daughter,stable,4,0
  cases[3]:
    - label: AとBの半減期が同じ
      openings[2]: 1,1
    - label: Aの半減期が長い（過渡平衡）
      openings[2]: 0.25,1
    - label: Bの半減期が長い
      openings[2]: 1,0.25
```

## 🌡️ 2つの部屋の熱

暖かい部屋の熱は壁を通って寒い部屋へ、寒い部屋からも同じように戻ります。行き来がつり合うと2つの部屋は同じ温度になります。窓が開いていると、熱は外へ逃げ続けます。

横軸は暖かい部屋、縦軸は寒い部屋の熱量です。右下の (100, 0) から左へたどってください。窓を閉めたままなら、2つの値の和は常に 100 kJ です。窓を開けると、この直線からどちらに外れるでしょうか。「モデル進行座標」の図では、壁の厚さによる移動の速さの違いも見えます。

初期状態と刻み幅を揃え、ステップ4・12・24で寒い部屋の熱量を比べます。窓を開けた条件で室内の熱が減っても、回路上では外気の槽へ移っています。室内2槽の和と、外気も含めた全体の誤差を区別します。

```toon
ffss:
  quantity: volume
  label: 寒い部屋の熱量
  unit: kJ
  observe: cold
  checkpoints[3]: 4,12,24
  x:
    quantity: volume
    observe: warm
    label: 暖かい部屋の熱量
    unit: kJ
  node_labels:
    warm: 暖かい部屋
    cold: 寒い部屋
    outside: 外気
  circuit:
    dt: 1
    t_end: 24
    tanks[3]{name,area,volume}:
      warm,1,100
      cold,1,0
      outside,1,0
    links[3]{law,src,dst,tau,delay}:
      valve,warm,cold,4,0
      valve,cold,warm,4,0
      valve,cold,outside,4,0
  cases[3]:
    - label: 窓を閉める
      openings[3]: 1,1,0
    - label: 窓を少し開ける
      openings[3]: 1,1,0.5
    - label: 壁が厚い
      openings[3]: 0.3,0.3,0
```

## 🌍 大気と海の炭素

大気に増えた二酸化炭素は、表層の海へ溶け込み、ゆっくり深海へ沈みます。表層と大気はすぐにつり合うので、大気に残る量だけでなく、炭素が表層と深海のどちらにあるかも確認します。

大気100、表層と深海0から始め、ステップ2・10・40を比べます。溶け込みを弱める条件は初期に、沈み込みを弱める条件はあとから違いが見えます。回路内での移送を表す例で、将来の大気濃度を予測するモデルではありません。

```toon
ffss:
  quantity: volume
  unit: 炭素（モデル量）
  observe: air
  checkpoints[3]: 2,10,40
  node_labels:
    air: 大気
    surface: 表層の海
    deep: 深海
  circuit:
    dt: 1
    t_end: 40
    tanks[3]{name,area,volume}:
      air,1,100
      surface,1,0
      deep,1,0
    links[3]{law,src,dst,tau,delay}:
      valve,air,surface,2,0
      valve,surface,air,2,0
      valve,surface,deep,10,0
  cases[3]:
    - label: 今の海
      openings[3]: 1,1,1
    - label: 沈み込みが弱い
      openings[3]: 1,1,0.3
    - label: 海が温まり溶けにくい
      openings[3]: 0.5,1,1
```

## 📒 解説ノートの回路

解説ノートにある回路（`ffss:` の TOON）も、ここに集まります。ノートに回路を書き足すと、この下に図が増えます。[腎臓の流路遅延](https://github.com/myon-bioinformatics/myon-bioinformatics.github.io/blob/main/docs/nephron-filtration.md#混合と流路遅延の比較)では到達しない時間帯を、[コンデンサの放電](https://github.com/myon-bioinformatics/myon-bioinformatics.github.io/blob/main/docs/first-order-relaxation.md#時定数を変えた放電)では同じ時間での残量を比べます。

```toon
gather:
  kind: ffss
```

## ❓ 使い方

| 見るもの | 読み方 |
| --- | --- |
| 🫙 槽と 🚰 弁 | 分野ごとに、ためる所と流れる道の名前だけが違う同じ回路 |
| ⏳ τ | 量が約 37% に減るまでの時間。小さいほど速く流れる |
| モデル進行座標・計算ステップ | 横軸は連続進行座標または更新回数。刻み幅が 0.5 なら座標 1 は 2 ステップ目。縦軸の単位は回路ごとに表示 |
| コマ送り | 状態と移送の変化を、進行点ごとの文字の絵で追う |
| 📊 横軸の違うグラフ | 各実験の下に、進行座標・ステップ・ほかの量を横軸にしたグラフが並ぶ。同じ進行点を比べるなら進行座標かステップ |
| 👆 グラフ下の数値 | 横に送ると、横軸の値が同じ点を条件どうしで比べられる。「—」はその値で観測がない条件 |
| 🧾 比較表 | 同じ計算ステップの観測値を条件ごとに並べる。総量の誤差欄は出口や移送途中も含めた回路全体の帳尻 |
| 📝 書き換え | 原稿を Better than Word に貼り、`openings` や `checkpoints` を変えると再計算できる |

回路を足すときは、原稿に `ffss:` の `toon` フェンスを1つ書きます。最初に出す図の横軸は `x` で指定し、省略するとモデル進行座標になります。ターン制などの更新回数を最初に見せるには、`x` の中で `quantity: step` を指定します。単位は「ターン」など任意で、なくても構いません。以前の原稿の `x_axis: step` も引き続き使えます。軸と単位の書き方は 📗 書き方の手引き、回路全体の例は 📒 の放電のノートを参照してください。

## 💡 ヒント

```toon
hints[4]{target,title,text}:
  "#simulation table",分野の一覧,どの分野も同じ回路で、状態や移送経路に分野ごとの名前と単位を付けています。
  "#simulation .dragowing-figure",図,弁の速さを変えたケースを重ねて、山の高さと続く長さを比べます。
  "#simulation .ffss-state",状態と移送,蓄積量とポテンシャルが各進行点でどう変わるかを追えます。
  "#simulation .dw-read",数値を送る,図の下の数値を横に送ると、同じ横軸の値で条件ごとの量を読み比べられます。
```

---

# 🎵 音楽スタジオ

歌詞・コード進行・曲順を組んで作曲します。4 種の試験音を、無加工・LPF・HPF・BPF で聴き比べられます。

```toon
app: listen
words[187]{name,text}:
  sine,〰️ 正弦波（440 Hz）
  chord,🎹 A メジャーコード
  noise,🌫️ ノイズ（シード固定）
  padded,🔇 前後が無音の 440 Hz
  none,無加工
  lowpass,LPF
  highpass,HPF
  bandpass,BPF
  x_title,周波数（Hz）
  y_title,振幅（dB）
  dominant,主周波数
  silence,無音区間
  no_silence,なし
  span,"{start}–{end} フレーム（{from}–{to} s）"
  and,、
  play,▶ 再生
  stop,⏹ 停止
  spectrum,"{id} のスペクトル（Hz と dB）"
  open,🎧 試聴する
  intro,"{rate} Hz・16 bit・モノラルの短い試験音を、無加工と LPF・HPF・BPF で聴き比べます。▶ を押したときだけ鳴ります。数値は clips.json（SSIS で計算）のまま、スペクトルは DRAgoWing の図です。"
  noscript,▶ の再生には JavaScript が必要です。
  missing,—（null）
  song_title,Tone.js で作曲する
  song_key,キー
  song_bpm,BPM
  song_major,長調（五度圏の順）
  song_minor,短調（平行調）
  song_order,曲順
  song_orders,Aメロ サビ サビ、Aメロ Bメロ サビ、イントロ Aメロ サビ アウトロ
  song_example,"例：{text}"
  song_tracks,トラック
  song_add_track,トラックを追加
  song_add_track_en,Add track
  song_remove_track,このトラックを削除
  song_remove_track_en,Remove this track
  song_remove_of,"{name} を削除"
  song_remove_of_en,"Remove {name}"
  song_track_limit,トラックは最大 16 までです。
  song_track_limit_en,At most 16 tracks are allowed.
  song_track_added,トラックを追加しました。
  song_track_added_en,Added a track.
  song_track_default,"トラック {n}"
  song_track_default_en,"Track {n}"
  song_name_of,"{name} の名前"
  song_name_of_en,"Name of {name}"
  studio_track_choose,トラック
  studio_track_choose_en,Track
  studio_appearance_color,色
  studio_appearance_color_en,Color
  studio_appearance_font,フォント
  studio_appearance_font_en,Font
  studio_appearance_size,サイズ（px）
  studio_appearance_size_en,Size (px)
  studio_appearance_reset,見た目を元に戻す
  studio_appearance_reset_en,Reset appearance
  studio_track_appearance,トラックの見た目
  studio_track_appearance_en,Track appearance
  studio_appearance_all,🌐 全体
  studio_appearance_all_en,🌐 All tracks
  song_export_toon,TOON を書き出す
  song_export_toon_en,Export TOON
  song_import_toon,TOON を読み込む
  song_import_toon_en,Import TOON
  song_saved_toon,💾 song.toon
  song_saved_toon_en,💾 song.toon
  song_opened_toon,"📂 {name}（{count} トラック・TOON）"
  song_opened_toon_en,"📂 {name} ({count} tracks, TOON)"
  song_voice_of,"{name} の音色"
  song_transpose,トランスポーズ（半音）
  song_transpose_of,"{name} のトランスポーズ（半音）"
  song_chords_title,コードを1音ずつ鳴らす
  song_chords_of,"{name} をコードとして鳴らす"
  song_loop_title,曲の長さまで繰り返す
  song_loop_of,"{name} を曲の長さまで繰り返す"
  song_solo_title,このトラックだけソロで再生する
  song_solo_of,"{name} をソロで再生する"
  song_mute_title,このトラックをミュートする
  song_mute_of,"{name} をミュートする"
  song_text_of,"{name}（音名・I〜vii・null は休符、♩ などの音符で長さ、コードは I7・♭III・I on III、( … )*2 で繰り返し。パート名 = … の行は曲順どおりに並びます）"
  song_keypad,🎹 鍵盤（鳴らして、押した音を最後に触れたトラックの終わりに足す）
  song_backspace,⌫ 最後の音を消す
  song_octave,オクターブ
  song_unit,音の長さ
  song_whole,全音符
  song_half,二分音符
  song_quarter,四分音符
  song_eighth,八分音符
  song_sixteenth,十六分音符
  song_stamp_title,押した音をトラックに足す
  song_stamp,✍️ 入力
  song_pc_title,PCキーボードの数字キーで、キーの音階を弾く（1＝キーの音）
  song_pc,⌨️ PC鍵盤
  song_bind_title,任意のPCキーを鍵盤に割り当てる
  song_bind,🎛 キー割当
  song_syntax_title,トラック記法の説明を開く
  song_syntax,❓ 記法
  song_credit,"🎼 録音: nbrosowsky/tonejs-instruments（CC BY 3.0）・sonic-pi-net/sonic-pi（CC0）・karolpiczak/ESC-50 の ESC-10（CC BY 3.0）"
  song_syntax_heading,✍️ トラック記法
  song_syntax_notes,音名（`C4 E4 G4`）・度数（`I V vi IV`）・休符（`null`）を空白区切りで書きます。
  song_syntax_more,長さは音符（🎶 全〜♬ 16分）、繰り返しは `(C4 E4)*2`、パート分けは `サビ = ...` です。
  song_pc_degrees,🎵 度数（1＝キーの音）
  song_pc_up,⤴️ 1・2 の1オクターブ上
  song_pc_rest,⏸ 休符 null
  song_pc_flat,♭ 半音下げ
  song_pc_fifths,⭕ キーを五度圏の隣へ
  song_pc_octave,🎚 オクターブ
  song_play,▶ 再生
  song_stop,■ 停止
  song_repeat,曲を繰り返し再生する
  song_export,MusicXML を書き出す
  song_export_en,Export MusicXML
  song_import,MusicXML を読み込む
  song_import_en,Import MusicXML
  song_apply,選択中トラックのトランスポーズを譜面テキストへ反映
  song_lyrics,歌詞メモ
  song_lyrics_en,Lyrics notes
  song_lyrics_hint,歌詞をメモ（任意・再生には使いません）
  song_lyrics_hint_en,Optional lyrics notes (not used in playback)
  song_lyrics_note,曲データに保存されます。再生時に歌う機能ではありません。
  song_lyrics_note_en,Saved with the score. These notes are not sung during playback.
  song_cochlea,👂 聴覚器（蝸牛 ERB モデル）
  song_cochlea_about,"外耳・中耳の通過特性 → 蝸牛基底膜（16 ERB 帯域: 100–3800 Hz）→ 有毛細胞整流・対数圧縮による発火分布をリアルタイム表示します。"
  song_mic,🎙 マイクで聴く
  song_cochlea_python,🐍 Python 蝸牛モデルで解析
  song_cochlea_map,蝸牛 ERB 発火マップ
  song_cochlea_hint,鍵盤を押すかマイクを開くと基底膜の発火を表示します。
  song_sampler,🎛 サンプラー＆XYパッド（エフェクター・音階演奏）
  song_record,⏺ 録音して鍵盤化（2秒）
  song_sample_title,録音した音を鍵盤で鳴らす
  song_sample_use,🎹 録音音で弾く
  song_sample_hint,録音すると、その音程を基準に鍵盤で音階演奏できます。
  song_mode,モード
  song_xy_scale,"🎹 音階スワイプ（X: 音階 / Y: LPF・ビブラート）"
  song_xy_effect,"🎛 エフェクター（X: LPF周波数 / Y: レゾナンスQ）"
  song_xy_pad,XY エフェクター・音階パッド
  song_xy_hint,パッドに触れて動かすと演奏・フィルタ操作ができます。
  song_soundtest,🔊 サウンド＆マイクテスト
  song_left,◀ 左 (L)
  song_right,▶ 右 (R)
  song_sweep,〰️ スイープ (100–3800 Hz)
  song_mic_level,🎙 マイクレベル確認
  song_soundtest_hint,L/R・スイープ出力やマイク入力レベル（dBFS / クリップ）を確認できます。
  song_effects,💥 効果音（▶ 試聴・🎛 編集・💾 WAV）
  song_ended,試聴が終わりました。
  song_timeline,試聴タイムライン
  song_no_timeline,"タイムラインを表示できません: "
  song_playing,"{count}音を再生します。"
  song_timeout,音源の起動がタイムアウトしました。
  song_cannot_play,"試聴できません: "
  song_no_python,"⚠️ 🐍 Python を読み込めません: "
  song_empty,トラックに音を入れてください（例 C4 E4 G4）。
  song_check_input,入力を確認してください。
  song_stopped,停止しました。
  song_peak,"👂 最大発火: ch{channel} ({hz} Hz) / 強度 {share}%"
  song_silent,👂 無音（鍵盤を押すかマイクを開くと基底膜の発火を表示します）
  song_no_mic,⚠️ このブラウザではマイク入力を使えません。
  song_mic_stop,⏹ マイクを止める
  song_mic_failed,"⚠️ マイクを開けません: "
  song_cochlea_busy,⏳ 🐍 蝸牛モデルを計算中…
  song_cochlea_peak,"🐍 A{octave} ({hz} Hz) → 最大発火 ch{channel} ({center} Hz, Q={q}, 発火 {share}%)"
  song_cannot_analyse,"解析できません: "
  song_no_sampler,⚠️ このブラウザでは録音サンプラーを使えません。
  song_recorded,"🎙 録音完了（{seconds}s / 基準音 {name}）— 鍵盤で弾けます。"
  song_cannot_convert,"⚠️ 録音を変換できません: "
  song_record_stop,⏹ 録音停止
  song_recording,⏺ 録音中（最大2秒）…
  song_cannot_record,"⚠️ 録音できません: "
  song_sweeping,〰️ 100 → 3800 Hz スイープ再生中
  song_left_playing,◀ 左 (L) 440 Hz 再生中
  song_right_playing,▶ 右 (R) 440 Hz 再生中
  song_mic_test_stopped,マイクテストを停止しました。
  song_level_stop,⏹ レベル確認を止める
  song_bind_start,割り当てたい鍵盤（C〜B）を押してから、使いたいPCキーを押してください。
  song_bind_end,キー割当モードを終了しました。
  song_bind_ask,"🎹 {note} に割り当てる PC キーを押してください（Esc で中止）。"
  song_bind_cancel,キー割当を中止しました。
  song_bound,"✅ {code} → {note} を割り当てました。"
  song_key_now,"⭕ キー {key}"
  song_octave_now,"🎚 オクターブ {octave}"
  song_no_transpose,トランスポーズが 0 です。
  song_transposing,⏳ 🐍 譜面を移調中…
  song_transposed,"{track}: {sign}{semitones} 半音を譜面へ反映しました。"
  song_cannot_transpose,"移調できません: "
  song_cannot_save,"保存できません: "
  song_opened,"📂 {name}（{shown} / {count} トラック）"
  song_cannot_open,"開けません: "
  song_all_muted,ミュートを解除してください。
abbr[8]{name,text}:
  Hz,Hertz（1秒あたりの振動数）
  bit,bit（量子化ビット数）
  LPF,Low-Pass Filter（低域通過フィルタ）
  HPF,High-Pass Filter（高域通過フィルタ）
  BPF,Band-Pass Filter（帯域通過フィルタ）
  BPM,beats per minute（1分あたりの拍数）
  ERB,Equivalent Rectangular Bandwidth（聴覚フィルタの等価矩形帯域幅）
  dBFS,decibels relative to full scale（フルスケール基準のデシベル）
sfx[5]:
  - id: clink
    title: 🔔 clink
    effect: clink
  - id: glass
    title: 🥂 glass
    effect: glass
  - id: zap
    title: ⚡ zap
    effect: tone
    f: 1760
    f2: 220
    type: sawtooth
    dur: 0.3
  - id: whoosh
    title: 🌬️ whoosh
    effect: noise
    f: 300
    f2: 4000
    q: 0.8
    dur: 0.6
    vol: 0.25
    wet: 0.3
  - id: blip
    title: 🎯 blip
    effect: tone
    f: 1320
    dur: 0.08
song:
  key: C
  bpm: 120
  order: Aメロ サビ サビ
  tracks[4]{id,name,voice,chords,loop,text}:
    melody,🎤 メロディ,piano,no,no,C4 E4 G4 C5
    chords,🎹 コード,guitar,yes,no,"Aメロ = I V vi IV\nサビ = IV V I I"
    rhythm,🥁 リズム,drums,no,yes,C2♩ F♯2♩ D2♩ F♯2♩
    sfx,💿 効果音,scratch,no,no,""
```

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| キー・BPM・音の長さ | 曲の土台を決める |
| ✍️ 入力 | 音名（C4 E4 G4）・度数（I V vi IV）・休符（null）を空白区切りで書く。記法は ❓ 記法に |
| ⌨️ PC鍵盤 | 1〜7 で度数、8 9 で1オクターブ上、0 で休符、Shift で半音下げやキー・オクターブの切り替え |
| ▶ ■ 🔁 | 再生・停止・繰り返し |
| 💾 📂 | 曲を保存・読み込み（💾 は MusicXML、💾 TOON は曲の原本） |
| 🎨 見た目 | 🌐 全体かトラックを選んで色・書体・大きさ（1 トラックに1組）。TOON には変えたところだけ残り、書かないところは 🌐 → 既定（メイリオ）を引き継ぐ |
| 📝 下書き | 曲は丸ごと1つの下書きとしてこのブラウザに残る。開いたときの曲は、このページの `song` に書く（💾 TOON と同じ形） |
| 👂 🎛 🔊 | 蝸牛モデル・サンプラーと XY パッド・サウンドとマイクのテスト |
| 💥 | 効果音を ▶ 試聴し、🎛 値を変え、💾 WAV に書き出す（WAV は 🎬 動画工房の 💿 効果音へそのまま 📂 できる）。種類と値はこのページの `sfx` に書く |
| 🎧 試聴する | 4 種の試験音を無加工・LPF・HPF・BPF で聴き比べる（▶ を押したときだけ鳴る） |

## 💡 ヒント

```toon
hints[5]{target,title,text}:
  "#song-order",曲順,パートの名前を並べると、その順に再生します。
  "#song-play",▶ 再生,書いた曲をこのキーと BPM で鳴らします。
  "#song-xy-pad",XY パッド,触れて動かすと、音階を弾いたりフィルタをかけたりできます。
  "#song-key-stamp",✍️ 入力,オンのあいだは、押した音がそのままトラックに書き足されます。
  "#song-pc-keys",⌨️ PC鍵盤,数字キーの 1 がキーの音です。0 で休符、Shift と組み合わせると半音下げやオクターブの切り替えになります。
```

---

# ⚛️ 分子ビューア

PDB・mmCIF・SDF・XYZ のファイルか PDB ID の原子を 3Dmol で回し、📏 SSIS が原子の距離を数えて DRAgoWing が図にします。ファイルは端末の中だけで読みます。

```toon
app: molecule
words[80]{name,text}:
  geometry-contact,📏 すべて
  hydrogen-bond-candidate,🔗 水素結合
  salt-bridge-candidate,⚡ 塩橋
  disulfide-candidate,🟡 S–S
  phosphate-contact-candidate,⚡ リン酸基
  ionic-contact-candidate,⚡ イオン性
  metal-coordination-candidate,🧲 金属配位
  metal-contact,🧲 金属
  rna-wc-edge-candidate,🧬 WC型接触
  rna-wobble-edge-candidate,🧬 G–U型接触
  water-contact,💧 水
  hetero-contact,🧪 HETATM
  interface-contact,🤝 鎖間
  open,📂 開く
  structure,⚛️ 分子構造
  fetch,⬇️ RCSB
  style,表示
  ballstick,🍡 球棒
  stick,🦯 棒
  sphere,⚪ 球
  line,〰️ 線
  color,色
  element,⚛️ 元素
  chain,🧬 鎖
  spin,回転
  measure,📏 計測
  links,候補線（推定相互作用）の表示切替
  status,📂 PDB・mmCIF・SDF・MOL2・XYZ か 🔎 PDB ID（📂 は端末の外へ出ない）
  view,分子の 3D 表示
  summary,原本・構成情報
  composition,構成元素
  composition_title,⚛️ 構成元素
  composition_note,表示モデルの原子数による割合（未表示・未記録の原子は含まない）。鎖色の場合も凡例は元素色。
  sources,公式原本の出典
  sources_title,📖 原本と公式情報
  no_source,原本未選択
  rcsb,RCSB公式情報
  deposited,登録された接続注釈（全文）
  deposited_note,注釈は原本に記録された値をSSISが転記します。原本にない結合は補完せず、記録がなくても結合の不在を意味せず、登録された接続種別も実験による結合の確定を意味しません。
  deposited_list,原本の接続注釈全件
  sources_note,RCSBの公式記録と、SSISが座標から計算した候補は別情報です。ローカルファイルの公式登録や結合種は推定しません。
  measuring,📏 計測（SSIS · DRAgoWing）
  relationships,原子間の関係（候補）
  relationships_note,SSIS の原本座標・候補の最短300件まで。表示モデルに限らず、結合の証明ではない。
  kinds,接触の分類
  candidates,種類別の推定候補
  candidates_note,各分類はSSISの座標・部位等による候補で、確定した結合ではありません。RNAのWC型・G–U型は原子部位の近接候補で、塩基対の確定ではありません。同じ原子対は複数の分類に属することがあります。グラフで種類を選ぶと、その分類の原子対を再取得します。座標と距離の単位はÅです。
  others,その他の接触
  noscript,3D 表示には JavaScript が必要です。
  atoms_share,"{count} 原子 · {share}%"
  element_total,"表示モデル · {count} 原子（Jmol 元素色）"
  official,"RCSB PDB ID {id} · 公式の原本mmCIFと構造注釈（SSISの推定接触とは別）"
  local,"端末から読み込んだ原本: {name} · PDB公式登録由来とは未確認"
  rcsb_structure,RCSB PDB 構造と公式注釈
  rcsb_mmcif,RCSB 原本mmCIF
  conn_type,"型 {type}"
  conn_distance,"登録距離 {distance} Å"
  conn_line,"原文行 {line}"
  counted,"{title} · {count} 件"
  atom,"モデル {model} / {chain}鎖 {residue}{residue_id} / {element} {name}{altloc} #{id} · ({xyz}) Å"
  relation,"{ends} ｜ {distance} Å ｜ {kinds}（未確定）"
  other_candidate,📏 その他の接触候補
  shown,"{title}（表示中 {count} 件）"
  contacts,"{count} 接触"
  nearest,"（最短 {count}）"
  atoms,"⚛️ {count} 原子"
  no_atoms,原子がありません
  loaded,"⚛️ {name} · {atoms} 原子 · 🧬 {chains} 鎖"
  measure_ready,📏 で SSIS が距離を数える（🐍 初回は Python を読み込む）
  measure_formats,📏 SSIS の計測は PDB / mmCIF
  unsupported,"未対応の形式: {name}"
  pdb_id_rule,PDB ID は 4 文字（例 1CRN）
  preparing,⏳ 🐍 Python（Pyodide）と SSIS を準備中…
  sha_mismatch,原本SHA-256が一致しません
  source_elements,"SSIS 原本 · {count} 原子（全モデル・代替位置を含む）: {elements}"
  element_share,"{symbol} {count}（{share}%）"
  pick_hint,🎯 📏 の棒で距離、🏷️ の棒で種類を選ぶと、その原子が光る（両方なら両方に当てはまるもの）
  measured,"📏 {contacts} 接触（≤ {cutoff} Å）· ⚛️ {atoms} 原子 · 🧬 {chains} 鎖{interfaces} · 🔗 {lines} · 幾何だけの候補（結合の証明ではない）"
  lines_all,"{count} 本"
  lines_some,"{count}／{listed} 本（最短から）"
abbr[6]{name,text}:
  PDB,Protein Data Bank
  mmCIF,macromolecular Crystallographic Information File
  SDF,Structure-Data File
  MOL2,Tripos Mol2
  XYZ,Cartesian coordinate format
  RCSB,Research Collaboratory for Structural Bioinformatics
```

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| 📂 開く | PDB・mmCIF・SDF・MOL2・XYZ のファイルを読む（端末の外へ出ない） |
| 🔎 PDB ID → ⬇️ RCSB | PDB ID から構造を取り寄せる |
| 表示・色 | 🍡 球棒・🦯 棒・⚪ 球・〰️ 線、⚛️ 元素色・🧬 鎖色 |
| 🔄 📷 | 回し続ける・PNG で保存 |
| 📏 計測 | SSIS が原子の距離を数え、DRAgoWing が図にする |
| 🔗 | 候補線（推定した相互作用）を出す・消す |

候補線と原子間の関係は座標から計算した候補で、結合の確定ではありません。

## 💡 ヒント

```toon
hints[3]{target,title,text}:
  "#molecule-id",PDB ID,PDB ID を入れて ⬇️ RCSB を押すと、構造を取り寄せます。
  "#molecule-measure",📏 計測,原子どうしの距離を数えて、近い組を図と表にします。
  "#molecule-links",🔗 候補線,推定した相互作用の線を出し入れします。確定した結合ではありません。
```

---

# 🔺 ピラミッドソート・ウェーブ

280本の虹色バーをシャッフルし、9種のソートで長さ順のピラミッドに並べ直す。並び終わると、白く光る波が上から下へ掃く。ソートはブラウザでは走らない。サイトを組むときに [FluidFullSpeedSimulation](https://github.com/myon-bioinformatics/FluidFullSpeedSimulation) の `pyramid_sort_wave_ffss.run_experiment()`（280本・seed 42）が並べ替えの途中経過（チェックポイント）を記録し、画面はそれを再生する。画面は [PySaiyanWeBoo](https://github.com/myon-bioinformatics/PySaiyanWeBoo) の `pswlib.pyramid_sort_wave.pyramid_sort_wave_html()` が組み立て、このサイトは両方を置くだけで、ソートの実装を持たない。

```toon
app: pyramid-sort-wave
words[1]{name,text}:
  noscript,このデモには JavaScript が必要です。
```

アルゴリズムは Pancake Sort・Tim Sort・Odd-Even Sort・Merge Sort・Patience Sort・Comb Sort・PDQ Sort・Selection Sort・Bogo Sort の9種。Bogo Sort は終わらないので、1000回で打ち切った記録になる。

正本へのリンク：画面の部品は [PySaiyanWeBoo](https://github.com/myon-bioinformatics/PySaiyanWeBoo)、コマ（フレーム）の契約は [ascii_artist](https://github.com/myon-bioinformatics/ascii_artist)、シミュレーションの出力は [FluidFullSpeedSimulation](https://github.com/myon-bioinformatics/FluidFullSpeedSimulation)、図の出力は [DRAgoWing](https://github.com/myon-bioinformatics/DRAgoWing) が持ち、ここには複製しない。着想は [Pyramid Sort Wave の動画](https://www.youtube.com/shorts/wfWsA1MeCyM)。

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| アルゴリズム選択 | 9種のソートから選んで、シャッフルから並べ直す |
| Play / Restart | いまのアルゴリズムの記録を最初から再生する |
| Next | 次のアルゴリズムへ進む |
| Wave Sweep | 並んだピラミッドに、白い完了波だけを流す |
| Speed | 再生の速さを変える |

## 💡 ヒント

```toon
hints[2]{target,title,text}:
  "#pyramid-sort-wave-demo",🔺 ピラミッド,280本のバーが長さ順に並ぶとピラミッドになり、白い波が掃きます。
  "#pyramid-sort-wave-demo .psw-controls",🎛️ 操作,アルゴリズム・再生・次・波・速さはこの列で切り替えます。
```

---

# ✏️ バーチャル・マジックスケッチ

左右2つのダイヤルを回すと、銀色の画面のアルミ粉が削れて線になる。左が横（X）、右が縦（Y）で、両方を回せば斜めや曲線。🫨 で振ると粉が少しずつ戻って絵が薄れ、何度か振ると消える。画面は [PySaiyanWeBoo](https://github.com/myon-bioinformatics/PySaiyanWeBoo) の `pswlib.etch_sketch_ui.etch_sketch_html()` が組み立て、このサイトはその公開デモを置くだけで、ダイヤルや粉の実装を持たない。

```toon
app: etch-sketch
words[7]{name,text}:
  noscript,このデモには JavaScript が必要です。
  shake,🫨 振る
  sensor,📳 センサー
  dial_x,↔️
  dial_y,↕️
  horizontal,↔️ 横のダイヤル
  vertical,↕️ 縦のダイヤル
```

ダイヤルには遊び（バックラッシュ）があり、回す向きを変えた直後は少し空回りする。ペン先は画面の端で止まり、はみ出さない。

正本へのリンク：ダイヤル・遊び・端の止まり・振って消える量のモデルは [FluidFullSpeedSimulation](https://github.com/myon-bioinformatics/FluidFullSpeedSimulation) の `fluidlib/etch_sketch_sim.py`、粉の減り方の参照値は [SciSeqInfSuites](https://github.com/myon-bioinformatics/SciSeqInfSuites)、軌跡と粉の図は [DRAgoWing](https://github.com/myon-bioinformatics/DRAgoWing) の `etch_sketch_svg`、画面の部品は [PySaiyanWeBoo](https://github.com/myon-bioinformatics/PySaiyanWeBoo) が持ち、ここには複製しない。着想は [マジックスケッチの動画](https://youtube.com/shorts/cXhgeMa2aBg)。

## ❓ 使い方

| 操作 | できること |
| --- | --- |
| ↔️ ダイヤル | ドラッグ・ホイールで横に線を引く |
| ↕️ ダイヤル | ドラッグ・ホイールで縦に線を引く |
| ⌨️ 矢印キー・WASD | 画面を選んで押すと、上下左右に線を引く |
| 🫨 振る | 押すたびにアルミ粉が少し戻り、線が薄れる |
| 📳 センサー | スマホの加速度センサーを許可すると、本当に振って消せる |

## 💡 ヒント

```toon
hints[3]{target,title,text}:
  "#etch-sketch-demo .es-canvas",🖍️ 画面,ダイヤルを回すとペン先が動き、通ったところの粉が削れて線になります。
  "#etch-sketch-demo .es-controls",🎛️ ダイヤル,左の ↔️ が横、右の ↕️ が縦。向きを変えた直後は遊びで少し空回りします。
  "#etch-sketch-demo .es-shake",🫨 振る,押すたびに粉が戻って線が薄れます。何度か押すと消えます。
```

---

# 💬 横断チャットのコマンド

ヘッダーの 💬 横断チャット（`scripts/chat.py`）のコマンド一覧です。1行ではなく1件が1コマンドで、
`name`（`/` のあとの名前）・`icon`・`args`（引数の書き方、無ければ空）・`does`（すること）・
`examples`（📇 索引とページのチップに出る例）を持ちます。`typos` は入力ミスの例で、
「もしかして」の見本として索引に出ます。`tools` はページの中の MCP サーバーが並べる
このチャットの道具（`find`・`show`・`onto` と、テスト結果を共有したときだけの
`test_results`）で、`does`（説明）と引数（`name`・`type`・`does`・`need` は必須／任意）を
持ちます。`kinds` は `/find` のファイルの種類で、`name`・`icon` と、コマンドなしで
打ったときの別名 `aliases`（無ければ省略）を持ちます。種類の名前そのものは
`scripts/chat.py` の分類が決める6つ（onto・jsonl・lock・config・test・data）です。
`words` はチャットが言うことの全部です（返事、🤖 `/ask` がモデルに渡す案内文、
チャットのページの文言）。`name` と `text` を持ち、`{error}` のような `{名前}` は
返事ごとに入る値の場所です。`script_` で始まる語はページの JS が、`page_` で始まる語は
チャットのページと 📇 索引（`page_books` は本の名前を「、」で区切り、`page_expect_<コマンド>`
はそのコマンドの期待する返事）が使います。表の列名のように「、」で区切った語もあります。
どの語も `scripts/chat.py` か `scripts/project_pages.py` が名前で呼び、呼ばれない語や
書かれていない語があるとテストが止めます。

コマンドや道具の文言を直す・足すときはこの表だけを直します。`scripts/chat.py` の
`chat_manuscript` が読み、形（名前の重複なし、例が1つ以上あること）を確かめて
`COMMANDS` と `TYPOS` と道具の表と `KINDS`・`KIND_ALIASES` と `WORDS` になります。
ページの中（Pyodide）では、この原稿と TOON コーデックが `chat.py` の横に置かれます。

```toon
commands[18]:
  - name: "help"
    icon: "❓"
    args: ""
    does: "コマンドの一覧"
    examples[1]: "/help"
  - name: "here"
    icon: "📍"
    args: ""
    does: "いま横で開いている道具: 何をするものか、どんな見出しがあるか（画面が教える。/ask もこれを踏まえて答える）"
    examples[1]: "/here"
  - name: "md"
    icon: "📝"
    args: "TEXT"
    does: "Markdown を表示し、見出し・リンク・コードを数える（markdown.py）"
    examples[1]: "/md # 見出し\n\n- [x] **太字** と `code`"
  - name: "table"
    icon: "📊"
    args: "CSV"
    does: "CSV を Markdown の表と罫線の表に（markdown.py・ascii_artist）"
    examples[1]: "/table 道具,行数;markdown,7284;cli_args,1288"
  - name: "ascii"
    icon: "🎨"
    args: "TEXT"
    does: "大きな文字（ascii_artist の banner）"
    examples[1]: "/ascii HELLO"
  - name: "box"
    icon: "📦"
    args: "TEXT"
    does: "文字を枠で囲む（ascii_artist）"
    examples[1]: "/box cross-repo chat"
  - name: "flow"
    icon: "🔀"
    args: "A > B > C"
    does: "流れ図を ASCII と Mermaid に（A, B > C で合流）"
    examples[1]: "/flow 入力, 履歴 > 圧縮 > 出力"
  - name: "compress"
    icon: "🗂"
    args: "TEXT"
    does: "会話を短く（TalkCompress の略語・合意台帳）と、LLM 出力の整理（markdown.py）"
    examples[1]: "/compress As soon as possible, please send me the report. Thank you very much!"
  - name: "mcp"
    icon: "🔌"
    args: "[言葉 | TOOL 値 | TOOL {JSON} | log]"
    does: "ページの中の MCP サーバーと話す（tools/list・tools/call。MAKIMONO の Wikipedia・PokéAPI、キー不要の 🔗 oEmbed（YouTube・Vimeo・SoundCloud・Spotify など URL の形で）・🕸️ Wikidata・🧬 UniProt・🐙 GitHub、このチャットの find・show・onto。結果は Markdown と structuredContent）。log は JSON-RPC と ⚖️ Jev の判定の記録（JSONL）"
    examples[9]: "/mcp","/mcp ditto のポケモン","/mcp https://youtu.be/dQw4w9WgXcQ の題名","/mcp Q6607 って何","/mcp wikidata ギター","/mcp fetch_wikipedia_article 東京タワー","/mcp fetch_pokemon {\"name\": \"ditto\"}","/mcp fetch_wikipedia_artcle {}","/mcp log"
  - name: "find"
    icon: "🔎"
    args: "WORDS [--repo R] [--kind K]"
    does: "リポジトリ横断で JSON / JSONL を探す（K: onto jsonl lock config test data）"
    examples[4]: "onto","/find --kind onto","/find --kind jsonl --repo Aoi","TaxOntOy"
  - name: "show"
    icon: "👀"
    args: "REPO/PATH"
    does: "JSON / JSONL の中身を表にまとめる（そのコミットの raw を読む）"
    examples[1]: "/show TaxOntOy/otl-relations.json"
  - name: "onto"
    icon: "🧬"
    args: "[WORD | 要素 + 要素]"
    does: "オントロジー（OnTautoLogy）: 〇〇を〇〇たらしめる要素と、似たものとの違い。要素を + でつなぐと逆引き"
    examples[3]: "/onto ギター","/onto 撥弦 + フレット","/onto"
  - name: "guess"
    icon: "🎯"
    args: "[y | n | ?]"
    does: "当てっこ。要素を質問し、最後に候補名を確認する。わからないときは ?"
    examples[1]: "/guess"
  - name: "olnm"
    icon: "🧷"
    args: "[ls | grep | like | show | calc | sections] …"
    does: "端末のワンライナー集 OLNM を動かす（探す・読む・もしかして・電卓）"
    examples[4]: "/olnm like uvtets","/olnm show gp","/olnm calc 6 mul 7","/olnm grep json"
  - name: "triage"
    icon: "🧯"
    args: "LOG"
    does: "失敗のログを Err-o-RoadRunner の triage で調べる（✅ FOUND・❔ NOT FOUND・💡 HINT。ページの中で）。JUnit は横断チャット内で前回と比べられる"
    examples[1]: "/triage Traceback (most recent call last):\n  File \"app.py\", line 3, in <module>\n    import numpy\nModuleNotFoundError: No module named 'numpy'"
  - name: "guide"
    icon: "🧭"
    args: "ERROR"
    does: "エラー名の一部やログから、事前生成したナレッジグラフの対処候補と横断CI事例を探す（モデル・通信なし）"
    examples[3]: "/guide ImportError","/guide No module named yaml","/guide モジュールが見つからない"
  - name: "test-results"
    icon: "🧾"
    args: "[WORDS]"
    does: "明示的に共有したテスト結果の集計と失敗名を、この画面で部分検索する"
    examples[2]: "/test-results","/test-results timeout"
  - name: "ask"
    icon: "🤖"
    args: "[--nli] TEXT"
    does: "小さな LLM に聞く（llama.cpp をページの中で。初回だけモデルを読む）。質問が名指すリポジトリの要約・台帳の概念と直前の 🧯 を添え、⚖️ Jev が選んだ 🔌 MCP の道具をモデルが呼ぶ。--nli で候補がないときだけ端末内の判定モデルを使う（初回約 470 MB）。"
    examples[1]: "/ask オントロジーの台帳はどのリポジトリにある？"
typos[3]: "/flwo a > b","/find --kidn onto","/find --kind ont"
tools[4]:
  - name: "find"
    does: "リポジトリ横断で JSON / JSONL のファイルを探す（パスの語・リポジトリ・種類）"
    args[3]:
      - name: "words"
        type: "array"
        does: "パスに含まれる語"
        need: "任意"
      - name: "repo"
        type: "string"
        does: "リポジトリ名"
        need: "任意"
      - name: "kind"
        type: "string"
        does: "種類（onto はオントロジーの台帳）"
        need: "任意"
  - name: "show"
    does: "記録にあるファイル（リポジトリ/パス）の中身を表にまとめる"
    args[1]:
      - name: "target"
        type: "string"
        does: "REPO/PATH"
        need: "必須"
  - name: "onto"
    does: "オントロジーの台帳で概念を定義する（属と種差、似たもの）"
    args[1]:
      - name: "word"
        type: "string"
        does: "概念の名前"
        need: "必須"
  - name: "test_results"
    does: "この画面で共有したテスト結果の集計と失敗名を部分検索する"
    args[1]:
      - name: "query"
        type: "string"
        does: "テスト名またはクラス名の部分一致"
        need: "任意"
kinds[6]:
  - name: "onto"
    icon: "🧬"
    aliases[2]: "オントロジー","ontology"
  - name: "jsonl"
    icon: "🧾"
    aliases[1]: "ndjson"
  - name: "lock"
    icon: "🔒"
  - name: "config"
    icon: "⚙️"
    aliases[1]: "設定"
  - name: "test"
    icon: "🧪"
    aliases[1]: "テスト"
  - name: "data"
    icon: "📊"
words[168]:
  - name: "help_heading"
    text: "## 💬 コマンド"
  - name: "help_command_column"
    text: "コマンド"
  - name: "help_does_column"
    text: "すること"
  - name: "help_footnote"
    text: "🔎 `/` なしの文は横断検索（例: `onto`、`Aoi jsonl`、`TaxOntOy relations`）· ⌨️ 打ち間違いは cli_args が「もしかして」"
  - name: "here_unknown"
    text: "📍 横で開いている道具が分からない（チャットのページで、道具を開いたまま `/here`）"
  - name: "here_ask_hint"
    text: "🤖 `/ask この道具の使い方は？` は、この説明を踏まえて答える"
  - name: "md_headings"
    text: "🧭 見出し"
  - name: "md_links"
    text: "🔗 リンク"
  - name: "md_code"
    text: "💻 コード"
  - name: "table_usage"
    text: "📊 `/table 見出し1,見出し2` の次の行（または `;` の後）に値を"
  - name: "flow_usage"
    text: "🔀 `/flow A > B > C`（2つ以上を `>` でつなぐ）"
  - name: "compress_usage"
    text: "🗂 `/compress 文`"
  - name: "test_results_not_shared"
    text: "🧾 まだテスト結果を共有していません。[横断チャット](#chat)の「テスト結果を取り込む」で「不具合を相談」を押すと、実行中の画面だけで検索できます。"
  - name: "test_results_query_too_long"
    text: "🧾 検索語は160文字までです。"
  - name: "test_results_passed"
    text: "成功"
  - name: "test_results_failed"
    text: "失敗"
  - name: "test_results_skipped"
    text: "スキップ"
  - name: "test_results_xfailed"
    text: "予想された失敗"
  - name: "test_results_xpassed"
    text: "予想外の成功"
  - name: "test_results_error"
    text: "エラー"
  - name: "find_no_index"
    text: "⏸ このビルドはリポジトリ横断の索引を記録していない"
  - name: "find_all"
    text: "すべて"
  - name: "find_repo_column"
    text: "リポジトリ"
  - name: "find_file_column"
    text: "ファイル"
  - name: "find_size_column"
    text: "大きさ"
  - name: "find_kind_column"
    text: "種類"
  - name: "guide_usage"
    text: "🧭 例: `/guide ImportError` · `/guide No module named yaml`"
  - name: "guide_unpublished"
    text: "⏸ 事前生成したエラーガイドが未公開です。/triage は引き続き利用できます。"
  - name: "guide_heading"
    text: "🧭 **以下は原因候補です。修正前に確認してください。**"
  - name: "guide_unavailable"
    text: "⏸ エラーガイドの検証または読み込みができません（{error}）。/triage は引き続き利用できます。"
  - name: "triage_usage"
    text: "🧯 `/triage` の後に失敗のログ（traceback・Node のスタック・JUnit XML・Actions のログ）を貼る"
  - name: "triage_heading"
    text: "### 🧯 Err-o-RoadRunner triage"
  - name: "triage_compare"
    text: "🧾 前回の実行と比べる（新規・継続・解消）→ [💬 横断チャット](#chat)"
  - name: "triage_ask_hint"
    text: "🤖 `/ask この失敗は？` で 💡 を説明（推測）"
  - name: "index_none"
    text: "⏸ 索引なし"
  - name: "compress_length"
    text: "{before} → {after} 文字"
  - name: "compress_unreadable"
    text: "⏸ TalkCompress を読めない（{error}）"
  - name: "test_results_scope"
    text: "失敗・エラー {failures} 件中、共有された先頭 {shared} 件を検索"
  - name: "test_results_summary"
    text: "### 🧾 共有したテスト結果\n\n{summary}\n\n{scope}：{matched} 件一致（最大 {most} 件表示）。"
  - name: "mcp_list_heading"
    text: "## 🔌 ページの中の MCP サーバー（tools/list）"
  - name: "mcp_list_columns"
    text: "道具、⚖️ Jev、必須、説明"
  - name: "mcp_lab_unreadable"
    text: "⏸ MAKIMONO の追加ツールを読めない（このビルドは記録していないか、オフライン）"
  - name: "mcp_list_hint"
    text: "🗣️ `/mcp ditto のポケモン`・`/mcp 道具 値`（key=値 も、JSON も）で tools/call、`/mcp log` で記録（JSONL）"
  - name: "mcp_bad_json"
    text: "❌ 引数が JSON ではない（{error}, {at} 文字目）"
  - name: "mcp_no_tool"
    text: "🤔 どの道具か決められない（`/mcp` で一覧、`/mcp 道具 値` で名指し）"
  - name: "mcp_refused"
    text: "❌ 断る（JSON-RPC のエラー）"
  - name: "mcp_log_empty"
    text: "🧾 まだ記録がない（/ask か /mcp で MCP を話すと、JSON-RPC と ⚖️ Jev の判定が JSONL で残る）"
  - name: "mcp_log_heading"
    text: "### 🧾 MCP の記録"
  - name: "mcp_log_rows"
    text: "{rows} 行（下は最後の {last} 行）"
  - name: "index_unrecorded"
    text: "⚠️ 索引の取得範囲は未記録です。"
  - name: "index_outside"
    text: "ℹ️ このリポジトリは索引の対象外です。"
  - name: "index_count"
    text: "{label} {n} 件"
  - name: "index_truncated_tree"
    text: "部分取得"
  - name: "index_unavailable"
    text: "取得不可"
  - name: "index_partial"
    text: "⚠️ {counts}。未取得のファイルは検索範囲に含まれません。"
  - name: "find_none"
    text: "🔎 {label}: 0 件（索引内）"
  - name: "find_repos"
    text: "📦 リポジトリ: {repos} → `/find --repo {first}`"
  - name: "find_top"
    text: "（上位 {rows} 件）"
  - name: "find_hits"
    text: "🔎 {label}: {hits} 件 · 📦 {repos} リポジトリ{more}"
  - name: "find_show"
    text: "👀 `/show {target}` で中身"
  - name: "show_lines"
    text: "🧾 行"
  - name: "show_bad_lines"
    text: "⚠️ 読めない行"
  - name: "show_bad_json"
    text: "⚠️ JSON として読めない（{error}, {line} 行目）"
  - name: "show_array"
    text: "📚 配列"
  - name: "show_count"
    text: "{n} 件"
  - name: "show_value"
    text: "🔹 値"
  - name: "show_keys"
    text: "🔑 キー"
  - name: "show_columns"
    text: "キー、型、中身・数"
  - name: "show_more_keys"
    text: "…ほか {n} キー"
  - name: "show_unknown"
    text: "❓ 記録にない: `{target}`"
  - name: "show_near"
    text: "🔎 近いもの: `/show {target}`"
  - name: "show_too_big"
    text: "🐘 {size} は大きすぎる（{most} まで）→ [GitHub で開く]({link})"
  - name: "show_unreadable"
    text: "⏸ 読めない（{error}）→ [GitHub で開く]({link})"
  - name: "onto_ledger"
    text: "📚 台帳: {sources}（OnTautoLogy の concepts.jsonl）"
  - name: "few_more"
    text: " …ほか {n}"
  - name: "onto_genus"
    text: "{genus} のうち、"
  - name: "onto_differentia"
    text: "{genus}{differentia} のもの"
  - name: "onto_no_ledger"
    text: "⏸ 概念の台帳（OnTautoLogy の concepts.jsonl）をこのビルドの索引から読めない"
  - name: "onto_tie"
    text: "🏷 **{text}** は {n} つ: "
  - name: "onto_also"
    text: " · ほかに "
  - name: "onto_count"
    text: "🧬 **{concepts}** 概念 · 🤝 似ている組 **{similar}**"
  - name: "onto_examples"
    text: "例: `/onto ギター`（〇〇を〇〇たらしめるもの）· `/onto 撥弦 + フレット`（要素から逆引き）· `/guess`（当てっこ）"
  - name: "onto_having"
    text: "🔁 **{query}** を全部もつもの: "
  - name: "onto_only"
    text: "✅ **{name}** だけ → `/onto {name}`"
  - name: "onto_matched"
    text: "⚠️ {n} つ（{names}）"
  - name: "onto_none"
    text: "🫥 台帳にない"
  - name: "onto_tell_apart"
    text: "➕ 見分けるなら: `/onto {query} + {more}`"
  - name: "onto_unknown"
    text: "❓ 台帳にない: **{text}**"
  - name: "maybe_list"
    text: "⌨️ もしかして: {near}"
  - name: "onto_hint"
    text: "`/onto` で台帳の一覧（要素は + でつなぐと逆引き）"
  - name: "onto_unobserved"
    text: "⏸ 要素はまだ観測されていない（似たもの: {similar}）"
  - name: "onto_roundtrip"
    text: "（🔁 逆引き {verdict}）"
  - name: "onto_unique"
    text: "✅ これだけ"
  - name: "onto_columns"
    text: "似たもの、🤝 共通、🆚 {text}だけ、🆚 相手だけ"
  - name: "onto_no_similar"
    text: "🤝 似たものはまだない"
  - name: "onto_keys"
    text: "🔑 決め手（それだけで {text}）: {keys}"
  - name: "onto_elements"
    text: "🧩 要素 {n}: "
  - name: "guess_stop"
    text: "🎯 おしまい（`/guess` でもう一度）"
  - name: "guess_inconsistent"
    text: "⏸ 概念の台帳に不整合があるため、当てっこを始められない"
  - name: "guess_unobserved"
    text: "⏸ 台帳に要素を観測した概念がない"
  - name: "guess_start"
    text: "🎯 台帳の {n} 個から思い浮かべて（{names}）。はい＝`y`・いいえ＝`n`・わからない＝`?`"
  - name: "guess_how"
    text: "🎯 `y`（はい）・`n`（いいえ）・`?`（わからない）で答えて（やめるなら `/guess stop`）"
  - name: "guess_name"
    text: "候補は **{name}**。思い浮かべたものと同じ？"
  - name: "guess_element"
    text: "『**{element}**』？（のこり {left}）"
  - name: "guess_got"
    text: "🎯 それは **{name}**！ {n} 問で"
  - name: "guess_onto"
    text: "🧬 `/onto {name}` で、何が {name} を {name} にしているか"
  - name: "guess_unconfirmed"
    text: "🫥 台帳の候補を確認できなかった（`/guess` でもう一度）"
  - name: "guess_tie"
    text: "🤷 見分けられない: {names}"
  - name: "guess_lost"
    text: "🫥 当てられなかった（`/onto` で台帳の一覧）"
  - name: "olnm_count"
    text: "🧷 **OLNM**: 端末の bash/zsh で使うワンライナー **{n}** 本（olnm.py 1 ファイル）"
  - name: "olnm_examples"
    text: "例: `/olnm ls git` · `/olnm grep json` · `/olnm like uvtets` · `/olnm show gp` · `/olnm calc 6 mul 7`"
  - name: "olnm_install"
    text: "⬇️ 端末に入れる"
  - name: "olnm_calc_error"
    text: "🧮 ⚠️ {error}（数と + - * / ** % と mul div pow lpar rpar）"
  - name: "olnm_terminal_only"
    text: "▶️ `olnm {sub}` は端末で（ブラウザでは探す・読む・電卓まで）"
  - name: "olnm_unknown"
    text: "❓ そのワンライナーはない: `{name}`"
  - name: "olnm_nothing"
    text: "（なし）"
  - name: "olnm_run_here"
    text: "▶️ 端末で `{name}`（olnm を入れたシェル）"
  - name: "ask_similar"
    text: "（似たもの: {similar}）"
  - name: "ask_default"
    text: "こんにちは"
  - name: "ask_system"
    text: "あなたは myon-bioinformatics のポートフォリオにある横断チャットの案内役。日本語で、短く、Markdown で答える。下の資料にあることを根拠にし、分からないことは分からないと言う。索引にない情報の有無は断定しない。道具はコマンドで: {commands}（概念は /onto 名前、ファイルは /show リポジトリ/パス）。"
  - name: "ask_here"
    text: "いま横で開いている道具（「これ」「この道具」はこれのこと）: {here}"
  - name: "ask_heading"
    text: "- 見出し: {label}"
  - name: "ask_repos"
    text: "リポジトリ: {names}"
  - name: "ask_repo_summaries"
    text: "関係しそうなリポジトリ（README の要約）"
  - name: "ask_concepts"
    text: "台帳の概念（OnTautoLogy）"
  - name: "ask_files"
    text: "記録にあるファイル: {files}"
  - name: "ask_tools"
    text: "資料が足りなければ道具（{tools}）を呼んでよい。道具の結果は事実として使う。"
  - name: "ask_report"
    text: "共有済みテスト結果: 失敗・エラー {failures}件、共有された失敗名 {shared}件。原文・例外メッセージ・スタックは未共有。原因は断定せず、必要な証拠を尋ねる。"
  - name: "ask_report_tool"
    text: " 名前と集計は test_results で確認できる。"
  - name: "ask_triage"
    text: "直前の 🧯 triage（FOUND は事実、HINT は推測。説明は推測として書く）:"
  - name: "ask_no_tools"
    text: "道具なし"
  - name: "ask_nli_failed"
    text: "⚠️ 判定モデルを使えなかったため、通常の道具選択で続けました。"
  - name: "help_hint"
    text: "`/help` で一覧"
  - name: "ask_page_only"
    text: "🤖 `/ask` はチャットのページで、ブラウザの中の llama.cpp（wllama）が答える"
  - name: "maybe"
    text: "⌨️ もしかして `{typed}`"
  - name: "script_python_failed"
    text: "⚠️ Python: {error} · 送信で再試行"
  - name: "script_nli_loading"
    text: "⏳ ⚖️ 判定モデル（初回 約470 MB）…"
  - name: "script_warm"
    text: "🔥 /ask の 🤖 llama.cpp を先に温めますか？ 📦 約 560 MB（初回だけ・あとはブラウザが保持）· 📶 Wi-Fi 推奨"
  - name: "script_warm_frugal"
    text: " · ⚠️ いまはデータ節約中か低速回線"
  - name: "script_report_invalid"
    text: "有効なJUnit XMLを貼り付けてください。共有していません。"
  - name: "script_report_opening"
    text: "チャットを開いています。"
  - name: "script_report_shared"
    text: "集計と失敗名をチャットに共有しました。質問を編集して送信できます。"
  - name: "script_report_question"
    text: "/ask このテスト結果の不具合がわかる？"
  - name: "script_report_failed"
    text: "チャットに共有できませんでした。"
  - name: "script_send"
    text: "💬 送る"
  - name: "script_python_loading"
    text: "⏳ 🐍 Python（Pyodide）を読み込み中…"
  - name: "page_books"
    text: "📝 Markdown、🎨 ASCII art、🗂 圧縮 · 🔌 MCP、🔎 JSON / JSONL、🧬 オントロジー、🧷 OLNM、🧯 失敗 · 🤖 LLM、⌨️ もしかして"
  - name: "page_expect_compress"
    text: "🗂 TalkCompress の短い文と 📏 文字数（TalkCompress は公開時に記録）"
  - name: "page_expect_mcp"
    text: "🔌 ページの中の MCP サーバーが答える（✅ tools/call・⚠️ isError・❌ JSON-RPC のエラー。MAKIMONO のコードは公開時に記録）"
  - name: "page_expect_find"
    text: "🔎 公開時に取得できた JSON / JSONL の索引から検索"
  - name: "page_expect_show"
    text: "👀 そのコミットの raw を読んで表に"
  - name: "page_expect_here"
    text: "📍 いま横で開いている道具の名前・自己紹介・見出し（画面がメッセージと一緒に教える）"
  - name: "page_expect_onto"
    text: "🧬 OnTautoLogy の概念の台帳（concepts.jsonl、索引のコミットの raw）から、属（似たものと共通）と種差（決め手）"
  - name: "page_expect_guess"
    text: "🎯 台帳の概念を 1 つ思い浮かべて y / n / ? で回答。最後に候補名を確認する"
  - name: "page_expect_guide"
    text: "🧭 CCCCに事前保存されたエラー型のグラフと部分検索索引。CI事例と原因候補・確認手順を表示（公開時に記録）"
  - name: "page_expect_typo"
    text: "⌨️ もしかして: 入力ミスに近いコマンドや引数を提案する"
  - name: "page_expect_ask"
    text: "🤖 質問を送ると初回だけ約 560 MB のモデルを読み、端末の中で答える（⚡ WebGPU があれば GPU、なければ 🧮 CPU 1 スレッド）。`/ask --nli 質問` は候補が空のときに判定モデルを端末内に読み込む（初回のみ約 470 MB）。⚖️ Jev が渡した道具と 🔧 モデルが呼んだ道具（✅ 実行・❌ 渡していない／型が合わない）を答えの上に並べる"
  - name: "page_label"
    text: "横断チャット"
  - name: "page_description"
    text: "markdown.py・ascii_artist・cli_args・TalkCompress・MAKIMONO・OnTautoLogy・OLNM・Err-o-RoadRunner をページの中の Python で。公開リポジトリの JSON / JSONL を索引から検索できる。🔌 /mcp はページの中の MCP サーバー（Wikipedia・PokéAPI・oEmbed・Wikidata・UniProt・GitHub・索引・台帳）、🤖 /ask は llama.cpp が端末の中で答え、⚖️ Jev が選んだその道具を呼ぶ。送った文はどこにも送らない（/show は GitHub の raw を、/ask はモデルを読むだけ。🔌 API の道具だけは、その引数をその API へ）。"
  - name: "page_index"
    text: "📇 道具"
  - name: "page_report_share"
    text: "💬 不具合を相談"
  - name: "page_report_scope"
    text: "集計と先頭100件の失敗名のみ。原文は共有しません。"
  - name: "page_open"
    text: "💬 チャットを開く"
  - name: "page_open_note"
    text: "（ヘッダーの 💬。どの道具の横でも開いたまま使える）"
  - name: "page_report_summary"
    text: "🧾 テスト結果を取り込む（JUnit XML）"
  - name: "page_junit"
    text: "JUnit 形式のテスト結果 XML"
  - name: "page_noscript"
    text: "⏸ このチャットは JavaScript と Pyodide で動く。📇 索引のコマンドは scripts/chat.py でも試せる。"
  - name: "page_asleep"
    text: "💤 🐍 開くと Python（Pyodide）を読み込む"
```

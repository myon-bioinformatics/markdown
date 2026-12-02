"""Learning-document structure must not drop equations or comparison tables."""
import markdown as md


def test_math_preserves_complete_source_and_line_ranges():
    source = "# Example\n\n$$\nVar(aX+b)=a^2 Var(X)\n\nE[Y]=aE[X]+b\n$$\n\n\\[x^2\\]\n"
    blocks = md.extract_display_math(source)
    assert blocks == [
        {"start_line": 3, "end_line": 7, "delimiter": "$$",
         "source": "$$\nVar(aX+b)=a^2 Var(X)\n\nE[Y]=aE[X]+b\n$$"},
        {"start_line": 9, "end_line": 9, "delimiter": r"\[", "source": r"\[x^2\]"},
    ]


def test_no_display_math_in_code_comments_or_unterminated_text():
    src = "Price $$50 here.\n`$$not math$$`\n\n```md\n$$\nx\n$$\n```\n<!--\n$$hidden$$\n-->\n\n\\[\nnever closed"
    assert md.extract_display_math(src) == []


def test_strip_keeps_formula_table_and_paragraph_boundaries():
    src = "# 具体例\n削除する文章。\n\n$$\n0\\leq p\\leq 1\n$$\n\n# 小問\n説明文\n\n| 選択肢 | 値 |\n| --- | ---: |\n| A | 0 |\n| B | 2 |\n\n# 解説\n普通の文章。\n\n$$p=0.5$$\n"
    out = md.strip_prose_keep_structure(src)
    assert "削除する文章" not in out and "普通の文章" not in out
    assert "$$\n0\\leq p\\leq 1\n$$" in out
    assert "| 選択肢 | 値 |\n| --- | ---: |\n| A | 0 |\n| B | 2 |" in out
    assert "# 解説\n\n$$p=0.5$$" in out
    assert "plain | text" not in md.strip_prose_keep_structure("plain | text\nnot a delimiter\n")


def test_fenced_examples_remain_verbatim():
    code = "```md\n$$fake$$\n| A | B |\n| --- | --- |\n```\n"
    assert md.extract_display_math(code) == []
    assert md.strip_prose_keep_structure(code) == code

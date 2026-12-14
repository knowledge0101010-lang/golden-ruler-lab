"""이도 (세종) 단위 테스트."""

from __future__ import annotations

import unittest
from pathlib import Path

from geumcheok.cli import main as cli_main
from geumcheok.lex import keyword_set, tokenize
from geumcheok.translate import transpile, transpile_to_cangjie, transpile_to_han

_ROOT = Path(__file__).resolve().parents[1]
_EXAMPLE = _ROOT / "examples" / "안녕.ido"


class TestTranslate(unittest.TestCase):
    def test_cangjie_keywords(self) -> None:
        src = "기능 f(값: 정수): 정수 { 반환 값 }\n메인() { 불변 x = 1\n출력(\"a\") }"
        out = transpile_to_cangjie(src)
        self.assertIn("func f", out)
        self.assertIn("Int64", out)
        self.assertIn("return", out)
        self.assertIn("main(", out)
        self.assertNotIn("func main", out)
        self.assertIn("let x", out)
        self.assertIn("println", out)

    def test_han_aliases(self) -> None:
        src = "기능 f() { 불변 x = 1 }"
        out = transpile_to_han(src)
        self.assertIn("함수", out)
        self.assertIn("상수", out)

    def test_strings_and_comments_are_not_translated(self) -> None:
        src = '출력("기능 반환") // 기능\n/* 반환 */ 기능 f() { 반환 1 }'
        out = transpile_to_cangjie(src)
        self.assertIn('println("기능 반환")', out)
        self.assertIn("// 기능", out)
        self.assertIn("/* 반환 */", out)
        self.assertIn("func f()", out)
        self.assertIn("return 1", out)

    def test_unknown_host_rejected(self) -> None:
        with self.assertRaises(ValueError):
            transpile("기능 f() {}", host="rust")

    def test_example_file(self) -> None:
        text = _EXAMPLE.read_text(encoding="utf-8")
        cj = transpile(text, host="cangjie")
        self.assertIn("func double", cj)
        self.assertIn("println", cj)


class TestLex(unittest.TestCase):
    def test_keywords_detected(self) -> None:
        src = _EXAMPLE.read_text(encoding="utf-8")
        kws = keyword_set(src)
        self.assertIn("기능", kws)
        self.assertIn("불변", kws)
        self.assertIn("가변", kws)
        self.assertIn("출력", kws)
        self.assertIn("메인", kws)

    def test_tokenize_count(self) -> None:
        toks = tokenize("기능 a() { 반환 1 }")
        kinds = [t.kind for t in toks]
        self.assertIn("keyword", kinds)
        self.assertTrue(any(t.value == "기능" for t in toks))


class TestCli(unittest.TestCase):
    def test_lex_missing_file_returns_1(self) -> None:
        self.assertEqual(cli_main(["lex", "no-such-file.ido"]), 1)

    def test_translate_missing_file_returns_1(self) -> None:
        self.assertEqual(cli_main(["translate", "no-such-file.ido"]), 1)


if __name__ == "__main__":
    unittest.main()

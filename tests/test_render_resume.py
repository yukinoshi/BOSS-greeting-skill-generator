"""Run from the project root with python -m unittest discover -s tests."""

import re
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "resume-optimizer" / "scripts"))
import render_resume


class BodyText(HTMLParser):
    blocks = {"h1", "h2", "h3", "li", "p"}

    def __init__(self):
        super().__init__()
        self.tags = []
        self.lines = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        if tag in self.blocks:
            self.current = ""

    def handle_data(self, data):
        if self.current is not None:
            self.current += data

    def handle_endtag(self, tag):
        if tag in self.blocks:
            self.lines.append(self.current)
            self.current = None


class ExportTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "简历 原稿.md"
        self.target = self.root / "简历.html"

    def test_html_round_trip(self):
        self.source.write_text(
            "# 李一\n\n求职意向：后端开发\n## 工作经历\n### 实习｜2025.06\n"
            "- C++ & Python\n- 输出 <script> 示例\n## 教育经历\n本科\n",
            encoding="utf-8-sig",
        )
        render_resume.export(self.source, self.target)
        parsed = BodyText()
        parsed.feed(self.target.read_text(encoding="utf-8"))
        self.assertEqual(parsed.lines, [
            "李一", "求职意向：后端开发", "工作经历", "实习｜2025.06",
            "C++ & Python", "输出 <script> 示例", "教育经历", "本科",
        ])
        self.assertNotIn("script", parsed.tags)
        self.assertEqual(parsed.tags.count("li"), 2)

    def test_private_material_rejected_before_printing(self):
        cases = [
            ("candidate-profile.md", "# 某人\n内部资料"),
            ("resume-review-v2.md", "# 某人\n问题"),
            ("renamed.md", "# Candidate Profile\n## 工作经历"),
            ("resume.md", "# 姓名\n- 项目【来源：口述】"),
            ("resume.md", "# 姓名\n  ## 披露限制\n- 隐去客户名"),
        ]
        target = self.target.with_suffix(".pdf")
        with patch.object(render_resume, "print_pdf") as printer:
            for name, text in cases:
                with self.subTest(name=name, text=text):
                    source = self.root / name
                    source.write_text(text, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        render_resume.export(source, target)
                    self.assertFalse(target.exists())
            printer.assert_not_called()

    def test_masked_contact_and_project_title_are_plain_text(self):
        result = render_resume.render("# 林岚\n电话：138****1234\n### 财务核对单自动化｜2025")
        self.assertIn("138****1234", result)
        self.assertIn("财务核对单自动化", result)

    def test_browser_search_skips_document_directory(self):
        with patch.object(render_resume.sys, "platform", "win32"), \
             patch.dict(render_resume.os.environ, {}, clear=True), \
             patch.object(render_resume.os, "get_exec_path", return_value=[".", str(Path.cwd())]), \
             patch.object(Path, "is_file", return_value=True), \
             patch.object(render_resume.os, "access", return_value=True):
            with self.assertRaises(ValueError):
                render_resume.find_browser()

    def test_never_overwrites(self):
        self.source.write_text("# 姓名\n工作经历", encoding="utf-8")
        self.target.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            render_resume.export(self.source, self.target)
        self.assertEqual(self.target.read_bytes(), b"keep")

    def test_invalid_input_leaves_no_output(self):
        for text in ("", "无标题", "# 姓名\n# 另一份", "# 姓名\n| 数据 |", "# 姓名\n**投递**"):
            with self.subTest(text=text):
                self.source.write_text(text, encoding="utf-8")
                with self.assertRaises(ValueError):
                    render_resume.export(self.source, self.target)
                self.assertFalse(self.target.exists())

    def test_print_failure_leaves_no_pdf(self):
        self.source.write_text("# 姓名\n工作经历", encoding="utf-8")
        target = self.target.with_suffix(".pdf")
        with patch.object(render_resume, "find_browser", side_effect=ValueError):
            with self.assertRaises(ValueError):
                render_resume.export(self.source, target)
        self.assertFalse(target.exists())

    def test_example_pdf_text_in_reading_order(self):
        try:
            import pdfplumber
            render_resume.find_browser()
        except (ImportError, ValueError):
            self.skipTest("PDF round trip needs pdfplumber and a Chromium browser")
        source = ROOT / "examples" / "resume.md"
        target = self.target.with_suffix(".pdf")
        render_resume.export(source, target)
        with pdfplumber.open(target) as pdf:
            actual = "\n".join(page.extract_text() for page in pdf.pages)
        expected = re.sub(r"^(?:#{1,3}|-) ", "", source.read_text(encoding="utf-8"), flags=re.M)
        self.assertEqual(re.sub(r"[\s•]", "", actual), re.sub(r"\s", "", expected))


if __name__ == "__main__":
    unittest.main()

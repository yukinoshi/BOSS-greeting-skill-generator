"""Render the skill's plain, single-column Markdown as standalone HTML or PDF."""

import argparse
import os
import re
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

STYLE = """
@page { size: A4; margin: 18mm 19mm; }
* { box-sizing: border-box; }
body { margin: 0; color: #203246; font: 11.25pt/1.7 Arial, "Microsoft YaHei",
       "PingFang SC", "Noto Sans CJK SC", sans-serif; overflow-wrap: anywhere; }
h1, h2, h3 { line-height: 1.45; break-after: avoid; }
h1 { margin: 0; font-size: 24pt; color: #12273d; }
h2 { margin: 1.25em 0 .6em; font-size: 13pt; color: #086962;
     border-bottom: 1px solid #a8c9c8; padding-bottom: .28em; }
h3 { margin: 1em 0 .3em; font-size: 11.75pt; color: #12273d; }
h2 + h3 { margin-top: .65em; }
h3 span { font-weight: normal; font-size: 10.5pt; color: #465a6a; }
p, ul { margin: .3em 0; }
ul { padding-left: 1.25em; }
li { margin: .45em 0; break-inside: avoid; text-wrap: pretty; }
li::marker { color: #086962; }
@media screen {
  html { background: #eef2f5; }
  body { background: white; max-width: 210mm; margin: 2em auto; padding: min(8vw, 18mm); }
}
"""


def render(markdown):
    """Interpret only headings, flat bullet lists and plain lines. Never run HTML."""
    lines = [line.strip() for line in markdown.splitlines() if line.strip()]
    if len(lines) < 2 or not lines[0].startswith("# "):
        raise ValueError("首行需为「# 姓名」或简历标题，之后填写正文。")
    internal = (r"【来源\s*[：:]|^# Candidate Profile|^# .*核对单|"
                r"^#{1,3}\s+(待确认|披露限制|硬性约束|仅供本人)")
    if re.search(internal, "\n".join(lines), re.M):
        raise ValueError("检测到画像或内部核对信息，请只导出已经核对的投递正文。")
    if re.search(r"(?<!\*)\*\*[^*\n]+\*\*(?!\*)|`|\]\(", markdown):
        raise ValueError("请去掉行内 Markdown 标记，将链接写成完整网址。")
    title = escape(lines[0][2:].strip())
    body = [f"<h1>{title}</h1>"]
    in_list = False
    for line in lines[1:]:
        if line.startswith(("# ", "####", ">", "|", "~~~", "* ")):
            raise ValueError("仅支持一个主标题、二三级标题、短横线列表和纯文本段落。")
        bullet = line.startswith("- ")
        if bullet != in_list:
            body.append("<ul>" if bullet else "</ul>")
            in_list = bullet
        tag, content = "p", line
        for prefix, kind in (("## ", "h2"), ("### ", "h3"), ("- ", "li")):
            if line.startswith(prefix):
                tag, content = kind, line[len(prefix):].strip()
                break
        content = escape(content)
        if tag == "h3":
            content = re.sub(r"(｜\s*\d{4}[^｜]*)$", r"<span>\1</span>", content)
        body.append(f"<{tag}>{content}</{tag}>")
    if in_list:
        body.append("</ul>")
    language = "zh-CN" if re.search(r"[\u4e00-\u9fff]", markdown) else "en"
    return (
        f'<!doctype html><html lang="{language}"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{title}</title><style>{STYLE}</style></head>\n<body>\n"
        + "\n".join(body) + "\n</body></html>\n"
    )


def find_browser():
    if sys.platform == "win32":
        for base in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
            if base in os.environ:
                for app in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
                    path = Path(os.environ[base]) / app
                    if path.is_file():
                        return str(path)
    if sys.platform == "darwin":
        for app in ("Google Chrome", "Microsoft Edge", "Chromium"):
            path = Path(f"/Applications/{app}.app/Contents/MacOS/{app}")
            if path.is_file():
                return str(path)
    # Some Windows versions of shutil.which search the document folder first.
    names = ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge")
    cwd = Path.cwd().resolve()
    for entry in os.get_exec_path():
        folder = Path(entry)
        if not folder.is_absolute() or folder.resolve() == cwd:
            continue
        for name in names:
            path = folder / (name + ".exe" if sys.platform == "win32" else name)
            if path.is_file() and os.access(path, os.X_OK):
                return str(path)
    raise ValueError("未找到 Chrome、Edge 或 Chromium。可指定 -o resume.html 后手动打印。")


def print_pdf(html):
    browser = find_browser()
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder).resolve()
        source, target = root / "resume.html", root / "resume.pdf"
        source.write_text(html, encoding="utf-8")
        result = subprocess.run(
            [browser, "--headless", "--disable-background-networking",
             "--no-first-run", "--no-pdf-header-footer", "--disable-extensions",
             f"--user-data-dir={root / 'profile'}", f"--print-to-pdf={target}", source.as_uri()],
            capture_output=True, timeout=60,
        )
        data = target.read_bytes() if target.is_file() else b""
        if result.returncode or not data.startswith(b"%PDF-"):
            raise ValueError("浏览器导出 PDF 失败。可先导出 HTML 再手动打印。")
        return data


def export(source, target):
    suffix = target.suffix.lower()
    if suffix not in {".pdf", ".html"}:
        raise ValueError("输出扩展名必须是 .html 或 .pdf。")
    if target.exists():
        raise FileExistsError(f"文件已存在，请另取文件名：{target}")
    if source.stem.lower().startswith(("candidate-profile", "resume-review")):
        raise ValueError("请只导出投递正文，勿使用画像或内部核对单。")
    html = render(source.read_text(encoding="utf-8-sig"))
    data = print_pdf(html) if suffix == ".pdf" else html.encode("utf-8")
    with target.open("xb") as file:
        file.write(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path, help="投递版 Markdown")
    parser.add_argument("-o", "--output", type=Path, required=True, help="新的 .html 或 .pdf 文件")
    args = parser.parse_args()
    try:
        export(args.resume, args.output)
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        parser.error(str(error))
    print(args.output.resolve())


if __name__ == "__main__":
    main()

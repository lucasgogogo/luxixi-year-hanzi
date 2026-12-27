"""离线填充模板。浏览器负责绘制，脚本只保存并核对返回的文件。"""
import argparse
import base64
import html
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unicodedata


HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
PNG = b"\x89PNG\r\n\x1a\n"


def arguments():
    p = argparse.ArgumentParser(description="离线制作年度汉字海报或藏字参考图", allow_abbrev=False)
    p.add_argument("--char", required=True, help="一个汉字")
    p.add_argument("--art", type=Path, help="本地 PNG、JPEG 或 WebP 插画")
    p.add_argument("--lines", nargs=3, metavar=("第一行", "第二行", "第三行"))
    p.add_argument("--guide", action="store_true", help="只生成 1024 × 1024 参考图")
    p.add_argument("--html-only", action="store_true", help="只保存可离线打开的 .html 文件")
    p.add_argument("--out", required=True, type=Path, help="新文件路径，已有文件不会被覆盖")
    a = p.parse_args()
    if len(a.char) != 1 or not (a.char == "〇" or unicodedata.name(a.char, "").startswith(
            ("CJK UNIFIED IDEOGRAPH-", "CJK COMPATIBILITY IDEOGRAPH-"))):
        p.error("--char 需要一个汉字。")
    if a.guide:
        if a.art or a.lines:
            p.error("--guide 无需 --art 或 --lines，请去掉这两个参数。")
    elif not a.art or not a.lines:
        p.error("制作海报需要 --art 和 --lines 后的三行小结。")
    elif any(not s.strip() or s.splitlines() != [s] for s in a.lines):
        p.error("小结每行须有文字，行内不能再换行。")
    suffix = ".html" if a.html_only else ".png"
    if a.out.suffix.lower() != suffix:
        p.error(f"--out 请使用 {suffix} 后缀。")
    if a.out.exists() or a.out.is_symlink():
        p.error(f"输出文件已存在，请换一个文件名。{a.out}")
    if not a.out.parent.is_dir():
        p.error(f"输出目录不存在。{a.out.parent}")
    return a


def data_url(path, required=None):
    data = path.read_bytes()
    if data.startswith(PNG):
        mime = "image/png"
    elif data.startswith(b"\xff\xd8\xff"):
        mime = "image/jpeg"
    elif data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        mime = "image/webp"
    elif required == "font/woff2" and data.startswith(b"wOF2"):
        mime = required
    else:
        raise ValueError(f"无法识别素材格式。{path}")
    if required and mime != required:
        raise ValueError(f"素材格式应为 {required}。{path}")
    return f"data:{mime};base64," + base64.b64encode(data).decode("ascii")


def page(a):
    template = (HERE / "poster.html").read_text(encoding="utf-8-sig")
    if template.count("__PAYLOAD__") != 1:
        raise ValueError("poster.html 需要且只能有一个 __PAYLOAD__ 占位符。")
    layout = hashlib.sha256((ASSETS / "frame.png").read_bytes()).hexdigest()
    if layout != "06af9124364944f9ef39598fc1235cade3418742adb0221b9625ca6c869803d3":
        raise ValueError("底版与定稿不一致，请使用完整的原版技能包。")
    if any(len(line) > 20 for line in (a.lines or [])):
        raise ValueError("小结每行最多二十字，请先缩短文字。")
    payload = dict(char=a.char, lines=a.lines or [], guide=a.guide,
                   art=data_url(a.art) if a.art else "",
                   frame=data_url(ASSETS / "frame.png", "image/png"),
                   font=data_url(ASSETS / "song.woff2", "font/woff2"))
    # 即使小结包含 </script>，也须保持为字符串内容。
    safe = json.dumps(payload, ensure_ascii=True).translate(
        str.maketrans({"<": r"\u003c", ">": r"\u003e", "&": r"\u0026"}))
    return template.replace("__PAYLOAD__", safe).encode("utf-8")


def browser():
    if os.name == "nt":
        for var in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
            if var in os.environ:
                for exe in ("Google/Chrome/Application/chrome.exe",
                            "Microsoft/Edge/Application/msedge.exe", "Chromium/Application/chrome.exe"):
                    path = Path(os.environ[var]) / exe
                    if path.is_file():
                        return str(path)
    elif sys.platform == "darwin":
        for root in (Path("/Applications"), Path.home() / "Applications"):
            for name in ("Google Chrome", "Microsoft Edge", "Chromium"):
                path = root / f"{name}.app/Contents/MacOS" / name
                if path.is_file():
                    return str(path)
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable",
                 "microsoft-edge", "microsoft-edge-stable", "chrome", "msedge"):
        exe = shutil.which(name)
        if exe:
            return exe
    raise ValueError("未找到本地浏览器。可改用 --html-only --out poster.html。")


def extract(dom, expected):
    match = re.search(rb'<pre\b[^>]*\sid="result"[^>]*>(.*?)</pre>', dom, re.S)
    result = match[1].strip() if match else b""
    if result.startswith(b"ERROR:"):
        raise ValueError(html.unescape(result[6:].decode("utf-8", "replace")))
    prefix = b"data:image/png;base64,"
    if not result.startswith(prefix):
        raise ValueError("浏览器未返回成图。可用 --html-only 保存页面，打开后查看提示。")
    data = base64.b64decode(result[len(prefix):], validate=True)
    if (len(data) < 45 or not data.startswith(PNG + b"\x00\x00\x00\rIHDR")
            or not data.endswith(b"\x00\x00\x00\x00IEND\xaeB\x60\x82")):
        raise ValueError("浏览器返回的 PNG 文件不完整。")
    width, height = struct.unpack_from(">II", data, 16)
    if (width, height) != expected:
        raise ValueError(f"尺寸为 {width} × {height}，应为 {expected[0]} × {expected[1]}。")
    return data


def render(source, guide):
    exe = browser()
    with tempfile.TemporaryDirectory(prefix="hanzi-") as tmp:
        root = Path(tmp).resolve()
        doc = root / "poster.html"
        doc.write_bytes(source)
        command = [exe, "--headless", "--dump-dom", "--virtual-time-budget=15000",
                   f"--user-data-dir={root / 'profile'}", "--no-first-run", "--no-default-browser-check",
                   "--disable-extensions", "--disable-sync", "--disable-background-networking",
                   "--disable-component-update", "--force-color-profile=srgb", "--host-resolver-rules=MAP * ~NOTFOUND",
                   doc.as_uri()]
        run = subprocess.run(command, cwd=root, capture_output=True, timeout=60, stdin=subprocess.DEVNULL)
        if run.returncode:
            detail = run.stderr[-600:].decode("utf-8", "replace").strip()
            raise ValueError(f"浏览器退出码 {run.returncode}。{detail}")
        return extract(run.stdout, (1024, 1024) if guide else (948, 1659))


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    a = arguments()
    try:
        source = page(a)
        output = source if a.html_only else render(source, a.guide)
        with a.out.open("xb") as dest:
            dest.write(output)
    except subprocess.TimeoutExpired:
        sys.exit("浏览器渲染超过 60 秒。可改用 --html-only --out poster.html。")
    except (OSError, ValueError) as exc:
        sys.exit(f"生成失败。{exc}")
    print(a.out.resolve())


if __name__ == "__main__":
    main()

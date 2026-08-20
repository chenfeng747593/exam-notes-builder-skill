#!/usr/bin/env python3
"""Exam Notes Builder — PDF Renderer. Pipeline: MD→Pandoc HTML5→KaTeX→CSS→Edge/Chrome→PDF"""
import sys, os, re, subprocess, socket, http.server, threading, argparse, time
from functools import partial

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD_DIR = os.path.join(PROJECT_ROOT, ".build")
KATEX_DIR = os.path.join(PROJECT_ROOT, "renderer", "vendor", "katex")
CSS_PATH = os.path.join(PROJECT_ROOT, "renderer", "reference-print.css")


# ── Preflight ─────────────────────────────────────────────
def preflight(md_path, strict=True):
    """5 checks: $pairs, braces, begin/end, hard-breaks, empty blocks."""
    errors, warnings = [], []
    with open(md_path, "r", encoding="utf-8") as f:
        text = f.read()
    # Strip fenced and inline code
    cleaned = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    cleaned = re.sub(r"`[^`]+`", "", cleaned)

    # 1. $ / $$ pairs
    if len(re.findall(r"(?<!\$)\$(?!\$)", cleaned)) % 2 != 0:
        errors.append("Unpaired $ delimiters")
    if cleaned.count("$$") % 2 != 0:
        errors.append("Unpaired $$ delimiters")

    # 2. Brace balance in math
    for m in re.finditer(r"\$\$(.+?)\$\$|\$(.+?)\$", cleaned, re.DOTALL):
        zone = m.group(1) or m.group(2)
        depth = 0
        for ch in zone:
            if ch == "{": depth += 1
            elif ch == "}": depth -= 1
            if depth < 0: break
        if depth != 0:
            errors.append(f"Unbalanced braces: {m.group()[:80]}...")
            break

    # 3. begin/end matching
    envs = {}
    for b in re.findall(r"\\begin\{(\w+)\}", cleaned): envs[b] = envs.get(b, 0) + 1
    for e in re.findall(r"\\end\{(\w+)\}", cleaned): envs[e] = envs.get(e, 0) - 1
    for env, n in envs.items():
        if n != 0: errors.append(f"Unmatched \\begin/\\end: {env}"); break

    # 4. Hard line breaks inside math
    for m in re.finditer(r"\$\$(.+?)\$\$", cleaned, re.DOTALL):
        if "\n" in m.group(1):
            warnings.append(f"Newline in display math")

    # 5. Empty/whitespace-only math blocks
    # 5a. Remove valid display math (must contain at least one non-whitespace char)
    #     Uses [\s\S] to match across newlines (display math is often multi-line)
    no_display = re.sub(r"\$\$[\s]*\S[\s\S]*?\$\$", "", cleaned)
    # Any remaining $$ are empty display blocks (e.g. $$  $$ or $$\n\n$$)
    if re.findall(r"\$\$", no_display):
        errors.append("Empty/whitespace-only display math blocks")

    # 5b. From text with display math already removed, remove valid inline math
    #     Must contain at least one non-whitespace char; single-line only
    no_inline = re.sub(r"\$[\s]*\S[^\n]*?\$", "", no_display)
    # Any remaining $ followed by optional whitespace then $ is empty inline
    if re.findall(r"\$[ \t]*\$", no_inline):
        errors.append("Empty/whitespace-only inline math blocks")

    if errors:
        print(f"[PREFLIGHT] {len(errors)} ERROR(S):")
        for e in errors: print(f"  ERROR: {e}")
    if warnings:
        print(f"[PREFLIGHT] {len(warnings)} WARNING(S):")
        for w in warnings: print(f"  WARNING: {w}")
    if strict and errors:
        sys.exit(1)
    return errors, warnings


# ── Browser ───────────────────────────────────────────────
def find_browser():
    for p in [
        os.path.join(os.environ.get("ProgramFiles(x86)", "C:\\Program Files (x86)"),
                     "Microsoft", "Edge", "Application", "msedge.exe"),
        os.path.join(os.environ.get("ProgramFiles", "C:\\Program Files"),
                     "Microsoft", "Edge", "Application", "msedge.exe"),
    ]:
        if os.path.exists(p): return ("edge", p)
    for p in [
        os.path.join(os.environ.get("ProgramFiles", "C:\\Program Files"),
                     "Google", "Chrome", "Application", "chrome.exe"),
        os.path.join(os.environ.get("ProgramFiles(x86)", "C:\\Program Files (x86)"),
                     "Google", "Chrome", "Application", "chrome.exe"),
    ]:
        if os.path.exists(p): return ("chrome", p)
    return (None, None)


# ── HTTP Server ───────────────────────────────────────────
def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def start_http(root, port):
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=root)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv


# ── Pandoc ────────────────────────────────────────────────
def has_manual_toc(md_path):
    with open(md_path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if re.match(r"^#{1,3}\s*(目\s*录|目 录)", s):
                return True
    return False


def run_pandoc(md_path, html_path, katex_url, css_url):
    cmd = [
        "pandoc", md_path,
        "--from", "markdown+tex_math_dollars+pipe_tables+fenced_code_blocks+raw_html+header_attributes",
        "--to", "html5", "--standalone", "--wrap=none", "--output", html_path,
    ]
    if not has_manual_toc(md_path):
        cmd.append("--toc")
    if katex_url:
        cmd.append(f"--katex={katex_url}")
    if css_url:
        cmd.append(f"--css={css_url}")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"[PANDOC ERROR] {r.stderr[:500]}"); sys.exit(1)
    print(f"[PANDOC] {html_path}")


# ── Browser PDF Print ────────────────────────────────────
def print_pdf(browser, exe, url, pdf):
    if os.path.exists(pdf):
        os.remove(pdf)
    cmd = [exe, "--headless=new", f"--print-to-pdf={pdf}", "--no-pdf-header-footer",
           "--disable-gpu", "--no-sandbox", "--virtual-time-budget=8000", url]
    print(f"[{browser.upper()}] {url} -> {pdf}")
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        detail = (r.stderr or r.stdout).strip()
        if detail:
            print(f"[{browser.upper()} ERROR] {detail[:500]}")
        return False

    # On Windows, Chromium may return before its browser process flushes the PDF.
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        if os.path.exists(pdf) and os.path.getsize(pdf) > 0:
            return True
        time.sleep(0.2)

    print(f"[{browser.upper()} ERROR] Browser exited without creating the PDF")
    return False


# ── KaTeX DOM Check ──────────────────────────────────────
def check_katex_dom(browser, exe, html_path, port):
    """Use --dump-dom to verify KaTeX rendered without errors."""
    url = f"http://127.0.0.1:{port}/.build/{os.path.basename(html_path)}"
    dom_path = html_path.replace(".html", ".dom.txt")
    cmd = [exe, "--headless=new", f"--dump-dom", "--disable-gpu", "--no-sandbox",
           "--virtual-time-budget=8000", url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if r.returncode != 0:
        print(f"[DOM] Warning: --dump-dom failed (browser may not support it)")
        return True  # Don't block — older Edge may not support dump-dom
    dom = r.stdout

    has_katex = "katex" in dom.lower()
    has_error = "katex-error" in dom
    has_raw_dd = "$$" in dom
    has_doctype_in_body = "<!DOCTYPE" in dom[dom.find("<body"):] if "<body" in dom else False

    print(f"[DOM] KaTeX present: {has_katex} | errors: {has_error} | raw $$: {has_raw_dd} | DOCTYPE in body: {has_doctype_in_body}")

    if has_error:
        print("[DOM] FAIL: KaTeX rendering errors detected")
        return False
    if has_raw_dd:
        print("[DOM] FAIL: Unrendered $$ found in page")
        return False
    if has_doctype_in_body:
        print("[DOM] FAIL: DOCTYPE found in body content")
        return False
    return True


# ── PDF Validation ───────────────────────────────────────
def validate_pdf(path):
    if not os.path.exists(path): print("[VALIDATE] Not found"); return False
    sz = os.path.getsize(path)
    if sz < 2000: print(f"[VALIDATE] Too small: {sz}B"); return False
    with open(path, "rb") as f:
        if f.read(5) != b"%PDF-": print("[VALIDATE] Bad header"); return False
    print(f"[VALIDATE] OK: {sz}B"); return True


# ── Main ──────────────────────────────────────────────────
def main():
    p = argparse.ArgumentParser(description="Exam Notes Builder — PDF Renderer")
    p.add_argument("input", help="Input Markdown")
    p.add_argument("output", help="Output PDF")
    p.add_argument("--no-strict", action="store_true", help="Disable strict preflight")
    p.add_argument("--keep-html", action="store_true", help="Keep intermediate HTML")
    p.add_argument("--katex-cdn", type=str, help="KaTeX CDN URL (dev only)")
    args = p.parse_args()

    strict = not args.no_strict
    md_path = os.path.abspath(args.input)
    pdf_path = os.path.abspath(args.output)
    if not os.path.exists(md_path):
        print(f"ERROR: Input file not found: {md_path}"); sys.exit(1)

    os.makedirs(BUILD_DIR, exist_ok=True)

    # Step 1: Preflight
    print(f"[PREFLIGHT] {md_path}")
    preflight(md_path, strict)

    # Step 2: Determine KaTeX source
    if args.katex_cdn:
        katex_base = args.katex_cdn
        print(f"[KATEX] CDN: {katex_base}")
    elif os.path.exists(os.path.join(KATEX_DIR, "katex.min.js")):
        katex_base = "vendor/katex/"
        print(f"[KATEX] Local: {KATEX_DIR}")
    else:
        print("[KATEX] Not found. Download to renderer/vendor/katex/"); sys.exit(1)

    port = find_free_port()
    srv = start_http(PROJECT_ROOT, port)
    base = f"http://127.0.0.1:{port}"

    # Build URLs — pointing to HTTP server, not filesystem
    katex_url = f"{base}/renderer/{katex_base}" if not args.katex_cdn else katex_base
    css_url = f"{base}/renderer/reference-print.css"
    print(f"[HTTP] serving {PROJECT_ROOT} on {base}")

    name = os.path.splitext(os.path.basename(md_path))[0]
    html_path = os.path.join(BUILD_DIR, f"{name}.html")

    try:
        # Step 3: Pandoc → HTML
        run_pandoc(md_path, html_path, katex_url, css_url)

        # Step 4: Find browser
        bt, bexe = find_browser()
        if not bt:
            print("[BROWSER] No Edge or Chrome found"); sys.exit(1)
        print(f"[BROWSER] {bt}: {bexe}")

        # Step 5: KaTeX DOM check
        if not check_katex_dom(bt, bexe, html_path, port):
            print("[DOM] KaTeX check failed — PDF may contain unrendered formulas")
            if strict: sys.exit(1)

        # Step 6: Print PDF
        html_url = f"{base}/.build/{name}.html"
        ok = print_pdf(bt, bexe, html_url, pdf_path)

        # Chrome fallback
        if not ok and bt == "edge":
            cp = os.path.join(os.environ.get("ProgramFiles", "C:\\Program Files"),
                             "Google", "Chrome", "Application", "chrome.exe")
            if os.path.exists(cp):
                print("[FALLBACK] Chrome")
                ok = print_pdf("chrome", cp, html_url, pdf_path)

        if not ok:
            print("[RENDER] PDF generation failed"); sys.exit(1)

        # Step 7: Validate PDF
        if not validate_pdf(pdf_path):
            sys.exit(1)

    finally:
        srv.shutdown()
        print("[HTTP] Server stopped")

    # Step 8: Cleanup
    if not args.keep_html and os.path.exists(html_path):
        os.remove(html_path)
        dom = html_path.replace(".html", ".dom.txt")
        if os.path.exists(dom): os.remove(dom)

    print(f"[DONE] {pdf_path}")


if __name__ == "__main__":
    main()

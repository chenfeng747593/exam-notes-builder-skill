#!/usr/bin/env python3
"""Minimal image-heavy PDF text extractor for Exam Notes Builder.

Pipeline: PDF → PyMuPDF page render (200 DPI) → Tesseract OCR (chi_sim+eng)
          → high-frequency repeat line filter → unified TXT.

Usage:
    python extract_image_pdf.py "input.pdf"
    python extract_image_pdf.py "input.pdf" "output.txt"
"""

import sys
import os
import re


# ── Environment checks ──────────────────────────────────────
def check_env():
    """Verify all dependencies are available. Print help if missing."""
    missing = []

    try:
        import fitz  # noqa: F401
    except ImportError:
        missing.append(("PyMuPDF (fitz)", "pip install PyMuPDF"))

    try:
        import pytesseract  # noqa: F401
    except ImportError:
        missing.append(("pytesseract", "pip install pytesseract"))

    try:
        from PIL import Image  # noqa: F401
    except ImportError:
        missing.append(("Pillow", "pip install Pillow"))

    # Check tesseract executable
    import shutil
    tesseract_exe = shutil.which("tesseract")
    if not tesseract_exe:
        candidates = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
        ]
        for c in candidates:
            if os.path.exists(c):
                tesseract_exe = c
                break
    if not tesseract_exe:
        missing.append((
            "Tesseract OCR",
            "Install from https://github.com/UB-Mannheim/tesseract/wiki"
        ))
    else:
        import pytesseract
        pytesseract.pytesseract.tesseract_cmd = tesseract_exe

    if missing:
        print("Missing dependencies:")
        for name, hint in missing:
            print(f"  - {name}")
            print(f"    → {hint}")
        print("\nInstall missing dependencies and retry.")
        sys.exit(1)

    # Check language data — scan common tessdata locations
    import pytesseract
    tessdata_dirs = []
    # Standard locations
    base = os.path.dirname(tesseract_exe)
    tessdata_dirs.append(os.path.join(base, "tessdata"))
    tessdata_dirs.append(os.path.join(os.path.dirname(base), "tessdata"))
    # Optional per-user language data directory
    tessdata_dirs.append(os.path.join(os.path.expanduser("~"), "Desktop", "tessdata"))
    # ENV override
    if os.environ.get("TESSDATA_PREFIX"):
        tessdata_dirs.insert(0, os.environ["TESSDATA_PREFIX"])

    found_tessdata = None
    for d in tessdata_dirs:
        if os.path.isdir(d) and os.path.exists(os.path.join(d, "chi_sim.traineddata")):
            os.environ["TESSDATA_PREFIX"] = d
            found_tessdata = d
            break

    try:
        langs = pytesseract.get_languages()
    except Exception:
        langs = []
    for lang in ("chi_sim", "eng"):
        if lang not in langs:
            print(f"Tesseract language data missing: {lang}")
            print(f"  Download {lang}.traineddata from:")
            print(f"  https://github.com/tesseract-ocr/tessdata/raw/main/{lang}.traineddata")
            print(f"  Place it in: {found_tessdata or 'your Tesseract tessdata directory'}")
            sys.exit(1)


# ── High-frequency repeat line filter ───────────────────────
def filter_repeat_lines(all_pages_text):
    """Remove lines that appear on >= 80% of pages (likely headers/footers).

    Only considers short lines (<= 40 chars after normalization).
    Does NOT use character blacklists — the risk of removing math symbols
    like |x| or P(A|B) is too high.
    """
    page_count = len(all_pages_text)
    if page_count < 3:
        return all_pages_text, []  # Not enough pages for reliable stats

    # Collect normalized lines with page index
    line_pages = {}  # normalized_line -> set of page indices
    for pidx, page_text in enumerate(all_pages_text):
        seen_on_this_page = set()
        for raw_line in page_text.split("\n"):
            norm = " ".join(raw_line.strip().split())
            if not norm or len(norm) > 40:
                continue
            if norm not in seen_on_this_page:
                line_pages.setdefault(norm, set()).add(pidx)
                seen_on_this_page.add(norm)

    threshold = int(page_count * 0.8)
    repeat_lines = {
        line for line, pages in line_pages.items()
        if len(pages) >= threshold
    }

    # Filter pages
    filtered = []
    for page_text in all_pages_text:
        lines = page_text.split("\n")
        kept = [l for l in lines if " ".join(l.strip().split()) not in repeat_lines]
        filtered.append("\n".join(kept))

    removed = sorted(repeat_lines, key=lambda x: len(line_pages[x]), reverse=True)
    return filtered, removed


# ── Main extraction ─────────────────────────────────────────
def extract_pdf(pdf_path, output_path, dpi=200, max_pages=None):
    """Extract text from an image-heavy PDF using OCR.

    Args:
        max_pages: If set, only process the first N pages (default: all).
    """
    import fitz
    import pytesseract
    from PIL import Image
    import io

    doc = fitz.open(pdf_path)
    total = doc.page_count
    if max_pages is not None:
        total = min(total, max_pages)
    all_text = []
    failed_pages = []

    for pno in range(total):
        try:
            pix = doc[pno].get_pixmap(dpi=dpi)
            img = Image.open(io.BytesIO(pix.tobytes("png")))
            text = pytesseract.image_to_string(img, lang="chi_sim+eng", config="--psm 6")
            all_text.append(text.strip())
        except Exception as e:
            all_text.append(f"[OCR_FAILED: {e}]")
            failed_pages.append(pno + 1)

    doc.close()

    # Filter high-frequency repeat lines
    filtered_text, removed_lines = filter_repeat_lines(all_text)

    # Build output
    output_lines = []
    for pno, text in enumerate(filtered_text):
        output_lines.append(f"--- Page {pno + 1} ---")
        output_lines.append(text)
        output_lines.append("")

    # If repeat lines were removed, report them at the top
    if removed_lines:
        header = ["[AUTO: 已移除疑似重复页眉/页脚]"]
        for line in removed_lines:
            header.append(f'  - "{line}"')
        header.append("")
        output_lines = header + output_lines

    # Conservative text cleanup: strip trailing whitespace, collapse 3+ blank lines
    raw = "\n".join(output_lines)
    raw = re.sub(r"[ \t]+$", "", raw, flags=re.MULTILINE)
    raw = re.sub(r"\n{4,}", "\n\n\n", raw)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(raw)

    # Summary
    success = total - len(failed_pages)
    print(f"\nOCR complete")
    print(f"Total pages:  {total}")
    print(f"Success:      {success}")
    print(f"Failed:       {len(failed_pages)}")
    if failed_pages:
        print(f"Failed pages: {failed_pages}")
    if removed_lines:
        print(f"Filtered:     {len(removed_lines)} repeat header/footer lines")
    print(f"Output:       {output_path}")

    return len(failed_pages) < total  # Success if at least one page extracted


# ── CLI ─────────────────────────────────────────────────────
def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    # Minimal argument parsing — no argparse to keep it simple
    max_pages = None
    args = [a for a in sys.argv[1:] if not a.startswith("--max-pages")]
    for a in sys.argv[1:]:
        if a.startswith("--max-pages="):
            try:
                max_pages = int(a.split("=", 1)[1])
            except ValueError:
                print(f"ERROR: Invalid --max-pages value: {a}")
                sys.exit(1)

    if not args:
        print(__doc__)
        sys.exit(1)

    pdf_path = args[0]
    if not os.path.exists(pdf_path):
        print(f"ERROR: File not found: {pdf_path}")
        sys.exit(1)

    # Output path
    if len(args) >= 2:
        output_path = args[1]
    else:
        base = os.path.splitext(pdf_path)[0]
        output_path = f"{base}.txt"

    check_env()
    pages_info = f" (first {max_pages} pages)" if max_pages else ""
    print(f"[EXTRACT] {pdf_path}{pages_info}")
    ok = extract_pdf(pdf_path, output_path, max_pages=max_pages)
    if not ok:
        print("[EXTRACT] All pages failed — check PDF and Tesseract installation.")
        sys.exit(1)


if __name__ == "__main__":
    main()

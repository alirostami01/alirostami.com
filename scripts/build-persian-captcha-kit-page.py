#!/usr/bin/env python3
"""Build /persian-captcha-kit/index.html from content/persian-captcha-kit.md."""

from __future__ import annotations

import html
import re
from pathlib import Path

from image_utils import apply_site_postprocessors
from site_navigation import render_site_navigation

ROOT = Path(__file__).resolve().parent.parent
MD_PATH = ROOT / "content" / "persian-captcha-kit.md"
OUT_PATH = ROOT / "persian-captcha-kit" / "index.html"

CANONICAL = "https://www.alirostami.com/persian-captcha-kit/"
TITLE = "Persian Captcha Kit — کیت کپچای فارسی SVG برای Node.js، Next.js و React"
SHORT_TITLE = "Persian Captcha Kit"
SUBTITLE = "تولید و اعتبارسنجی کپچای فارسی SVG بدون وابستگی باینری با پشتیبانی از Redis Cluster"
DESCRIPTION = (
    "معرفی، مزایا، قابلیت‌ها و راهنمای استفاده از Persian Captcha Kit؛ "
    "کتابخانه متن‌باز تولید کپچای فارسی SVG برای Node.js، Next.js و React با امضای دوگانه HMAC و پشتیبانی از Redis Cluster."
)
REPO_URL = "https://github.com/alirostami01/persian-captcha-kit"
NPM_URL = "https://www.npmjs.com/package/persian-captcha-kit"
ICON_PATH = "/images/projects/persian-captcha-kit.png"
SOCIAL_IMAGE = "https://www.alirostami.com/images/social/persian-captcha-kit.jpg"

STYLE = """
    .docs-page { direction: rtl; text-align: right; }
    .docs-page .content { line-height: 2.1; }

    /* ---- page head ---- */
    .docs-page .docs-hero {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin: 2rem 0 .5rem;
    }
    .docs-page .docs-hero img {
        width: 84px;
        height: 84px;
        flex: 0 0 84px;
        border-radius: 50%;
        filter: drop-shadow(0 .2rem .5rem rgba(0,0,0,.25));
    }
    .docs-page .docs-hero .single-title { margin: 0; text-align: right; }
    .docs-page .docs-hero .docs-hero-sub { font-size: .9rem; opacity: .7; margin: .25rem 0 0; }
    .docs-page .docs-actions {
        display: flex;
        flex-wrap: wrap;
        gap: .6rem;
        margin: 0 0 1.5rem;
    }
    .docs-page .docs-actions a {
        display: inline-flex;
        align-items: center;
        gap: .4rem;
        font-size: .85rem;
        line-height: 1.6;
        padding: .4rem 1rem;
        border-radius: 2rem;
        border: 1px solid rgba(128,128,128,.35);
        transition: background .2s ease, border-color .2s ease;
    }
    .docs-page .docs-actions a:hover { background: rgba(45,150,189,.12); border-color: #2d96bd; }
    .docs-page .docs-actions a.primary {
        background: linear-gradient(135deg, #059669, #10b981);
        border-color: transparent;
        color: #fff;
        font-weight: 700;
    }
    .docs-page .docs-actions a.primary:hover { filter: brightness(1.08); color: #fff; }

    /* ---- table of contents ---- */
    .docs-page .docs-toc {
        background: rgba(128,128,128,.07);
        border: 1px solid rgba(128,128,128,.2);
        border-radius: .8rem;
        padding: 1rem 1.2rem;
        margin: 0 0 2rem;
    }
    [theme=dark] .docs-page .docs-toc { background: rgba(255,255,255,.04); }
    .docs-page .docs-toc > .docs-toc-title {
        font-weight: 700;
        margin-bottom: .4rem;
        display: flex;
        align-items: center;
        gap: .5rem;
    }
    .docs-page .docs-toc ul {
        list-style: none;
        padding: 0;
        margin: 0;
        columns: 2;
        column-gap: 1.5rem;
    }
    .docs-page .docs-toc ul ul { display: none; }
    .docs-page .docs-toc li { padding: .15rem 0; break-inside: avoid; }
    @media only screen and (max-width: 680px) {
        .docs-page .docs-toc ul { columns: 1; }
        .docs-page .docs-hero { flex-direction: column; text-align: center; }
        .docs-page .docs-hero .single-title { text-align: center; }
    }

    /* ---- headings ---- */
    .docs-page .content h2 {
        margin: 2.8rem 0 1rem;
        padding-bottom: .5rem;
        border-bottom: 1px solid rgba(128,128,128,.25);
    }
    .docs-page .content h3 { margin: 2rem 0 .8rem; }
    .docs-page .content h2 a.headerlink,
    .docs-page .content h3 a.headerlink {
        font-size: .8rem;
        opacity: 0;
        margin-right: .4rem;
        transition: opacity .2s ease;
    }
    .docs-page .content h2:hover a.headerlink,
    .docs-page .content h3:hover a.headerlink { opacity: .5; }

    /* ---- lists ---- */
    .docs-page .content ul,
    .docs-page .content ol { padding-right: 1.6rem; padding-left: 0; }
    .docs-page .content li { margin: .3rem 0; }

    /* ---- code: always LTR ---- */
    .docs-page .content pre,
    .docs-page .content pre code,
    .docs-page .content code {
        direction: ltr;
        unicode-bidi: isolate;
    }
    .docs-page .content pre {
        display: block;
        overflow-x: auto;
        text-align: left;
        padding: .8rem 1rem;
        border-radius: .5rem;
        font-size: .82rem;
        line-height: 1.7;
        border: 1px solid rgba(128,128,128,.2);
    }
    .docs-page .content pre code {
        display: block;
        white-space: pre;
        padding: 0;
        font-size: inherit;
        line-height: inherit;
    }
    .docs-page .content p > code,
    .docs-page .content li > code,
    .docs-page .content td code { font-size: .8rem; }

    /* ---- tables ---- */
    .docs-page .content .table-wrapper > table { text-align: right; }
    .docs-page .content .table-wrapper > table th,
    .docs-page .content .table-wrapper > table td { vertical-align: top; line-height: 1.9; }
    .docs-page .content .table-wrapper > table th { text-align: right; }

    /* ---- blockquote as a note box (RTL border side) ---- */
    .docs-page .content blockquote {
        border-left: none;
        border-right: .35rem solid #10b981;
        padding: .6rem 1rem;
        border-radius: .4rem;
    }
    [theme=dark] .docs-page .content blockquote { border-right-color: #34d399; }
    .docs-page .content blockquote p { margin: .3rem 0; }

    .docs-page .content hr { margin: 2rem 0; }
"""


def _inline(text: str) -> str:
    """Convert inline code, bold, italic, and links with safe HTML escaping."""
    code_slots: list[str] = []

    def stash_code(match: re.Match[str]) -> str:
        code_slots.append(f"<code>{html.escape(match.group(1))}</code>")
        return f"\x00CODE{len(code_slots) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash_code, text)
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: (
            f'<a href="{m.group(2)}" target="_blank" rel="noopener noreferrer">{m.group(1)}</a>'
            if m.group(2).startswith("http")
            else f'<a href="{m.group(2)}">{m.group(1)}</a>'
        ),
        text,
    )
    for idx, slot in enumerate(code_slots):
        text = text.replace(f"\x00CODE{idx}\x00", slot)
    return text


def _slugify(heading: str, idx: int) -> str:
    ascii_part = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
    return ascii_part or f"section-{idx}"


def render_markdown(md_text: str) -> tuple[str, str]:
    """Render the article markdown to HTML and build a level-2 TOC (stdlib only)."""
    lines = md_text.splitlines()
    out: list[str] = []
    toc: list[tuple[str, str]] = []
    i = 0
    sec_idx = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{html.escape(chr(10).join(code_lines))}</code></pre>")
            continue
        # Headings
        hm = re.match(r"^(#{2,3})\s+(.+)$", stripped)
        if hm:
            level = len(hm.group(1))
            text = hm.group(2).strip()
            sec_idx += 1
            slug = _slugify(text, sec_idx)
            if level == 2:
                toc.append((slug, text))
            out.append(f'<h{level} id="{slug}">{_inline(text)}</h{level}>')
            i += 1
            continue
        # Blockquote
        if stripped.startswith(">"):
            bq_lines: list[str] = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                bq_lines.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(f"<blockquote><p>{_inline(' '.join(bq_lines))}</p></blockquote>")
            continue
        # Table
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s\-:|]+\|$", lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            thead = "".join(f"<th>{_inline(h)}</th>" for h in headers)
            tbody = "".join("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="table-wrapper"><table><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table></div>')
            continue
        # Unordered list
        if stripped.startswith("- "):
            items: list[str] = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(f"<li>{_inline(lines[i].strip()[2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        # Paragraph
        para_lines: list[str] = []
        while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith(("```", "#", ">", "|", "- ")):
            para_lines.append(lines[i].strip())
            i += 1
        out.append(f"<p>{_inline(' '.join(para_lines))}</p>")

    toc_html = "<ul>" + "".join(f'<li><a href="#{slug}">{_inline(text)}</a></li>' for slug, text in toc) + "</ul>"
    return "\n".join(out), toc_html


def main() -> None:
    raw_md = MD_PATH.read_text(encoding="utf-8")
    # Strip the top H1 since we render it inside .docs-hero
    body_md = re.sub(r"^#\s+.+\n+", "", raw_md, count=1)

    article_html, toc_html = render_markdown(body_md)

    header_html = f'<div id="mask"></div><div class="wrapper">{render_site_navigation("persian-captcha-kit/index.html")}'

    html_out = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
    <head>
        <meta name="generator" content="Hugo 0.92.2" />
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <meta name="robots" content="index, follow, max-image-preview:large" />
        <title>{TITLE}</title>
        <meta name="description" content="{DESCRIPTION}">
        <meta name="application-name" content="Ali Rostami">
        <meta name="apple-mobile-web-app-title" content="Ali Rostami">
        <meta name="theme-color" content="#ffffff">
        <meta name="msapplication-TileColor" content="#da532c">
        <link rel="shortcut icon" type="image/x-icon" href="/favicon.ico" />
        <link rel="icon" type="image/png" sizes="192x192" href="/android-chrome-192x192.png">
        <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
        <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
        <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
        <link rel="manifest" href="/site.webmanifest">
        <link rel="canonical" href="{CANONICAL}" />
        <link rel="stylesheet" href="/css/style.min.css">
        <style>{STYLE}</style>
        <!-- performance-icons:start -->
        <style>.fa,.fas,.far,.fab,.fa-solid,.fa-regular,.fa-brands{{display:inline-block;min-width:1em;text-align:center}}.fa-fw{{width:1.25em}}</style>
        <link rel="preload" href="/lib/fontawesome/all.min.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
        <noscript><link rel="stylesheet" href="/lib/fontawesome/all.min.css"></noscript>
        <!-- performance-icons:end -->
        <!-- performance-animations:start -->
        <link rel="preload" href="/lib/animate/animate-subset.min.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
        <noscript><link rel="stylesheet" href="/lib/animate/animate-subset.min.css"></noscript>
        <!-- performance-animations:end -->
        <script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "SoftwareApplication",
      "@id": "{CANONICAL}#softwareapplication",
      "name": "{SHORT_TITLE}",
      "alternateName": "کیت کپچای فارسی SVG",
      "applicationCategory": "DeveloperApplication",
      "operatingSystem": "Cross-platform (Node.js 22+, Next.js, React)",
      "offers": {{
        "@type": "Offer",
        "price": "0",
        "priceCurrency": "USD"
      }},
      "author": {{
        "@type": "Person",
        "@id": "https://www.alirostami.com/#person",
        "name": "علی رستمی",
        "alternateName": "Ali Rostami",
        "url": "https://www.alirostami.com/"
      }},
      "url": "{CANONICAL}",
      "codeRepository": "{REPO_URL}",
      "description": "{DESCRIPTION}",
      "image": "{SOCIAL_IMAGE}",
      "inLanguage": "fa-IR",
      "mainEntityOfPage": {{
        "@id": "{CANONICAL}#webpage"
      }}
    }},
    {{
      "@type": "WebPage",
      "@id": "{CANONICAL}#webpage",
      "url": "{CANONICAL}",
      "name": "{SHORT_TITLE}",
      "description": "{DESCRIPTION}",
      "inLanguage": "fa-IR",
      "isPartOf": {{
        "@type": "WebSite",
        "@id": "https://www.alirostami.com/#website"
      }}
    }}
  ]
}}
        </script>
    </head>
    <body data-header-desktop="fixed" data-header-mobile="auto">
        <script type="text/javascript">(window.localStorage && localStorage.getItem('theme') ? localStorage.getItem('theme') === 'dark' : ('auto' === 'auto' ? window.matchMedia('(prefers-color-scheme: dark)').matches : 'auto' === 'dark')) && document.body.setAttribute('theme', 'dark');</script>
        {header_html}
        <main class="main">
            <div class="container">
                <article class="page single docs-page">
                    <div class="docs-hero">
                        <img src="{ICON_PATH}" alt="آیکون پروژه {SHORT_TITLE}" width="84" height="84" loading="eager" fetchpriority="high" decoding="async">
                        <div>
                            <h1 class="single-title animate__animated animate__flipInX">{SHORT_TITLE}</h1>
                            <p class="docs-hero-sub">{SUBTITLE}</p>
                        </div>
                    </div>
                    <div class="docs-actions">
                        <a class="primary" href="{NPM_URL}" target="_blank" rel="noopener noreferrer"><i class="fab fa-npm fa-fw" aria-hidden="true"></i> نصب از npm</a>
                        <a href="{REPO_URL}" target="_blank" rel="noopener noreferrer"><i class="fab fa-github fa-fw" aria-hidden="true"></i> مخزن گیت‌هاب</a>
                        <a href="/support/"><i class="fas fa-heart fa-fw" style="color:#e0245e;" aria-hidden="true"></i> حمایت از پروژه</a>
                    </div>
                    <nav class="docs-toc" aria-label="فهرست مطالب">
                        <div class="docs-toc-title"><i class="fas fa-list-ul fa-fw" aria-hidden="true"></i> فهرست مطالب</div>
                        {toc_html}
                    </nav>
                    <div class="content" id="content">
                        {article_html}
                    </div>
                </article>
            </div>
        </main>
        <footer class="footer">
            <div class="footer-container">
                <div class="footer-line">ایجاد شده توسط <a href="https://gohugo.io/" target="_blank" rel="noopener noreferrer" title="Hugo 0.92.2">Hugo</a> | پوسته - <a href="https://github.com/dillonzq/LoveIt" target="_blank" rel="noopener noreferrer" title="LoveIt 0.2.11"><i class="far fa-kiss-wink-heart fa-fw" aria-hidden="true"></i> LoveIt</a></div>
                <div class="footer-line" itemscope itemtype="http://schema.org/CreativeWork"><i class="far fa-copyright fa-fw" aria-hidden="true"></i>2022 - <span itemprop="copyrightYear">2026</span><span class="author" itemprop="copyrightHolder">&nbsp;<a href="/">علی رستمی</a></span></div>
            </div>
        </footer>
        </div>
        <div id="fixed-buttons">
            <a href="#" id="back-to-top" class="fixed-button" title="برگشت به بالا" aria-label="برگشت به بالا"><i class="fas fa-arrow-up fa-fw" aria-hidden="true"></i></a>
        </div>
        <script type="text/javascript">window.config={{"code":{{"copyTitle":"کپی به کلیپ بورد","maxShownLines":50}},"search":{{"highlightTag":"em","maxResultLength":10,"noResultsFound":"نتیجه‌ای پیدا نشد","snippetLength":30}}}};</script>
        <script defer src="/lib/autocomplete/autocomplete.min.js"></script>
        <script defer src="/lib/lunr/lunr.min.js"></script>
        <script defer src="/js/theme.min.js"></script>
    </body>
</html>
"""

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(html_out, encoding="utf-8")
    print(f"wrote {OUT_PATH.relative_to(ROOT)} ({OUT_PATH.stat().st_size} bytes)")
    apply_site_postprocessors()


if __name__ == "__main__":
    main()

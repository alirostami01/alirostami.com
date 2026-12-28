#!/usr/bin/env python3
"""Build the book reader index (aima-4e/index.html) and inject reader helpers.

Features:
- Responsive documentation reader layout (GitBook/VitePress style, fully RTL).
- Independent scrollable sidebar with search & accordion (chapters and sub-sections).
- Interactive iframe reader with URL-hash sync and deep-linking to #sec-...
- Dark/Light theme synchronization with the site LoveIt theme.
- Keyboard navigation (prev/next chapter).
- Top navigation pill injected into chapter files so direct visits can return to sidebar.
"""

import html as html_lib
import json
import re
import runpy
import urllib.parse
from pathlib import Path

from aima_routes import (
    AIMA_CANONICAL_STEMS,
    AIMA_CHAPTER_ROUTE_MAP,
    AIMA_LEGACY_TO_CANONICAL,
    malformed_legacy_stem,
)
from image_utils import apply_site_postprocessors
from redirects import write_bulk_manifest, write_edge_manifest

ROOT = Path(__file__).resolve().parent.parent
AIMA_DIR = ROOT / "aima-4e"


def write_canonical_sitemap():
    """Call the hyphenated sitemap script's reusable writer."""
    namespace = runpy.run_path(str(ROOT / "scripts" / "update-sitemaps.py"))
    namespace["write_sitemap"]()


def normalize_chapter_filenames():
    """Migrate known historical filenames and reject unexpected chapter routes."""
    renamed = []
    for chapter_number, (legacy_stem, canonical_stem) in enumerate(AIMA_CHAPTER_ROUTE_MAP):
        canonical_path = AIMA_DIR / f"{canonical_stem}.html"
        legacy_candidates = (
            AIMA_DIR / f"{legacy_stem}.html",
            AIMA_DIR / f"{malformed_legacy_stem(chapter_number)}.html",
        )
        existing_legacy = [path for path in legacy_candidates if path.exists()]
        if canonical_path.exists() and existing_legacy:
            names = ", ".join(path.name for path in existing_legacy)
            raise RuntimeError(
                f"duplicate AIMA chapter {chapter_number:02d}: "
                f"{canonical_path.name} and {names}"
            )
        if len(existing_legacy) > 1:
            names = ", ".join(path.name for path in existing_legacy)
            raise RuntimeError(f"ambiguous AIMA chapter {chapter_number:02d}: {names}")
        if existing_legacy:
            existing_legacy[0].rename(canonical_path)
            renamed.append((existing_legacy[0].name, canonical_path.name))

    expected = {f"{stem}.html" for stem in AIMA_CANONICAL_STEMS}
    actual = {path.name for path in AIMA_DIR.glob("*.html") if path.name != "index.html"}
    missing = sorted(expected - actual)
    unexpected = sorted(actual - expected)
    if missing or unexpected:
        details = []
        if missing:
            details.append(f"missing: {', '.join(missing)}")
        if unexpected:
            details.append(f"unexpected: {', '.join(unexpected)}")
        raise RuntimeError("invalid AIMA chapter filenames (" + "; ".join(details) + ")")

    for source, destination in renamed:
        print(f"Renamed AIMA chapter: {source} -> {destination}")


def extract_chapters():
    chapters = []

    for canonical_stem in AIMA_CANONICAL_STEMS:
        file_path = AIMA_DIR / f"{canonical_stem}.html"
        fname = file_path.name

        with file_path.open("r", encoding="utf-8") as fp:
            html = fp.read()

        title_m = re.search(r"<title>(.*?)</title>", html)
        title = title_m.group(1).strip() if title_m else fname

        subtitle_m = re.search(r'<p class="subtitle">(.*?)</p>', html)
        subtitle = subtitle_m.group(1).strip() if subtitle_m else ""

        badge_m = re.search(r'<span class="badge gold">(.*?)</span>', html)
        badge = badge_m.group(1).strip() if badge_m else ""
        if not badge:
            if canonical_stem.startswith("00-"):
                badge = "پیشگفتار"
            else:
                chapter_number = int(canonical_stem.split("-", 1)[0])
                badge = f"فصل {chapter_number}"

        toc_m = re.search(
            r'<nav\b[^>]*class=["\'][^"\']*\btoc\b[^"\']*["\'][^>]*>(.*?)</nav>',
            html,
            re.DOTALL | re.IGNORECASE,
        )
        sections = []
        if toc_m:
            for href, text in re.findall(r'<a href="([^"]+)">([^<]+)</a>', toc_m.group(1)):
                sections.append({
                    "href": href.strip(),
                    "title": text.strip()
                })

        # Clean title for sidebar
        short_title = title
        if " — " in title:
            parts = title.split(" — ")
            short_title = parts[1]

        chapters.append({
            "filename": fname,
            "route": canonical_stem,
            "title": title,
            "short_title": short_title,
            "subtitle": subtitle,
            "badge": badge,
            "sections": sections
        })

    return chapters


def generate_index_html(chapters):
    chapters_json = json.dumps(chapters, ensure_ascii=False)
    legacy_routes_json = json.dumps(AIMA_LEGACY_TO_CANONICAL, ensure_ascii=False)

    # Generate sidebar items HTML
    sidebar_items_html = []
    for idx, ch in enumerate(chapters):
        ch_id = f"ch-item-{idx}"
        badge_html = f'<span class="ch-badge">{ch["badge"]}</span>' if ch["badge"] else ""

        sections_html = []
        for sec in ch["sections"]:
            sec_href = f"{ch['route']}{sec['href']}"
            sections_html.append(
                f'<li class="sec-item">'
                f'<a href="{sec_href}" data-ch-idx="{idx}" data-file="{ch["route"]}" data-hash="{sec["href"]}" class="sec-link">'
                f'<span class="sec-dot"></span><span class="sec-text">{sec["title"]}</span>'
                f'</a></li>'
            )

        sections_ul = f'<ul class="ch-sections" id="sections-{idx}">{"".join(sections_html)}</ul>' if sections_html else ""
        chapter_label = html_lib.escape(ch["short_title"], quote=True)
        chevron = (
            f'<button type="button" class="ch-chevron" aria-expanded="false" '
            f'aria-controls="sections-{idx}" aria-label="نمایش بخش‌های {chapter_label}">'
            f'<i class="fas fa-chevron-left" aria-hidden="true"></i></button>'
            if sections_html
            else ""
        )

        sidebar_items_html.append(f"""
        <div class="ch-card" id="{ch_id}" data-idx="{idx}" data-file="{ch['route']}">
            <div class="ch-header" data-idx="{idx}">
                <a href="{ch['route']}" class="ch-title-link" data-idx="{idx}" data-file="{ch['route']}">
                    {badge_html}
                    <span class="ch-title">{ch['short_title']}</span>
                </a>
                {chevron}
            </div>
            {sections_ul}
        </div>
        """)

    sidebar_content = "\n".join(sidebar_items_html)

    toc_cards_html = []
    for idx, ch in enumerate(chapters):
        badge_html = f'<span class="toc-badge">{ch["badge"]}</span>' if ch["badge"] else ""
        sec_items = [
            f'<li><a href="/aima-4e/{ch["route"]}{sec["href"]}">{html_lib.escape(sec["title"])}</a></li>'
            for sec in ch["sections"][:6]
        ]
        more_count = max(0, len(ch["sections"]) - 6)
        more_html = (
            f'<li class="toc-more"><a href="/aima-4e/{ch["route"]}">و {more_count} بخش دیگر…</a></li>'
            if more_count
            else ""
        )
        sec_list = (
            f'<ul class="toc-sections">{"".join(sec_items)}{more_html}</ul>'
            if sec_items
            else ""
        )
        toc_cards_html.append(f"""
        <article class="toc-card">
            <div class="toc-card-head">
                {badge_html}
                <h2><a href="/aima-4e/{ch['route']}">{html_lib.escape(ch['short_title'])}</a></h2>
            </div>
            {sec_list}
            <div class="toc-card-foot">
                <a class="toc-read-link" href="/aima-4e/{ch['route']}">مطالعهٔ کامل فصل <i class="fas fa-arrow-left" aria-hidden="true"></i></a>
            </div>
        </article>
        """)
    toc_grid_html = "\n".join(toc_cards_html)

    html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="robots" content="index, follow">
    <script>
        // Prevent iframe recursion: index.html should never be inside an iframe!
        if (window.self !== window.top) {{
            window.top.location = window.location.href;
        }}
    </script>
    <title>هوش مصنوعی: رویکردی نوین (AIMA 4e) — مطالعه آنلاین با فهرست و سایدبار</title>
    <meta name="Description" content="نسخهٔ وب و مطالعهٔ آنلاین ترجمهٔ فارسی کتاب هوش مصنوعی: یک رویکرد مدرن (ویرایش چهارم) اثر استوارت راسل و پیتر نورویگ با سایدبار، فهرست کامل فصول و زیرفصل‌ها.">
    <meta property="og:title" content="هوش مصنوعی: رویکردی نوین (AIMA 4e) — مطالعه آنلاین کتاب">
    <meta property="og:description" content="مطالعه آنلاین ترجمه فارسی کتاب هوش مصنوعی ویرایش چهارم تالیف راسل و نورویگ با سایدبار کامل، فصول ۲۸گانه و جستجوی مباحث.">
    <meta property="og:type" content="book">
    <meta property="og:url" content="https://www.alirostami.com/aima-4e/">
    <link rel="canonical" href="https://www.alirostami.com/aima-4e/">
    <link rel="shortcut icon" type="image/x-icon" href="/favicon.ico">
    <link rel="stylesheet" href="/css/style.min.css">
    <!-- performance-icons:start -->
    <style>.fa,.fas,.far,.fab,.fa-solid,.fa-regular,.fa-brands{{display:inline-block;min-width:1em;text-align:center}}.fa-fw{{width:1.25em}}</style>
    <link rel="preload" href="/lib/fontawesome/all.min.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
    <noscript><link rel="stylesheet" href="/lib/fontawesome/all.min.css"></noscript>
    <!-- performance-icons:end -->
    <script type="application/ld+json">
{{
        "@context": "https://schema.org",
        "@graph": [
            {{
                "@type": "Book",
                "@id": "https://www.alirostami.com/aima-4e/#book",
                "name": "هوش مصنوعی: رویکردی نوین (ویرایش چهارم)",
                "alternateName": "Artificial Intelligence: A Modern Approach (AIMA 4th Edition)",
                "author": [
                    {{"@type": "Person", "name": "Stuart Russell"}},
                    {{"@type": "Person", "name": "Peter Norvig"}}
                ],
                "translator": {{
                    "@type": "Person",
                    "name": "علی رستمی",
                    "url": "https://www.alirostami.com/"
                }},
                "inLanguage": "fa",
                "bookFormat": "https://schema.org/EBook",
                "url": "https://www.alirostami.com/aima-4e/",
                "description": "نسخه وب و مطالعه آنلاین ترجمه کامل فارسی کتاب هوش مصنوعی: رویکردی نوین ویرایش چهارم تالیف راسل و نورویگ با سایدبار هوشمند، فهرست فصول و امکان جستجو."
            }},
            {{
                "@type": "BreadcrumbList",
                "@id": "https://www.alirostami.com/aima-4e/#breadcrumb",
                "itemListElement": [
                    {{
                        "@type": "ListItem",
                        "position": 1,
                        "name": "خانه",
                        "item": "https://www.alirostami.com/"
                    }},
                    {{
                        "@type": "ListItem",
                        "position": 2,
                        "name": "پروژه‌ها",
                        "item": "https://www.alirostami.com/#projects"
                    }},
                    {{
                        "@type": "ListItem",
                        "position": 3,
                        "name": "مطالعه آنلاین کتاب هوش مصنوعی",
                        "item": "https://www.alirostami.com/aima-4e/"
                    }}
                ]
            }}
        ]
    }}
</script>
    <style>
        :root {{
            --sidebar-width: 340px;
            --top-header-height: 56px;
            --reader-bg: #f8fafc;
            --card-bg: #ffffff;
            --border-color: #e2e8f0;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --accent: #2563eb;
            --accent-soft: #eff6ff;
            --wine: #8b2942;
        }}
        [theme=dark] {{
            --reader-bg: #0b1120;
            --card-bg: #1e293b;
            --border-color: #334155;
            --text-main: #f1f5f9;
            --text-muted: #94a3b8;
            --accent: #38bdf8;
            --accent-soft: rgba(56, 189, 248, 0.12);
            --wine: #fb7185;
        }}
        * {{ box-sizing: border-box; }}
        body, html {{
            margin: 0;
            padding: 0;
            height: 100%;
            overflow: hidden;
            font-family: Vazirmatn, "Segoe UI", Tahoma, sans-serif;
            background-color: var(--reader-bg);
            color: var(--text-main);
            direction: rtl;
        }}

        /* Header */
        .reader-header {{
            height: var(--top-header-height);
            background: var(--card-bg);
            border-bottom: 1px solid var(--border-color);
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 1rem;
            position: relative;
            z-index: 40;
        }}
        .header-brand-group {{
            display: flex;
            align-items: center;
            gap: .5rem;
        }}
        .btn-home-return {{
            display: inline-flex;
            align-items: center;
            gap: .35rem;
            padding: .35rem .65rem;
            border-radius: 6px;
            font-size: .82rem;
            font-weight: 600;
            text-decoration: none;
            color: var(--accent);
            background: var(--accent-soft);
            border: 1px solid rgba(56, 189, 248, 0.25);
            transition: all .2s;
            white-space: nowrap;
        }}
        .btn-home-return:hover {{
            background: var(--accent);
            color: #fff;
        }}
        .brand-divider {{
            color: var(--text-muted);
            opacity: .4;
            font-size: .9rem;
            margin: 0 .15rem;
        }}
        .header-brand {{
            display: flex;
            align-items: center;
            gap: .5rem;
            text-decoration: none;
            color: var(--text-main);
            font-weight: 700;
            font-size: 1.02rem;
            white-space: nowrap;
        }}
        .header-brand .book-icon {{
            color: var(--accent);
            font-size: 1.25rem;
        }}
        .header-brand-badge {{
            font-size: .75rem;
            font-weight: 600;
            color: var(--accent);
            background: var(--accent-soft);
            padding: .15rem .45rem;
            border-radius: 4px;
            border: 1px solid rgba(56, 189, 248, 0.2);
            letter-spacing: .5px;
            margin-right: .3rem;
        }}
        .header-actions {{
            display: flex;
            align-items: center;
            gap: .5rem;
        }}
        .btn-header {{
            display: inline-flex;
            align-items: center;
            gap: .4rem;
            padding: .4rem .75rem;
            border-radius: 6px;
            font-size: .85rem;
            text-decoration: none;
            color: var(--text-muted);
            background: transparent;
            border: 1px solid transparent;
            transition: all .2s;
            cursor: pointer;
        }}
        .btn-header:hover {{
            background: var(--accent-soft);
            color: var(--accent);
            border-color: var(--border-color);
        }}
        .btn-header.primary {{
            background: var(--accent);
            color: #fff;
        }}
        .btn-header.primary:hover {{
            filter: brightness(1.1);
        }}
        .mobile-toggle {{
            display: none;
        }}

        /* App Workspace */
        .reader-workspace {{
            display: flex;
            height: calc(100vh - var(--top-header-height));
            overflow: hidden;
            position: relative;
        }}

        /* Sidebar */
        .reader-sidebar {{
            width: var(--sidebar-width);
            min-width: var(--sidebar-width);
            background: var(--card-bg);
            border-left: 1px solid var(--border-color);
            display: flex;
            flex-direction: column;
            height: 100%;
            z-index: 30;
            transition: transform .3s ease;
        }}
        .sidebar-search-box {{
            padding: .75rem;
            border-bottom: 1px solid var(--border-color);
            background: var(--card-bg);
        }}
        .search-wrapper-inner {{
            position: relative;
            display: flex;
            align-items: center;
        }}
        .search-wrapper-inner i {{
            position: absolute;
            right: .75rem;
            color: var(--text-muted);
            font-size: .85rem;
        }}
        .search-input {{
            width: 100%;
            padding: .5rem 2.2rem .5rem .75rem;
            border-radius: 8px;
            border: 1px solid var(--border-color);
            background: var(--reader-bg);
            color: var(--text-main);
            font-family: inherit;
            font-size: .85rem;
            outline: none;
            transition: border-color .2s;
        }}
        .search-input:focus {{
            border-color: var(--accent);
        }}
        .sidebar-controls {{
            padding: .4rem .75rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            font-size: .78rem;
            border-bottom: 1px solid var(--border-color);
            background: rgba(128,128,128,.03);
        }}
        .sidebar-controls .sidebar-action {{
            appearance: none;
            border: 0;
            padding: 0;
            background: transparent;
            color: var(--text-muted);
            font: inherit;
            text-decoration: none;
            cursor: pointer;
        }}
        .sidebar-controls .sidebar-action:hover {{
            color: var(--accent);
        }}
        .sidebar-scroll {{
            flex: 1;
            overflow-y: auto;
            padding: .5rem;
            scrollbar-width: thin;
        }}

        /* Chapter items */
        .ch-card {{
            margin-bottom: .35rem;
            border-radius: 8px;
            border: 1px solid transparent;
            transition: background .15s, border-color .15s;
        }}
        .ch-card:hover {{
            background: var(--accent-soft);
        }}
        .ch-card.active {{
            background: var(--accent-soft);
            border-color: var(--accent);
        }}
        .ch-header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: .45rem .6rem;
            cursor: pointer;
            user-select: none;
        }}
        .ch-title-link {{
            display: flex;
            align-items: center;
            gap: .5rem;
            text-decoration: none;
            color: var(--text-main);
            flex: 1;
            font-size: .88rem;
            font-weight: 500;
        }}
        .ch-card.active .ch-title-link {{
            color: var(--accent);
            font-weight: 700;
        }}
        .ch-badge {{
            font-size: .72rem;
            padding: .15rem .45rem;
            border-radius: 999px;
            background: rgba(128,128,128,.15);
            color: var(--text-muted);
            white-space: nowrap;
        }}
        .ch-card.active .ch-badge {{
            background: var(--accent);
            color: #fff;
        }}
        .ch-chevron {{
            appearance: none;
            border: 0;
            background: transparent;
            font: inherit;
            font-size: .75rem;
            color: var(--text-muted);
            cursor: pointer;
            transition: transform .25s ease;
            padding: .2rem .4rem;
        }}
        .ch-card.expanded .ch-chevron {{
            transform: rotate(-90deg);
        }}
        .ch-sections {{
            list-style: none;
            margin: 0;
            padding: .2rem .75rem .4rem 1.5rem;
            display: none;
            border-right: 2px solid var(--border-color);
            margin-right: 1.2rem;
        }}
        .ch-card.expanded .ch-sections {{
            display: block;
        }}
        .sec-item {{
            margin: .25rem 0;
        }}
        .sec-link {{
            display: flex;
            align-items: baseline;
            gap: .4rem;
            color: var(--text-muted);
            text-decoration: none;
            font-size: .82rem;
            line-height: 1.5;
            padding: .2rem .35rem;
            border-radius: 4px;
            transition: all .15s;
        }}
        .sec-link:hover {{
            color: var(--accent);
            background: rgba(128,128,128,.08);
        }}
        .sec-link.active {{
            color: var(--accent);
            font-weight: 600;
            background: rgba(128,128,128,.12);
        }}
        .sec-dot {{
            width: 5px;
            height: 5px;
            border-radius: 50%;
            background: var(--text-muted);
            flex-shrink: 0;
            transform: translateY(-2px);
        }}
        .sec-link.active .sec-dot {{
            background: var(--accent);
        }}

        /* Main Reader Frame */
        .reader-content {{
            flex: 1;
            display: flex;
            flex-direction: column;
            height: 100%;
            position: relative;
            background: var(--reader-bg);
        }}
        .reader-toolbar {{
            height: 44px;
            background: var(--card-bg);
            border-bottom: 1px solid var(--border-color);
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 .75rem;
            font-size: .85rem;
        }}
        .toolbar-title {{
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: .5rem;
            overflow: hidden;
            white-space: nowrap;
            text-overflow: ellipsis;
        }}
        .toolbar-nav {{
            display: flex;
            align-items: center;
            gap: .3rem;
        }}
        .btn-tool {{
            display: inline-flex;
            align-items: center;
            gap: .3rem;
            padding: .25rem .55rem;
            border-radius: 6px;
            font-size: .8rem;
            text-decoration: none;
            color: var(--text-muted);
            border: 1px solid var(--border-color);
            background: var(--card-bg);
            cursor: pointer;
            transition: all .15s;
        }}
        .btn-tool:hover:not(:disabled) {{
            color: var(--accent);
            border-color: var(--accent);
        }}
        .btn-tool:disabled {{
            opacity: .4;
            cursor: not-allowed;
        }}

        .frame-container {{
            flex: 1;
            width: 100%;
            height: calc(100% - 44px);
            position: relative;
            background: var(--reader-bg);
        }}
        #book-frame {{
            width: 100%;
            height: 100%;
            border: 0;
            display: block;
            background: transparent;
        }}

        /* Mobile drawer overlay */
        .sidebar-backdrop {{
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(0,0,0,.5);
            z-index: 25;
            opacity: 0;
            transition: opacity .3s ease;
        }}

        @media (max-width: 900px) {{
            .mobile-toggle {{
                display: inline-flex !important;
            }}
            .header-brand-badge {{
                display: none;
            }}
            .reader-sidebar {{
                position: fixed;
                top: var(--top-header-height);
                bottom: 0;
                right: 0;
                transform: translateX(100%);
                box-shadow: -4px 0 20px rgba(0,0,0,.15);
            }}
            .reader-sidebar.open {{
                transform: translateX(0);
            }}
            .sidebar-backdrop.open {{
                display: block;
                opacity: 1;
            }}
        }}
        @media (max-width: 600px) {{
            .header-brand .brand-title-text {{
                display: none;
            }}
            .brand-divider {{
                display: none;
            }}
        }}
    </style>
</head>
<body data-theme="light">
<script>
    (function() {{
        var t = localStorage.getItem('theme');
        if (t === 'dark' || (!t && window.matchMedia('(prefers-color-scheme: dark)').matches)) {{
            document.body.setAttribute('theme', 'dark');
            document.body.setAttribute('data-theme', 'dark');
        }}
    }})();
</script>

<header class="reader-header">
    <div style="display:flex;align-items:center;gap:.6rem;">
        <button type="button" class="btn-header mobile-toggle" id="btn-toggle-sidebar" title="فهرست و سایدبار" aria-label="باز کردن فهرست فصول" aria-controls="reader-sidebar" aria-expanded="false">
            <i class="fas fa-bars fa-fw" aria-hidden="true"></i>
            <span>فهرست فصول</span>
        </button>
        <div class="header-brand-group">
            <a href="/" class="btn-home-return" title="بازگشت به سایت اصلی علی رستمی">
                <i class="fas fa-home fa-fw"></i>
                <span>سایت اصلی</span>
            </a>
            <span class="brand-divider">/</span>
            <a href="/aima-4e/" class="header-brand" title="مطالعه آنلاین کتاب هوش مصنوعی: رویکردی نوین (AIMA 4e)">
                <i class="fas fa-brain book-icon"></i>
                <span class="brand-title-text">هوش مصنوعی: رویکردی نوین</span>
                <span class="header-brand-badge">AIMA 4e</span>
            </a>
        </div>
    </div>

    <div class="header-actions">
        <a href="/aima-4e-persian/" class="btn-header" title="معرفی و مشخصات پروژه">
            <i class="fas fa-info-circle fa-fw"></i>
            <span class="d-none-sm">دربارهٔ پروژه</span>
        </a>
        <a href="https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/aima-4e-persian.pdf" target="_blank" rel="noopener noreferrer" class="btn-header primary" title="دانلود کل کتاب PDF">
            <i class="fas fa-file-pdf fa-fw"></i>
            <span class="d-none-sm">دانلود PDF</span>
        </a>
        <a href="https://github.com/alirostami01/aima-4e-persian" target="_blank" rel="noopener noreferrer" class="btn-header" title="مخزن گیت‌هاب">
            <i class="fab fa-github fa-fw"></i>
        </a>
        <a href="/support/" class="btn-header" title="حمایت از پروژه">
            <i class="fas fa-heart fa-fw" style="color:#e0245e;"></i>
        </a>
        <button type="button" class="btn-header" id="btn-theme-toggle" title="تغییر ظاهر تاریک/روشن" aria-label="تغییر ظاهر تاریک یا روشن" aria-pressed="false">
            <i class="fas fa-adjust fa-fw" aria-hidden="true"></i>
        </button>
    </div>
</header>

<div class="reader-workspace">
    <!-- Sidebar -->
    <aside class="reader-sidebar" id="reader-sidebar" aria-label="فهرست فصول و بخش‌های کتاب">
        <div class="sidebar-search-box">
            <div class="search-wrapper-inner">
                <i class="fas fa-search" aria-hidden="true"></i>
                <input type="search" id="sidebar-search" class="search-input" placeholder="جستجو در فصول و بخش‌ها..." aria-label="جستجو در فصول و بخش‌ها" autocomplete="off" enterkeyhint="search">
            </div>
        </div>
        <div class="sidebar-controls">
            <span>فهرست فصول (۲۸ فصل + پیشگفتار)</span>
            <div style="display:flex;gap:.5rem;">
                <button type="button" class="sidebar-action" id="btn-expand-all">باز کردن همه</button>
                <span aria-hidden="true">·</span>
                <button type="button" class="sidebar-action" id="btn-collapse-all">بستن همه</button>
            </div>
        </div>
        <div class="sidebar-scroll" id="sidebar-scroll">
            {sidebar_content}
        </div>
    </aside>

    <div class="sidebar-backdrop" id="sidebar-backdrop" aria-hidden="true"></div>

    <!-- Main Content TOC (Static, Crawlable, No iframe) -->
    <main class="reader-content" id="main-content" tabindex="-1">
        <div class="toc-page">
            <section class="toc-hero">
                <h1>هوش مصنوعی: رویکردی نوین (ویرایش چهارم)</h1>
                <p>نسخهٔ وب و فهرست کامل ترجمهٔ فارسی کتاب <em>Artificial Intelligence: A Modern Approach</em> اثر استوارت راسل و پیتر نورویگ. هر فصل در یک صفحهٔ مستقل با آدرس یکتا و قابل‌ایندکس منتشر شده است.</p>
                <div class="toc-hero-actions">
                    <a href="/aima-4e/{chapters[0]['route']}" class="btn-header primary"><i class="fas fa-book-open fa-fw" aria-hidden="true"></i> شروع مطالعه از پیشگفتار</a>
                    <a href="/aima-4e-persian/" class="btn-header"><i class="fas fa-info-circle fa-fw" aria-hidden="true"></i> دربارهٔ پروژه و معرفی کتاب</a>
                    <a href="https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/aima-4e-persian.pdf" target="_blank" rel="noopener noreferrer" class="btn-header"><i class="fas fa-file-pdf fa-fw" aria-hidden="true"></i> دانلود کل کتاب PDF</a>
                </div>
            </section>
            <section class="toc-grid" aria-label="فهرست کامل فصل‌های کتاب هوش مصنوعی">
                {toc_grid_html}
            </section>
        </div>
    </main>
</div>

<style>
    .reader-content {{ overflow-y: auto; }}
    .toc-page {{ max-width: 1120px; margin: 0 auto; padding: 1.5rem 1.25rem 3rem; }}
    .toc-hero {{ background: var(--card-bg); border: 1px solid var(--border-color); border-radius: 16px; padding: 1.6rem 1.8rem; margin-bottom: 1.6rem; }}
    .toc-hero h1 {{ margin: 0 0 .6rem; font-size: 1.6rem; font-weight: 800; line-height: 1.5; }}
    .toc-hero p {{ margin: 0 0 1.2rem; color: var(--text-muted); line-height: 1.9; }}
    .toc-hero-actions {{ display: flex; flex-wrap: wrap; gap: .6rem; }}
    .toc-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(290px, 1fr)); gap: 1rem; }}
    .toc-card {{ background: var(--card-bg); border: 1px solid var(--border-color); border-radius: 14px; padding: 1.15rem 1.25rem; display: flex; flex-direction: column; gap: .7rem; }}
    .toc-card-head {{ display: flex; align-items: flex-start; gap: .55rem; }}
    .toc-badge {{ flex-shrink: 0; font-size: .75rem; font-weight: 700; padding: .2rem .55rem; border-radius: 999px; background: var(--accent-soft); color: var(--accent); }}
    .toc-card h2 {{ margin: 0; font-size: 1.02rem; line-height: 1.55; }}
    .toc-card h2 a {{ color: var(--text-main); text-decoration: none; }}
    .toc-card h2 a:hover {{ color: var(--accent); }}
    .toc-sections {{ list-style: none; margin: 0; padding: 0; display: grid; gap: .3rem; font-size: .86rem; }}
    .toc-sections a {{ color: var(--text-muted); text-decoration: none; }}
    .toc-sections a:hover {{ color: var(--accent); text-decoration: underline; }}
    .toc-more a {{ font-weight: 600; color: var(--accent); }}
    .toc-card-foot {{ margin-top: auto; padding-top: .5rem; border-top: 1px solid var(--border-color); }}
    .toc-read-link {{ font-size: .86rem; font-weight: 700; color: var(--accent); text-decoration: none; display: inline-flex; align-items: center; gap: .4rem; }}
    .toc-read-link:hover {{ text-decoration: underline; }}
</style>

<script>
    const sidebar = document.getElementById('reader-sidebar');
    const backdrop = document.getElementById('sidebar-backdrop');
    const searchInput = document.getElementById('sidebar-search');
    const sidebarToggle = document.getElementById('btn-toggle-sidebar');
    const themeToggle = document.getElementById('btn-theme-toggle');

    function setCardExpanded(card, expanded) {{
        if (!card) return;
        card.classList.toggle('expanded', expanded);
        const toggle = card.querySelector('.ch-chevron');
        if (toggle) toggle.setAttribute('aria-expanded', expanded ? 'true' : 'false');
    }}

    function syncThemeButton() {{
        themeToggle.setAttribute('aria-pressed', document.body.getAttribute('theme') === 'dark' ? 'true' : 'false');
    }}

    document.querySelectorAll('.ch-chevron').forEach(btn => {{
        btn.addEventListener('click', () => {{
            const card = btn.closest('.ch-card');
            setCardExpanded(card, !card.classList.contains('expanded'));
        }});
    }});

    document.getElementById('btn-expand-all').addEventListener('click', () => {{
        document.querySelectorAll('.ch-card').forEach(c => setCardExpanded(c, true));
    }});
    document.getElementById('btn-collapse-all').addEventListener('click', () => {{
        document.querySelectorAll('.ch-card').forEach(c => setCardExpanded(c, false));
    }});

    searchInput.addEventListener('input', (e) => {{
        const q = e.target.value.trim().toLowerCase();
        document.querySelectorAll('.ch-card').forEach(card => {{
            if (!q) {{
                card.style.display = '';
                card.querySelectorAll('.sec-item').forEach(li => li.style.display = '');
                setCardExpanded(card, false);
                return;
            }}
            const titleText = card.querySelector('.ch-title').textContent.toLowerCase();
            const titleMatch = titleText.includes(q);
            let anySecMatch = false;
            card.querySelectorAll('.sec-item').forEach(li => {{
                const match = li.textContent.toLowerCase().includes(q);
                li.style.display = (match || titleMatch) ? '' : 'none';
                if (match) anySecMatch = true;
            }});
            if (titleMatch || anySecMatch) {{
                card.style.display = '';
                if (anySecMatch) setCardExpanded(card, true);
            }} else {{
                card.style.display = 'none';
            }}
        }});
    }});

    function openSidebar() {{
        sidebar.classList.add('open');
        backdrop.classList.add('open');
        sidebarToggle.setAttribute('aria-expanded', 'true');
    }}
    function closeSidebar(restoreFocus = false) {{
        const wasOpen = sidebar.classList.contains('open');
        sidebar.classList.remove('open');
        backdrop.classList.remove('open');
        sidebarToggle.setAttribute('aria-expanded', 'false');
        if (restoreFocus && wasOpen) sidebarToggle.focus();
    }}
    sidebarToggle.addEventListener('click', openSidebar);
    backdrop.addEventListener('click', () => closeSidebar(true));

    themeToggle.addEventListener('click', () => {{
        const current = document.body.getAttribute('theme');
        const next = current === 'dark' ? 'light' : 'dark';
        document.body.setAttribute('theme', next);
        document.body.setAttribute('data-theme', next);
        localStorage.setItem('theme', next);
        syncThemeButton();
    }});
    syncThemeButton();

    document.addEventListener('keydown', (e) => {{
        if (e.key === 'Escape') closeSidebar(true);
    }});
</script>
</body>
</html>
"""
    return html


def inject_chapter_helpers(chapters):
    """Add a standalone floating pill to chapter HTML files that only appears when NOT inside an iframe."""
    for ch in chapters:
        fpath = AIMA_DIR / ch["filename"]
        with open(fpath, "r", encoding="utf-8") as fp:
            content = fp.read()

        # Keep every published chapter link on the canonical ASCII routes.  The
        # old spellings remain only in redirects and the reader's hash resolver.
        for legacy_stem, canonical_stem in AIMA_CHAPTER_ROUTE_MAP:
            content = content.replace(legacy_stem, canonical_stem)
            content = content.replace(
                urllib.parse.quote(legacy_stem),
                canonical_stem,
            )

        # Chapter-to-chapter navigation must use the extensionless routes that
        # Cloudflare Pages serves directly, not its built-in .html redirects.
        for target in chapters:
            for quote_char in ('"', "'"):
                content = content.replace(
                    f'href={quote_char}{target["filename"]}',
                    f'href={quote_char}{target["route"]}',
                )
        content = content.replace('href="index.html"', 'href="/aima-4e/"')
        content = content.replace("href='index.html'", "href='/aima-4e/'")

        quoted_route = urllib.parse.quote(ch["route"])
        canon_tag = f'<link rel="canonical" href="https://www.alirostami.com/aima-4e/{quoted_route}">'
        if 'rel="canonical"' in content:
            content = re.sub(
                r'<link rel="canonical" href="[^"]+">', canon_tag, content, count=1
            )
        elif "<head>" in content:
            content = content.replace("<head>", f"<head>\n    {canon_tag}")

        # Remove any previous banners or injected scripts
        content = re.sub(
            r'(\s*<style id="aima-top-nav-style">.*?</style>)?\s*(<script id="aima-top-nav-script">.*?</script>)?\s*<div id="aima-top-nav".*?</div>\s*',
            '',
            content,
            flags=re.DOTALL
        )
        content = re.sub(r'<script id="aima-standalone-helper">.*?</script>\s*', '', content, flags=re.DOTALL)

        helper_script = f"""<script id="aima-standalone-helper">
  if (window.self === window.top) {{
    window.addEventListener('DOMContentLoaded', function() {{
      var b = document.createElement('a');
      b.href = '/aima-4e/';
      b.target = '_top';
      b.style.cssText = 'position:fixed;bottom:22px;left:22px;background:#24344d;color:#fff;padding:9px 16px;border-radius:24px;box-shadow:0 6px 18px rgba(0,0,0,.25);text-decoration:none;font-size:13px;font-family:Tahoma,sans-serif;z-index:99999;display:inline-flex;align-items:center;gap:6px;transition:transform .2s;border:1px solid rgba(255,255,255,.2);';
      b.innerHTML = '📖 فهرست فصل‌های کتاب';
      b.onmouseover = function() {{ b.style.transform = 'translateY(-2px)'; }};
      b.onmouseout = function() {{ b.style.transform = 'none'; }};
      document.body.appendChild(b);
    }});
  }}
</script>
"""
        # Append before </body>
        if "</body>" in content:
            updated = content.replace("</body>", helper_script + "</body>")
        else:
            updated = content + helper_script

        with open(fpath, "w", encoding="utf-8") as fp:
            fp.write(updated)


def main():
    normalize_chapter_filenames()
    chapters = extract_chapters()
    print(f"Loaded {len(chapters)} chapters.")

    # 1. Write aima-4e/index.html
    index_html = generate_index_html(chapters)
    out_file = AIMA_DIR / "index.html"
    out_file.write_text(index_html, encoding="utf-8")
    print(f"Generated {out_file} ({len(index_html)} bytes)")

    # 2. Inject chapter nav helpers and refresh every route-dependent artifact.
    inject_chapter_helpers(chapters)
    print("Injected nav helpers into chapter files.")
    write_edge_manifest()
    write_bulk_manifest()
    write_canonical_sitemap()
    apply_site_postprocessors()


if __name__ == "__main__":
    main()

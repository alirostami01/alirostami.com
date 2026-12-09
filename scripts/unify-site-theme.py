#!/usr/bin/env python3
"""Unifies header, mobile header, Vazirmatn font, and LoveIt theme across all pages of alirostami.com."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import theme  # noqa: E402


EN_NAV_ITEMS = (
    '<a href="/software-architecture/" class="menu-item" title="Software Architecture Book (Fundamentals)">'
    '<i class="fas fa-cubes fa-fw" aria-hidden="true"></i> Architecture Book</a>'
    '<a href="/aima-4e/" class="menu-item" title="Read AIMA 4e Persian Book Online">'
    '<i class="fas fa-brain fa-fw" aria-hidden="true"></i> AI Book</a>'
    '<a href="/persian-streams/" class="menu-item" title="Persian Streams Stremio Addon">Persian Streams</a>'
    '<a href="/persian-subtitles/" class="menu-item" title="Persian Subtitles Stremio Addon">Persian Subtitles</a>'
    '<a href="/posts/" class="menu-item" title="Posts">Posts</a>'
    '<a href="/en/support.html" class="menu-item" title="Support">Support</a>'
    '<a href="/support/" class="menu-item menu-item-fa" title="کمک شما - نسخه فارسی این صفحه">'
    '<i class="fas fa-heart fa-fw" style="color:#e0245e;" aria-hidden="true"></i><span lang="fa" dir="rtl">حمایت</span></a>'
)


def build_posts_archive() -> None:
    """Rebuild /posts/index.html with the unified Persian LoveIt shell."""
    body = """<div class="page archive">
    <h2 class="single-title animate__animated animate__pulse animate__faster">همه مقالات و مستندات</h2>
    <h3 class="group-title">۲۰۲۶ (2026)</h3>
    <article class="archive-item" dir="rtl">
        <a href="/posts/why-donate-to-open-source-projects/" class="archive-item-link">پشت پرده نرم‌افزارهای رایگانی که هر روز استفاده می‌کنیم؛ چرا باید از پروژه‌های متن‌باز حمایت مالی کنیم؟</a>
        <span class="archive-item-date">12-09</span>
    </article>
    <article class="archive-item" dir="rtl">
        <a href="/fundamentals-of-software-architecture-persian/" class="archive-item-link">مبانی معماری نرم‌افزار: رویکردی مهندسی و مدرن — ترجمهٔ فارسی</a>
        <span class="archive-item-date">10-24</span>
    </article>
    <article class="archive-item" dir="rtl">
        <a href="/aima-4e-persian/" class="archive-item-link">هوش مصنوعی: یک رویکرد مدرن — ترجمهٔ فارسی (AIMA 4e)</a>
        <span class="archive-item-date">10-20</span>
    </article>
    <article class="archive-item" dir="rtl">
        <a href="/persian-streams/" class="archive-item-link">Persian Streams — افزونهٔ پخش فیلم و سریال ایرانی برای استرمیو</a>
        <span class="archive-item-date">10-20</span>
    </article>
    <article class="archive-item" dir="rtl">
        <a href="/persian-subtitles/" class="archive-item-link">Persian Subtitles — افزونهٔ زیرنویس فارسی استرمیو</a>
        <span class="archive-item-date">10-20</span>
    </article>
    <h3 class="group-title">۲۰۲۳ (2023)</h3>
    <article class="archive-item" dir="ltr" style="text-align:left;">
        <a href="/posts/benefits-of-using-obsidian/" class="archive-item-link">Benefits of Using Obsidian</a>
        <span class="archive-item-date">04-13</span>
    </article>
    <article class="archive-item" dir="ltr" style="text-align:left;">
        <a href="/posts/a-recap-of-last-year/" class="archive-item-link">A Recap of Last Year</a>
        <span class="archive-item-date">04-13</span>
    </article>
</div>"""

    style = """
.archive { direction: rtl; text-align: right; }
.archive .single-title { font-family: inherit; font-weight: 800; }
.archive .group-title { font-family: inherit; font-weight: 700; }
.archive .archive-item { display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; }
.archive .archive-item-date { flex: none; opacity: .7; font-size: .9rem; }
"""
    html_out = theme.page(
        title="همه مقالات و مستندات - علی رستمی (Ali Rostami)",
        description="آرشیو مقالات و مستندات پروژه‌های متن‌باز علی رستمی در حوزه مهندسی نرم‌افزار، هوش مصنوعی، لینوکس و دنیای متن‌باز.",
        canonical="https://www.alirostami.com/posts/",
        body=body,
        style=style,
        active_menu="/posts/",
    )
    (ROOT / "posts" / "index.html").write_text(html_out, encoding="utf-8")
    print("Updated posts/index.html")


def unify_persian_page(rel_path: str, active: str) -> None:
    p = ROOT / rel_path
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")

    # Ensure Vazirmatn font link is present
    if "fonts.googleapis.com/css2?family=Vazirmatn" not in txt:
        txt = txt.replace("</head>", f"{theme.VAZIRMATN_HEAD}</head>", 1)

    # Replace desktop + mobile header block (from <div id="mask"></div>... up to </header>)
    new_hdr = theme.header(active=active)
    pattern_full = re.compile(
        r'<div id="mask"></div>\s*<div class="wrapper">\s*<header class="desktop".*?</header>(?:\s*<header class="mobile".*?</header>)?',
        re.S,
    )
    if pattern_full.search(txt):
        txt = pattern_full.sub(new_hdr, txt, count=1)
    else:
        print(f"WARN: header pattern not matched in {rel_path}")
        return

    # Ensure header/footer stay LTR even if page is RTL
    if "#header-desktop, #header-mobile, .footer { direction: ltr; }" not in txt and "#header-desktop,#header-mobile,.footer{direction:ltr}" not in txt:
        txt = txt.replace(
            "</head>",
            "<style>#header-desktop, #header-mobile, .footer { direction: ltr; }</style></head>",
            1,
        )

    p.write_text(txt, encoding="utf-8")
    print(f"Unified Persian header in {rel_path}")


def unify_english_post(rel_path: str) -> None:
    p = ROOT / rel_path
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")

    # Add English menu items before <span class="menu-item search" id="search-desktop">
    if 'href="/posts/"' not in txt:
        txt = txt.replace(
            '<div class="menu-inner"><span class="menu-item search" id="search-desktop">',
            f'<div class="menu-inner">{EN_NAV_ITEMS}<span class="menu-item search" id="search-desktop">',
            1,
        )
        txt = txt.replace(
            '<div class="menu" id="menu-mobile"><div class="search-wrapper">',
            f'<div class="menu" id="menu-mobile">{EN_NAV_ITEMS}<div class="search-wrapper">',
            1,
        )
        p.write_text(txt, encoding="utf-8")
        print(f"Unified English header in {rel_path}")


def main() -> None:
    build_posts_archive()

    persian_pages = [
        ("fa/index.html", "/fa/"),
        ("posts/aima-4e-persian/index.html", "/posts/"),
        ("posts/fundamentals-of-software-architecture-persian/index.html", "/posts/"),
        ("persian-streams/index.html", "/persian-streams/"),
        ("persian-subtitles/index.html", "/persian-subtitles/"),
        ("support/index.html", "/support/"),
        ("support.html", "/support/"),
        ("fa/support/index.html", "/support/"),
        ("fa/support.html", "/support/"),
        ("aima-4e-persian/index.html", "/aima-4e/"),
        ("fundamentals-of-software-architecture-persian/index.html", "/software-architecture/"),
    ]
    for rel, active in persian_pages:
        unify_persian_page(rel, active)

    for en_post in [
        "posts/benefits-of-using-obsidian/index.html",
        "posts/a-recap-of-last-year/index.html",
    ]:
        unify_english_post(en_post)


if __name__ == "__main__":
    main()

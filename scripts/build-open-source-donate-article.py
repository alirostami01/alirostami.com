#!/usr/bin/env python3
"""Generates /posts/why-donate-to-open-source-projects/index.html from content/why-donate-to-open-source-projects.md."""

import html
import json
import re
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
MD_PATH = ROOT / "content" / "why-donate-to-open-source-projects.md"
OUT_PATH = ROOT / "posts" / "why-donate-to-open-source-projects" / "index.html"

SEO_TITLE = "چرا باید از نرم‌افزارهای رایگان و پروژه‌های متن‌باز حمایت مالی کنیم؟"
H1_TITLE = "پشت پرده نرم‌افزارهای رایگانی که هر روز استفاده می‌کنیم؛ چرا باید از پروژه‌های متن‌باز حمایت مالی کنیم؟"
META_DESC = "چرا دونیت به پروژه‌های متن‌باز اهمیت دارد؟ با هزینه‌های پنهان نرم‌افزارهای رایگان، نقش حمایت مالی کاربران و راه‌های کمک به توسعه‌دهندگان مستقل آشنا شوید."
CANONICAL = "https://www.alirostami.com/posts/why-donate-to-open-source-projects/"
COVER_IMAGE = "https://www.alirostami.com/images/posts/why-donate-to-open-source-projects.jpg"
COVER_IMAGE_REL = "/images/posts/why-donate-to-open-source-projects.jpg"
CATEGORY = "فناوری، نرم‌افزار و دنیای متن‌باز"
DATE_ISO = "2026-12-09T14:30:00+03:30"
DATE_DISPLAY = "2026-12-09"

KEYWORDS = [
    "حمایت مالی از پروژه‌های متن‌باز",
    "دونیت به نرم‌افزارهای رایگان",
    "حمایت از توسعه‌دهندگان مستقل",
    "Open Source Donation",
    "Donate to Open Source",
    "اقتصاد متن‌باز",
    "حمایت مالی از برنامه‌نویسان",
    "پروژه‌های متن‌باز گیت‌هاب",
]


def count_words(text: str) -> int:
    clean = re.sub(r"[#*|`>\-]", " ", text)
    return len(clean.split())


def main() -> None:
    md_text = MD_PATH.read_text(encoding="utf-8")
    word_count = count_words(md_text)
    reading_minutes = max(1, round(word_count / 200))

    md = markdown.Markdown(
        extensions=["tables", "toc", "sane_lists", "fenced_code"],
        extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}},
    )
    article_html = md.convert(md_text)
    toc_html = md.toc

    ld_json = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BlogPosting",
                "headline": H1_TITLE,
                "alternativeHeadline": SEO_TITLE,
                "inLanguage": "fa-IR",
                "mainEntityOfPage": {"@type": "WebPage", "@id": CANONICAL},
                "genre": CATEGORY,
                "articleSection": CATEGORY,
                "keywords": ", ".join(KEYWORDS),
                "wordcount": word_count,
                "url": CANONICAL,
                "datePublished": DATE_ISO,
                "dateModified": DATE_ISO,
                "image": {
                    "@type": "ImageObject",
                    "url": COVER_IMAGE,
                    "contentUrl": COVER_IMAGE,
                    "caption": SEO_TITLE,
                },
                "publisher": {
                    "@type": "Person",
                    "@id": "https://www.alirostami.com/#person",
                    "name": "علی رستمی (Ali Rostami)",
                },
                "author": {
                    "@type": "Person",
                    "@id": "https://www.alirostami.com/#person",
                    "name": "علی رستمی",
                    "url": "https://www.alirostami.com/",
                },
                "description": META_DESC,
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "خانه",
                        "item": "https://www.alirostami.com/fa/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "مقالات",
                        "item": "https://www.alirostami.com/posts/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 3,
                        "name": SEO_TITLE,
                        "item": CANONICAL,
                    },
                ],
            },
        ],
    }

    tags_html = "".join(
        f'<span class="post-tag-pill">{html.escape(k)}</span>' for k in KEYWORDS
    )

    menu_items = (
        '<a href="/software-architecture/" class="menu-item" title="مطالعه آنلاین کتاب مبانی معماری نرم‌افزار">'
        '<i class="fas fa-cubes fa-fw" aria-hidden="true"></i> کتاب معماری نرم‌افزار</a>'
        '<a href="/aima-4e/" class="menu-item" title="مطالعه آنلاین کتاب هوش مصنوعی AIMA 4e">'
        '<i class="fas fa-brain fa-fw" aria-hidden="true"></i> کتاب هوش مصنوعی</a>'
        '<a href="/persian-streams/" class="menu-item" title="افزونه فیلم و سریال ایرانی Persian Streams برای استرمیو">'
        'افزونه استرمیو Persian Streams</a>'
        '<a href="/persian-subtitles/" class="menu-item" title="افزونه زیرنویس فارسی Persian Subtitles برای استرمیو">'
        'افزونه استرمیو Persian Subtitles</a>'
        '<a href="/posts/" class="menu-item active" title="آرشیو مقالات و بلاگ">مقالات</a>'
        '<a href="/support/" class="menu-item" title="حمایت از پروژه‌ها">'
        '<i class="fas fa-heart fa-fw" style="color:#e0245e;" aria-hidden="true"></i> حمایت</a>'
    )

    full_html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
    <head>
        <meta name="generator" content="Hugo 0.92.2" />
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <meta name="robots" content="index, follow" />
        <title>{html.escape(SEO_TITLE)} | علی رستمی</title>
        <meta name="Description" content="{html.escape(META_DESC)}">
        <meta name="keywords" content="{html.escape(', '.join(KEYWORDS))}">
        <meta property="og:title" content="{html.escape(SEO_TITLE)}" />
        <meta property="og:description" content="{html.escape(META_DESC)}" />
        <meta property="og:type" content="article" />
        <meta property="og:url" content="{CANONICAL}" />
        <meta property="article:section" content="{html.escape(CATEGORY)}" />
        <meta property="article:published_time" content="{DATE_ISO}" />
        <meta property="article:modified_time" content="{DATE_ISO}" />
        <meta property="og:image" content="{COVER_IMAGE}" />
        <meta property="og:image:alt" content="{html.escape(SEO_TITLE)}" />
        <meta property="og:site_name" content="علی رستمی" />
        <meta property="og:locale" content="fa_IR" />
        <meta name="twitter:card" content="summary_large_image"/>
        <meta name="twitter:title" content="{html.escape(SEO_TITLE)}"/>
        <meta name="twitter:description" content="{html.escape(META_DESC)}"/>
        <meta name="twitter:image" content="{COVER_IMAGE}"/>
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
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;700;800&display=swap" rel="stylesheet">
        <link rel="stylesheet" href="/css/style.min.css">
        <link rel="preload" href="https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@6.1.1/css/all.min.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
        <noscript><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@6.1.1/css/all.min.css"></noscript>
        <link rel="preload" href="https://cdn.jsdelivr.net/npm/animate.css@4.1.1/animate.min.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
        <noscript><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/animate.css@4.1.1/animate.min.css"></noscript>
        <script type="application/ld+json">
{json.dumps(ld_json, ensure_ascii=False, indent=4)}
</script>
        <style>
            #header-desktop, #header-mobile, .footer {{ direction: ltr; }}
            .post-page-fa {{
                direction: rtl;
                text-align: right;
                font-family: Vazirmatn, "Segoe UI", "Noto Naskh Arabic", Tahoma, sans-serif;
            }}
            .post-page-fa .single-title {{
                font-family: inherit;
                font-weight: 800;
                line-height: 1.5;
                margin-bottom: .9rem;
            }}
            .post-page-fa .post-meta {{
                direction: rtl;
                text-align: right;
                margin-bottom: 1.5rem;
            }}
            .post-page-fa .post-category-badge {{
                display: inline-flex;
                align-items: center;
                gap: .35rem;
                padding: .15rem .65rem;
                border-radius: 999px;
                background: rgba(45, 150, 189, .12);
                color: #2d96bd;
                font-size: .82rem;
                font-weight: 600;
            }}
            .post-page-fa .featured-image {{
                margin: 0 0 2rem;
                border-radius: 14px;
                overflow: hidden;
                box-shadow: 0 10px 30px rgba(0, 0, 0, .14);
            }}
            .post-page-fa .featured-image img {{
                display: block;
                width: 100%;
                height: auto;
                max-height: 480px;
                object-fit: cover;
            }}
            .post-page-fa .article-toc {{
                background: rgba(128, 128, 128, .06);
                border: 1px solid rgba(128, 128, 128, .2);
                border-radius: 12px;
                padding: 1.1rem 1.4rem;
                margin: 0 0 2rem;
            }}
            [theme=dark] .post-page-fa .article-toc {{
                background: rgba(255, 255, 255, .04);
            }}
            .post-page-fa .article-toc-title {{
                font-weight: 700;
                font-size: 1rem;
                margin-bottom: .6rem;
                display: flex;
                align-items: center;
                gap: .5rem;
            }}
            .post-page-fa .article-toc ul {{
                margin: 0;
                padding-right: 1.2rem;
                line-height: 1.9;
            }}
            .post-page-fa .article-toc ul ul {{
                font-size: .92rem;
                opacity: .88;
            }}
            .post-page-fa .content {{
                line-height: 2.05;
                font-size: 1.05rem;
            }}
            .post-page-fa .content h2 {{
                margin: 2.6rem 0 1rem;
                padding-bottom: .5rem;
                border-bottom: 1px solid rgba(128, 128, 128, .25);
                font-weight: 800;
                line-height: 1.5;
            }}
            .post-page-fa .content h3 {{
                margin: 1.8rem 0 .75rem;
                font-weight: 700;
            }}
            .post-page-fa .content p {{
                margin: 0 0 1.2rem;
            }}
            .post-page-fa .content ul,
            .post-page-fa .content ol {{
                padding-right: 1.5rem;
                margin: 0 0 1.4rem;
            }}
            .post-page-fa .content li {{
                margin-bottom: .45rem;
            }}
            .post-page-fa .content table {{
                width: 100%;
                border-collapse: collapse;
                margin: 1.5rem 0 1.8rem;
                border-radius: 10px;
                overflow: hidden;
                border: 1px solid rgba(128, 128, 128, .25);
            }}
            .post-page-fa .content th,
            .post-page-fa .content td {{
                padding: .75rem 1rem;
                border-bottom: 1px solid rgba(128, 128, 128, .2);
                text-align: right;
            }}
            .post-page-fa .content thead th {{
                background: rgba(45, 150, 189, .12);
                font-weight: 700;
            }}
            .post-page-fa .content hr {{
                margin: 2.2rem 0;
                border: none;
                border-top: 1px solid rgba(128, 128, 128, .25);
            }}
            .donate-cta-box {{
                margin: 2.4rem 0 1rem;
                padding: 1.4rem 1.6rem;
                border-radius: 14px;
                background: linear-gradient(135deg, rgba(225, 29, 72, .08), rgba(251, 113, 133, .05));
                border: 1px solid rgba(225, 29, 72, .25);
                display: flex;
                flex-wrap: wrap;
                align-items: center;
                justify-content: space-between;
                gap: 1rem;
            }}
            .donate-cta-btn {{
                display: inline-flex;
                align-items: center;
                gap: .5rem;
                padding: .65rem 1.35rem;
                border-radius: 2rem;
                background: linear-gradient(135deg, #e11d48, #fb7185);
                color: #fff !important;
                font-weight: 700;
                font-size: .95rem;
                text-decoration: none;
                box-shadow: 0 4px 14px rgba(225, 29, 72, .28);
                transition: transform .2s ease, filter .2s ease;
            }}
            .donate-cta-btn:hover {{
                transform: translateY(-2px);
                filter: brightness(1.06);
            }}
            .post-tags-wrap {{
                display: flex;
                flex-wrap: wrap;
                gap: .45rem;
                margin-top: .8rem;
            }}
            .post-tag-pill {{
                font-size: .8rem;
                padding: .2rem .7rem;
                border-radius: 999px;
                background: rgba(128, 128, 128, .1);
                border: 1px solid rgba(128, 128, 128, .2);
            }}
        </style>
    </head>
    <body data-header-desktop="fixed" data-header-mobile="auto">
        <script type="text/javascript">(window.localStorage && localStorage.getItem('theme') ? localStorage.getItem('theme') === 'dark' : ('auto' === 'auto' ? window.matchMedia('(prefers-color-scheme: dark)').matches : 'auto' === 'dark')) && document.body.setAttribute('theme', 'dark');</script>
        <div id="mask"></div>
        <div class="wrapper">
            <header class="desktop" id="header-desktop">
                <div class="header-wrapper">
                    <div class="header-title">
                        <a href="/fa/" title="علی رستمی">علی رستمی</a>
                    </div>
                    <div class="menu">
                        <div class="menu-inner">
                            {menu_items}
                            <a href="javascript:void(0);" class="menu-item theme-switch" title="تغییر ظاهر">
                                <i class="fas fa-adjust fa-fw" aria-hidden="true"></i>
                            </a>
                        </div>
                    </div>
                </div>
            </header>
            <header class="mobile" id="header-mobile">
                <div class="header-container">
                    <div class="header-wrapper">
                        <div class="header-title">
                            <a href="/fa/" title="علی رستمی">علی رستمی</a>
                        </div>
                        <div class="menu-toggle" id="menu-toggle-mobile">
                            <span></span><span></span><span></span>
                        </div>
                    </div>
                    <div class="menu" id="menu-mobile">
                        {menu_items}
                        <a href="javascript:void(0);" class="menu-item theme-switch" title="تغییر ظاهر">
                            <i class="fas fa-adjust fa-fw" aria-hidden="true"></i>
                        </a>
                    </div>
                </div>
            </header>

            <main class="main">
                <div class="container">
                    <article class="page single post-page-fa">
                        <h1 class="single-title animate__animated animate__flipInX">{html.escape(H1_TITLE)}</h1>
                        <div class="post-meta">
                            <div class="post-meta-line">
                                <span class="post-author">
                                    <a href="/fa/" title="علی رستمی" rel="author" class="author">
                                        <i class="fas fa-user-circle fa-fw" aria-hidden="true"></i> علی رستمی
                                    </a>
                                </span>
                                &nbsp;&middot;&nbsp;
                                <span class="post-category-badge">
                                    <i class="far fa-folder-open fa-fw" aria-hidden="true"></i> {html.escape(CATEGORY)}
                                </span>
                            </div>
                            <div class="post-meta-line">
                                <i class="far fa-calendar-alt fa-fw" aria-hidden="true"></i>&nbsp;<time datetime="{DATE_DISPLAY}">{DATE_DISPLAY}</time>&nbsp;
                                <i class="fas fa-pencil-alt fa-fw" aria-hidden="true"></i>&nbsp;{word_count} کلمه&nbsp;
                                <i class="far fa-clock fa-fw" aria-hidden="true"></i>&nbsp;{reading_minutes} دقیقه مطالعه
                            </div>
                        </div>

                        <div class="featured-image">
                            <img src="{COVER_IMAGE_REL}" alt="{html.escape(SEO_TITLE)}" title="{html.escape(SEO_TITLE)}" loading="eager" />
                        </div>

                        <div class="article-toc">
                            <div class="article-toc-title">
                                <i class="fas fa-list-ul fa-fw" aria-hidden="true"></i> فهرست مطالب
                            </div>
                            {toc_html}
                        </div>

                        <div class="content" id="content">
                            {article_html}

                            <div class="donate-cta-box">
                                <div>
                                    <strong>حمایت از پروژه‌های متن‌باز</strong>
                                    <div style="font-size:.92rem; opacity:.85; margin-top:.25rem;">
                                        اگر از کتاب‌ها، ترجمه‌ها یا افزونه‌های متن‌باز این سایت استفاده می‌کنید، می‌توانید از ادامه توسعه آن‌ها حمایت کنید.
                                    </div>
                                </div>
                                <a href="/support/" class="donate-cta-btn">
                                    <i class="fas fa-heart fa-fw" aria-hidden="true"></i> صفحه حمایت مالی
                                </a>
                            </div>
                        </div>

                        <div class="post-footer" id="post-footer">
                            <div class="post-info">
                                <div class="post-info-line">
                                    <div class="post-info-mod">
                                        <span>به‌روزرسانی در {DATE_DISPLAY}</span>
                                    </div>
                                </div>
                                <div class="post-info-line">
                                    <div class="post-info-md"></div>
                                    <div class="post-info-share">
                                        <span>
                                            <a href="javascript:void(0);" title="اشتراک در توییتر" data-sharer="twitter" data-url="{CANONICAL}" data-title="{html.escape(SEO_TITLE)}" data-via="alirostami01"><i class="fab fa-twitter fa-fw" aria-hidden="true"></i></a>
                                            <a href="javascript:void(0);" title="اشتراک در تلگرام" data-sharer="telegram" data-url="{CANONICAL}" data-title="{html.escape(SEO_TITLE)}"><i class="fab fa-telegram-plane fa-fw" aria-hidden="true"></i></a>
                                            <a href="javascript:void(0);" title="اشتراک در لینکدین" data-sharer="linkedin" data-url="{CANONICAL}"><i class="fab fa-linkedin fa-fw" aria-hidden="true"></i></a>
                                        </span>
                                    </div>
                                </div>
                            </div>

                            <div class="post-info-more">
                                <section class="post-tags">
                                    <div class="post-tags-wrap">{tags_html}</div>
                                </section>
                                <section>
                                    <span><a href="/posts/">همه مقالات</a></span>&nbsp;|&nbsp;<span><a href="/fa/">خانه</a></span>
                                </section>
                            </div>

                            <div class="post-nav">
                                <a href="/aima-4e-persian/" class="prev" rel="prev" title="هوش مصنوعی: یک رویکرد مدرن — ترجمهٔ فارسی (AIMA 4e)">
                                    <i class="fas fa-angle-right fa-fw" aria-hidden="true"></i> هوش مصنوعی: یک رویکرد مدرن (AIMA 4e)
                                </a>
                            </div>
                        </div>
                    </article>
                </div>
            </main>

            <footer class="footer">
                <div class="footer-container">
                    <div class="footer-line">ایجاد شده توسط <a href="https://gohugo.io/" target="_blank" rel="noopener noreffer" title="Hugo 0.92.2">Hugo</a> | پوسته - <a href="https://github.com/dillonzq/LoveIt" target="_blank" rel="noopener noreffer" title="LoveIt 0.2.11"><i class="far fa-kiss-wink-heart fa-fw" aria-hidden="true"></i> LoveIt</a></div>
                    <div class="footer-line" itemscope itemtype="http://schema.org/CreativeWork"><i class="far fa-copyright fa-fw" aria-hidden="true"></i>2022 - <span itemprop="copyrightYear">2026</span><span class="author" itemprop="copyrightHolder">&nbsp;<a href="/fa/">علی رستمی</a></span></div>
                </div>
            </footer>
        </div>

        <div id="fixed-buttons">
            <a href="#" id="back-to-top" class="fixed-button" title="برگشت به بالا">
                <i class="fas fa-arrow-up fa-fw" aria-hidden="true"></i>
            </a>
        </div>
        <script type="text/javascript" src="https://cdn.jsdelivr.net/npm/lazysizes@5.3.2/lazysizes.min.js"></script>
        <script type="text/javascript" src="https://cdn.jsdelivr.net/npm/sharer.js@0.5.1/sharer.min.js"></script>
        <script type="text/javascript">window.config={{"code":{{"copyTitle":"کپی به کلیپ بورد","maxShownLines":50}}}};</script>
        <script type="text/javascript" src="/js/theme.min.js"></script>
    </body>
</html>
"""

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(full_html, encoding="utf-8")
    print(f"Generated {OUT_PATH} ({word_count} words, {reading_minutes} min read)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generates /posts/survival-for-beginners-persian/index.html from content/survival-for-beginners-persian.md."""

import html
import json
import re
import sys
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import theme  # noqa: E402

MD_PATH = ROOT / "content" / "survival-for-beginners-persian.md"
OUT_PATH = ROOT / "posts" / "survival-for-beginners-persian" / "index.html"

SEO_TITLE = "کتاب بقا برای مبتدیان | خلاصه و دانلود نسخه فارسی PDF"
H1_TITLE = "بقا برای مبتدیان؛ خلاصه کتاب و دانلود راهنمای گام‌به‌گام اردو زدن و طبیعت‌گردی"
META_DESC = "خلاصه کامل فصل‌های کتاب بقا برای مبتدیان اثر کالین تاول (ترجمه فارسی علی رستمی) شامل مسیریابی، طبیعت‌گردی، مهارت‌های اردوگاهی و کمک‌های اولیه به همراه لینک دانلود رایگان PDF از گیتهاب."
CANONICAL = "https://www.alirostami.com/posts/survival-for-beginners-persian/"
COVER_IMAGE = "https://www.alirostami.com/images/social/survival-for-beginners-persian.jpg"
COVER_IMAGE_REL = "/images/posts/survival-for-beginners-persian.jpg"
CATEGORY = "کتاب و طبیعت‌گردی"
DATE_ISO = "2026-12-28T14:55:00+03:30"
DATE_DISPLAY = "2026-12-28"

REPO_URL = "https://github.com/alirostami01/Survival-For-Beginners"
DOWNLOAD_URL = "https://github.com/alirostami01/Survival-For-Beginners/raw/main/Survival_For_Beginners_Persian.pdf"

KEYWORDS = [
    "کتاب بقا برای مبتدیان",
    "Survival for Beginners",
    "کالین تاول",
    "دانلود کتاب بقا PDF",
    "آموزش طبیعت‌گردی",
    "مهارت‌های اردوگاهی",
    "کمپینگ و بقا در طبیعت",
    "ترجمه فارسی علی رستمی",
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
                        "item": "https://www.alirostami.com/",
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
                        "name": "کتاب بقا برای مبتدیان",
                        "item": CANONICAL,
                    },
                ],
            },
        ],
    }

    tags_html = "".join(
        f'<span class="post-tag-pill">{html.escape(k)}</span>' for k in KEYWORDS
    )

    header_html = theme.header(active="/posts/survival-for-beginners-persian/")
    full_html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
    <head>
{theme.GOOGLE_TAG_HEAD}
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
        <meta property="og:image:width" content="1200" />
        <meta property="og:image:height" content="630" />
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
        <link rel="stylesheet" href="/css/style.min.css">
        <link rel="preload" href="/lib/fontawesome/all.min.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
        <noscript><link rel="stylesheet" href="/lib/fontawesome/all.min.css"></noscript>
        <link rel="preload" href="/lib/animate/animate-subset.min.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
        <noscript><link rel="stylesheet" href="/lib/animate/animate-subset.min.css"></noscript>
        <script type="application/ld+json">
{json.dumps(ld_json, ensure_ascii=False, indent=4)}
</script>
        <style>
            .footer {{ direction: ltr; }}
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
                background: rgba(46, 125, 50, .12);
                color: #2e7d32;
                font-size: .82rem;
                font-weight: 600;
            }}
            [theme=dark] .post-page-fa .post-category-badge {{
                background: rgba(102, 187, 106, .16);
                color: #81c784;
            }}
            .book-hero-card {{
                display: grid;
                grid-template-columns: minmax(190px, 260px) 1fr;
                gap: 1.8rem;
                align-items: center;
                padding: 1.6rem;
                margin: 0 0 2rem;
                border-radius: 16px;
                background: linear-gradient(135deg, rgba(46, 125, 50, .09), rgba(230, 81, 0, .06));
                border: 1px solid rgba(46, 125, 50, .24);
                box-shadow: 0 10px 28px rgba(0, 0, 0, .08);
            }}
            [theme=dark] .book-hero-card {{
                background: linear-gradient(135deg, rgba(46, 125, 50, .18), rgba(230, 81, 0, .12));
                border-color: rgba(129, 199, 132, .3);
            }}
            .book-hero-cover {{
                border-radius: 12px;
                overflow: hidden;
                box-shadow: 0 12px 26px rgba(0, 0, 0, .22);
                margin: 0;
            }}
            .book-hero-cover img {{
                display: block;
                width: 100%;
                height: auto;
            }}
            .book-hero-info h2 {{
                margin: 0 0 .5rem;
                font-size: 1.35rem;
                font-weight: 800;
                line-height: 1.5;
            }}
            .book-hero-subtitle {{
                margin: 0 0 1rem;
                font-size: .98rem;
                opacity: .88;
                line-height: 1.8;
            }}
            .book-badges {{
                display: flex;
                flex-wrap: wrap;
                gap: .5rem;
                margin-bottom: 1.3rem;
            }}
            .book-badge {{
                display: inline-flex;
                align-items: center;
                gap: .35rem;
                padding: .25rem .7rem;
                border-radius: 999px;
                font-size: .82rem;
                font-weight: 600;
                background: rgba(128, 128, 128, .12);
                border: 1px solid rgba(128, 128, 128, .22);
            }}
            .book-cta-actions {{
                display: flex;
                flex-wrap: wrap;
                gap: .75rem;
            }}
            .download-cta-btn {{
                display: inline-flex;
                align-items: center;
                gap: .5rem;
                padding: .7rem 1.4rem;
                border-radius: 2rem;
                background: linear-gradient(135deg, #2e7d32, #43a047);
                color: #fff !important;
                font-weight: 700;
                font-size: .95rem;
                text-decoration: none;
                box-shadow: 0 4px 14px rgba(46, 125, 50, .3);
                transition: transform .2s ease, filter .2s ease;
            }}
            .download-cta-btn:hover {{
                transform: translateY(-2px);
                filter: brightness(1.06);
            }}
            .github-cta-btn {{
                display: inline-flex;
                align-items: center;
                gap: .5rem;
                padding: .7rem 1.35rem;
                border-radius: 2rem;
                background: rgba(36, 41, 47, .92);
                color: #fff !important;
                font-weight: 700;
                font-size: .95rem;
                text-decoration: none;
                box-shadow: 0 4px 14px rgba(0, 0, 0, .2);
                transition: transform .2s ease, filter .2s ease;
            }}
            [theme=dark] .github-cta-btn {{
                background: rgba(255, 255, 255, .14);
                border: 1px solid rgba(255, 255, 255, .28);
            }}
            .github-cta-btn:hover {{
                transform: translateY(-2px);
                filter: brightness(1.1);
            }}
            @media (max-width: 720px) {{
                .book-hero-card {{
                    grid-template-columns: 1fr;
                    text-align: center;
                }}
                .book-hero-cover {{
                    max-width: 240px;
                    margin: 0 auto;
                }}
                .book-badges,
                .book-cta-actions {{
                    justify-content: center;
                }}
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
            .post-page-fa .content pre {{
                direction: ltr;
                text-align: left;
                padding: 1rem 1.2rem;
                border-radius: 10px;
                overflow-x: auto;
                background: rgba(15, 23, 42, .06);
                border: 1px solid rgba(128, 128, 128, .22);
            }}
            [theme=dark] .post-page-fa .content pre {{
                background: rgba(255, 255, 255, .06);
            }}
            .post-page-fa .content blockquote {{
                margin: 1.5rem 0;
                padding: .9rem 1.25rem;
                border-right: 4px solid #2e7d32;
                background: rgba(46, 125, 50, .07);
                border-radius: 8px;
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
                background: rgba(46, 125, 50, .12);
                font-weight: 700;
            }}
            .post-page-fa .content hr {{
                margin: 2.2rem 0;
                border: none;
                border-top: 1px solid rgba(128, 128, 128, .25);
            }}
            .download-cta-box {{
                margin: 2.2rem 0 1.2rem;
                padding: 1.4rem 1.6rem;
                border-radius: 14px;
                background: linear-gradient(135deg, rgba(46, 125, 50, .1), rgba(230, 81, 0, .06));
                border: 1px solid rgba(46, 125, 50, .28);
                display: flex;
                flex-wrap: wrap;
                align-items: center;
                justify-content: space-between;
                gap: 1rem;
            }}
            .donate-cta-box {{
                margin: 1.2rem 0 1rem;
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
        {header_html}

            <main class="main">
                <div class="container">
                    <article class="page single post-page-fa">
                        <h1 class="single-title animate__animated animate__flipInX">{html.escape(H1_TITLE)}</h1>
                        <div class="post-meta">
                            <div class="post-meta-line">
                                <span class="post-author">
                                    <a href="/" title="علی رستمی" rel="author" class="author">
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

                        <section class="book-hero-card" aria-label="معرفی و دانلود کتاب بقا برای مبتدیان">
                            <figure class="book-hero-cover">
                                <img src="{COVER_IMAGE_REL}" alt="جلد فارسی کتاب بقا برای مبتدیان" title="جلد فارسی کتاب بقا برای مبتدیان" loading="eager" />
                            </figure>
                            <div class="book-hero-info">
                                <h2>بقا برای مبتدیان</h2>
                                <p class="book-hero-subtitle">راهنمای گام‌به‌گام اردو زدن و مهارت‌های طبیعت‌گردی — اثر کالین تاول، ترجمه فارسی علی رستمی</p>
                                <div class="book-badges">
                                    <span class="book-badge"><i class="far fa-file-pdf fa-fw" aria-hidden="true"></i> PDF 1.7</span>
                                    <span class="book-badge"><i class="far fa-copy fa-fw" aria-hidden="true"></i> ۱۲۲ صفحه</span>
                                    <span class="book-badge"><i class="far fa-bookmark fa-fw" aria-hidden="true"></i> ۷۵ نشانک</span>
                                    <span class="book-badge"><i class="fas fa-hdd fa-fw" aria-hidden="true"></i> ۳۳٫۲ مگابایت</span>
                                </div>
                                <div class="book-cta-actions">
                                    <a href="{DOWNLOAD_URL}" class="download-cta-btn" rel="noopener">
                                        <i class="fas fa-download fa-fw" aria-hidden="true"></i> دانلود مستقیم PDF از گیتهاب
                                    </a>
                                    <a href="{REPO_URL}" class="github-cta-btn" target="_blank" rel="noopener noreferrer">
                                        <i class="fab fa-github fa-fw" aria-hidden="true"></i> مشاهده در گیتهاب
                                    </a>
                                </div>
                            </div>
                        </section>

                        <div class="article-toc">
                            <div class="article-toc-title">
                                <i class="fas fa-list-ul fa-fw" aria-hidden="true"></i> فهرست مطالب
                            </div>
                            {toc_html}
                        </div>

                        <div class="content" id="content">
                            {article_html}

                            <div class="download-cta-box">
                                <div>
                                    <strong>دریافت نسخه کامل PDF از گیتهاب</strong>
                                    <div style="font-size:.92rem; opacity:.85; margin-top:.25rem;">
                                        فایل <code>Survival_For_Beginners_Persian.pdf</code> — ۱۲۲ صفحه مصور با ۷۵ نشانک و حجم حدود ۳۳٫۲ مگابایت
                                    </div>
                                </div>
                                <div class="book-cta-actions">
                                    <a href="{DOWNLOAD_URL}" class="download-cta-btn" rel="noopener">
                                        <i class="fas fa-download fa-fw" aria-hidden="true"></i> دانلود مستقیم PDF
                                    </a>
                                    <a href="{REPO_URL}" class="github-cta-btn" target="_blank" rel="noopener noreferrer">
                                        <i class="fab fa-github fa-fw" aria-hidden="true"></i> مخزن گیتهاب
                                    </a>
                                </div>
                            </div>

                            <div class="donate-cta-box">
                                <div>
                                    <strong>حمایت از ترجمه و پروژه‌های متن‌باز</strong>
                                    <div style="font-size:.92rem; opacity:.85; margin-top:.25rem;">
                                        اگر این ترجمه برای شما مفید بوده است، با ستاره در گیتهاب یا حمایت مالی می‌توانید در ادامه مسیر همراه شوید.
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
                                    <span><a href="/posts/">همه مقالات</a></span>&nbsp;|&nbsp;<span><a href="/">خانه</a></span>
                                </section>
                            </div>

                            <div class="post-nav">
                                <a href="/posts/why-donate-to-open-source-projects/" class="prev" rel="prev" title="چرا باید از نرم‌افزارهای رایگان و پروژه‌های متن‌باز حمایت مالی کنیم؟">
                                    <i class="fas fa-angle-right fa-fw" aria-hidden="true"></i> چرا باید از پروژه‌های متن‌باز حمایت مالی کنیم؟
                                </a>
                            </div>
                        </div>
                    </article>
                </div>
            </main>

            {theme.FOOTER}

        {theme.SCRIPTS}
    </body>
</html>
"""

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(full_html, encoding="utf-8")
    print(f"Generated {OUT_PATH} ({word_count} words, {reading_minutes} min read)")


if __name__ == "__main__":
    main()

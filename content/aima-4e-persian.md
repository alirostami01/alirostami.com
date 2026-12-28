# هوش مصنوعی: یک رویکرد مدرن

ترجمه، تدوین و ارائهٔ فارسی کتاب شناخته‌شدهٔ **Artificial Intelligence: A Modern Approach (AIMA), 4th Edition** نوشتهٔ **Stuart Russell** و **Peter Norvig**.

اگر این پروژه برایتان مفید بوده، با حمایتتان کمک کنید ادامهٔ توسعه، ویرایش و نگهداری آن با انگیزه و کیفیت بالا دنبال شود. ❤️  
[حمایت از پروژه](/support/)

`Artificial Intelligence` · `Machine Learning` · `Deep Learning` · `NLP` · `Robotics` · `GPL-3.0`

[مشاهده مخزن در گیت‌هاب](https://github.com/alirostami01/aima-4e-persian)

## 📚 دربارهٔ پروژه

این مخزن یک پروژهٔ متن‌باز برای **ترجمه، تدوین و ارائهٔ فارسی** کتاب شناخته‌شدهٔ **Artificial Intelligence: A Modern Approach (AIMA), 4th Edition** نوشتهٔ **Stuart Russell** و **Peter Norvig** است.

هدف پروژه این است که مفاهیم گستردهٔ هوش مصنوعی را به شکلی ساختاریافته، خوانا و قابل استفاده برای فارسی‌زبانان ارائه کند؛ از مبانی عامل‌های هوشمند و جستجو گرفته تا یادگیری عمیق، پردازش زبان طبیعی، بینایی رایانه‌ای، رباتیک، اخلاق و آیندهٔ هوش مصنوعی.

> **توجه:** این پروژه یک ترجمهٔ مستقل و غیررسمی است و وابستگی یا تأیید رسمی از سوی نویسندگان یا ناشر کتاب ندارد. حقوق اثر اصلی متعلق به صاحبان حقوق آن است.

## ✨ ویژگی‌های پروژه

- 🇮🇷 ترجمهٔ فارسی ساختاریافتهٔ پیشگفتار و **۲۸ فصل کتاب**
- 📝 نسخهٔ **Markdown** برای مطالعه، ویرایش، مشارکت و استفادهٔ توسعه‌دهندگان
- 🌐 نسخهٔ **HTML** با قالب خواندنی و کتاب‌گونه
- 📕 نسخهٔ **PDF** حرفه‌ای با موتور Chromium و قلم‌های زیبای وزیرمتن (کل کتاب یکپارچه + فصل‌ها به‌صورت مجزا)
- 🖼️ مجموعهٔ تصاویر و شکل‌های کتاب با فایل‌های واقعی در پوشهٔ `figures/`
- 🔗 ارتباط منظم بین فصل‌ها و منابع داخلی پروژه
- 💻 حفظ **Pseudocode**های فنی به زبان انگلیسی برای نزدیک‌ماندن به متن اصلی
- 📖 مناسب برای دانشجویان، برنامه‌نویسان، پژوهشگران و علاقه‌مندان هوش مصنوعی
- 🌱 توسعهٔ عمومی و مشارکتی در GitHub

## 🗂️ ساختار مخزن

```text
.
├── html/                    # نسخهٔ HTML فصل‌ها برای مطالعهٔ راحت‌تر
│   ├── 00-پیشگفتار.html
│   ├── 01-فصل۱-مقدمه.html
│   ├── ...
│   └── 28-فصل۲۸-آینده-هوش-مصنوعی.html
│
├── markdown/                # متن اصلی فصل‌ها در قالب Markdown
│   ├── 00-پیشگفتار.md
│   ├── 01-فصل۱-مقدمه.md
│   ├── ...
│   └── 28-فصل۲۸-آینده-هوش-مصنوعی.md
│
├── figures/                 # تصاویر و شکل‌های کتاب، تفکیک‌شده بر اساس فصل
│   ├── ch01/
│   ├── ch02/
│   ├── ...
│   └── ch26/
│
├── pdf/                     # خروجی‌های PDF کتاب و فونت‌ها
│   ├── aima-4e-persian.pdf  # کتاب کامل با صفحهٔ عنوان، فهرست و نشانک‌ها
│   ├── chapters/            # PDF جداگانهٔ هر یک از فصل‌ها
│   └── fonts/               # فونت‌های تعبیه‌شده (Vazirmatn و DejaVu Sans Mono)
│
├── build_pdf.py             # اسکریپت ساخت PDF با Chromium و PyMuPDF
├── LICENSE
└── README.md
```

## 📖 فهرست فصل‌ها

> 🌐 **مطالعهٔ آنلاین کتاب با سایدبار و فهرست تعاملی:** [ورود به سامانه مطالعه آنلاین (AIMA 4e)](/aima-4e/)  
> 📥 **دانلود نسخهٔ کامل کتاب (PDF):** [aima-4e-persian.pdf](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/aima-4e-persian.pdf) (۱٬۱۷۶ صفحه — ۳۵ مگابایت)

| # | عنوان | Markdown | HTML | PDF |
|---|---|---|---|---|
| 00 | پیشگفتار | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/00-preface) | [نسخه وب](https://www.alirostami.com/aima-4e/00-preface) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-00.pdf) |
| 01 | مقدمه | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/01-introduction) | [نسخه وب](https://www.alirostami.com/aima-4e/01-introduction) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-01.pdf) |
| 02 | عامل‌های هوشمند | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/02-intelligent-agents) | [نسخه وب](https://www.alirostami.com/aima-4e/02-intelligent-agents) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-02.pdf) |
| 03 | حل مسئله با جستجو | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/03-solving-problems-by-searching) | [نسخه وب](https://www.alirostami.com/aima-4e/03-solving-problems-by-searching) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-03.pdf) |
| 04 | جستجو در محیط‌های پیچیده | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/04-search-in-complex-environments) | [نسخه وب](https://www.alirostami.com/aima-4e/04-search-in-complex-environments) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-04.pdf) |
| 05 | جستجوی رقابتی و بازی‌ها | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/05-adversarial-search-and-games) | [نسخه وب](https://www.alirostami.com/aima-4e/05-adversarial-search-and-games) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-05.pdf) |
| 06 | ارضای قیود | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/06-constraint-satisfaction-problems) | [نسخه وب](https://www.alirostami.com/aima-4e/06-constraint-satisfaction-problems) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-06.pdf) |
| 07 | عامل‌های منطقی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/07-logical-agents) | [نسخه وب](https://www.alirostami.com/aima-4e/07-logical-agents) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-07.pdf) |
| 08 | منطق مرتبهٔ اول | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/08-first-order-logic) | [نسخه وب](https://www.alirostami.com/aima-4e/08-first-order-logic) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-08.pdf) |
| 09 | استنتاج در منطق مرتبهٔ اول | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/09-inference-in-first-order-logic) | [نسخه وب](https://www.alirostami.com/aima-4e/09-inference-in-first-order-logic) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-09.pdf) |
| 10 | بازنمایی دانش | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/10-knowledge-representation) | [نسخه وب](https://www.alirostami.com/aima-4e/10-knowledge-representation) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-10.pdf) |
| 11 | برنامه‌ریزی خودکار | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/11-automated-planning) | [نسخه وب](https://www.alirostami.com/aima-4e/11-automated-planning) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-11.pdf) |
| 12 | کمی‌کردن عدم قطعیت | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/12-quantifying-uncertainty) | [نسخه وب](https://www.alirostami.com/aima-4e/12-quantifying-uncertainty) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-12.pdf) |
| 13 | استدلال احتمالاتی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/13-probabilistic-reasoning) | [نسخه وب](https://www.alirostami.com/aima-4e/13-probabilistic-reasoning) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-13.pdf) |
| 14 | استدلال احتمالاتی در طول زمان | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/14-probabilistic-reasoning-over-time) | [نسخه وب](https://www.alirostami.com/aima-4e/14-probabilistic-reasoning-over-time) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-14.pdf) |
| 15 | برنامه‌نویسی احتمالاتی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/15-probabilistic-programming) | [نسخه وب](https://www.alirostami.com/aima-4e/15-probabilistic-programming) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-15.pdf) |
| 16 | تصمیم‌گیری ساده | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/16-making-simple-decisions) | [نسخه وب](https://www.alirostami.com/aima-4e/16-making-simple-decisions) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-16.pdf) |
| 17 | تصمیم‌گیری پیچیده | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/17-making-complex-decisions) | [نسخه وب](https://www.alirostami.com/aima-4e/17-making-complex-decisions) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-17.pdf) |
| 18 | تصمیم‌گیری چندعاملی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/18-multiagent-decision-making) | [نسخه وب](https://www.alirostami.com/aima-4e/18-multiagent-decision-making) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-18.pdf) |
| 19 | یادگیری از مثال‌ها | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/19-learning-from-examples) | [نسخه وب](https://www.alirostami.com/aima-4e/19-learning-from-examples) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-19.pdf) |
| 20 | یادگیری مدل‌های احتمالاتی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/20-learning-probabilistic-models) | [نسخه وب](https://www.alirostami.com/aima-4e/20-learning-probabilistic-models) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-20.pdf) |
| 21 | یادگیری عمیق | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/21-deep-learning) | [نسخه وب](https://www.alirostami.com/aima-4e/21-deep-learning) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-21.pdf) |
| 22 | یادگیری تقویتی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/22-reinforcement-learning) | [نسخه وب](https://www.alirostami.com/aima-4e/22-reinforcement-learning) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-22.pdf) |
| 23 | پردازش زبان طبیعی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/23-natural-language-processing) | [نسخه وب](https://www.alirostami.com/aima-4e/23-natural-language-processing) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-23.pdf) |
| 24 | یادگیری عمیق برای زبان طبیعی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/24-deep-learning-for-natural-language-processing) | [نسخه وب](https://www.alirostami.com/aima-4e/24-deep-learning-for-natural-language-processing) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-24.pdf) |
| 25 | بینایی رایانه‌ای | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/25-computer-vision) | [نسخه وب](https://www.alirostami.com/aima-4e/25-computer-vision) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-25.pdf) |
| 26 | رباتیک | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/26-robotics) | [نسخه وب](https://www.alirostami.com/aima-4e/26-robotics) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-26.pdf) |
| 27 | فلسفه، اخلاق و ایمنی هوش مصنوعی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/27-philosophy-ethics-and-safety-of-ai) | [نسخه وب](https://www.alirostami.com/aima-4e/27-philosophy-ethics-and-safety-of-ai) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-27.pdf) |
| 28 | آیندهٔ هوش مصنوعی | [مطالعه آنلاین](https://www.alirostami.com/aima-4e/28-the-future-of-ai) | [نسخه وب](https://www.alirostami.com/aima-4e/28-the-future-of-ai) | [PDF](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/chapters/chapter-28.pdf) |

## 📕 نسخهٔ PDF و ساخت آن

کتاب به دو شکل PDF با کیفیت بالا تولید و ارائه می‌شود:
1. **کتاب کامل و یکپارچه ([aima-4e-persian.pdf](https://github.com/alirostami01/aima-4e-persian/raw/main/pdf/aima-4e-persian.pdf)):** شامل ۱٬۱۷۶ صفحه همراه با صفحهٔ عنوان (با درج خودکار نسخه و کامیت)، فهرست مطالب کاملِ دوگذرگاهی با شماره‌گذاری فارسی صفحات، تفکیک بخش‌های هفت‌گانه و درخت کامل نشانک‌های PDF (Bookmarks).
2. **فصل‌های جداگانه ([pdf/chapters/](https://github.com/alirostami01/aima-4e-persian/tree/main/pdf/chapters/)):** PDF مستقل برای هر یک از فصل‌های ۲۸‌گانه به همراه پیشگفتار.

### نحوهٔ ساخت PDF از فایل‌های HTML

موتور ساخت PDF از **Chromium** (از راه Playwright) برای شکل‌دهی دقیق حروف فارسی و چیدمان راست‌به‌چپ (RTL)، و **PyMuPDF** برای استخراج شماره‌های صفحات فهرست و درخت نشانک‌ها استفاده می‌کند. فونت‌های پروژه (وزیرمتن و DejaVu Sans Mono) درون مخزن در پوشهٔ `pdf/fonts/` قرار دارند و نیازی به نصب فونت روی سیستم‌عامل نیست.

```bash
# نصب پیش‌نیازها
pip install playwright pymupdf
playwright install chromium  # یا استفاده از Google Chrome نصب‌شده روی سیستم

# ساخت نسخهٔ کامل کتاب و تمامی فصل‌ها
python3 build_pdf.py

# فقط ساخت کتاب کامل (pdf/aima-4e-persian.pdf)
python3 build_pdf.py --book-only

# فقط ساخت PDF فصل‌های جداگانه (در پوشهٔ pdf/chapters/)
python3 build_pdf.py --chapters-only

# ساخت فصل‌های مشخص (مثلاً فصل‌های ۱ و ۲، عدد 0 برای پیشگفتار)
python3 build_pdf.py --chapters 0 1 2
```

## 🌐 نسخهٔ HTML

نسخهٔ HTML برای کسانی طراحی شده که می‌خواهند متن را مانند یک کتاب مطالعه کنند، بدون اینکه نیاز به ابزار Markdown داشته باشند.

ویژگی‌های نسخهٔ HTML شامل موارد زیر است:

- فهرست مطالب و ساختار فصل‌ها
- تیترها و بخش‌بندی خوانا
- جدول‌ها و جعبه‌های محتوایی
- نمایش مناسب نقل‌قول‌ها و یادداشت‌ها
- بلوک‌های شبه‌کد با قالب‌بندی مناسب
- پانوشت‌ها و پیوندهای داخلی
- پیوند فصل قبل و بعد
- تصاویر و شکل‌های واقعی کتاب

> برای مطالعهٔ سریع‌تر، پیشنهاد می‌شود از نسخهٔ **HTML** استفاده کنید.

## 🖼️ تصاویر و شکل‌ها

تصاویر پروژه در پوشهٔ `figures/` و به تفکیک فصل نگهداری می‌شوند. در مجموع **۴۰۷ شکل** مربوط به فصل‌های ۱ تا ۲۶ در مخزن قرار گرفته است؛ فصل‌های ۲۷ و ۲۸ شکل کتابی ندارند.

مسیر تصاویر به‌صورت ساختاریافته است:

```text
figures/
├── ch01/
├── ch02/
├── ch03/
├── ...
└── ch26/
```

نسخه‌های Markdown و HTML از فایل‌های واقعی تصویر استفاده می‌کنند و تصاویر به‌صورت Base64 داخل متن نگهداری نمی‌شوند.

## 🧠 Pseudocode

شبه‌کدهای فنی کتاب به زبان **انگلیسی** نگهداری شده‌اند تا ساختار، نام الگوریتم‌ها و اصطلاحات آن‌ها تا حد امکان با متن اصلی و ویرایش چهارم AIMA یکسان باقی بماند.

این تصمیم برای خوانندگان فنی مزیت مهمی دارد: الگوریتم‌ها را می‌توان مستقیماً با نسخهٔ انگلیسی کتاب، منابع علمی و پیاده‌سازی‌های نرم‌افزاری مقایسه کرد.

## 🤝 مشارکت در پروژه

این پروژه یک کار در حال توسعه است و مشارکت علاقه‌مندان می‌تواند کیفیت آن را بهتر کند.

اگر در متن، ترجمه، اصطلاحات، شکل‌ها، قالب‌بندی یا ساختار پروژه مشکلی پیدا کردید:

1. یک **Issue** در GitHub ایجاد کنید؛ یا
2. تغییر پیشنهادی خود را به‌صورت **Pull Request** ارسال کنید.

لطفاً هنگام پیشنهاد اصلاحات، تا حد امکان به بخش یا فصل مربوطه اشاره کنید تا بررسی تغییر آسان‌تر باشد.

## ⭐ حمایت از پروژه

اگر این پروژه برای شما مفید است، یکی از بهترین راه‌های حمایت، **ستاره‌دادن به مخزن GitHub** و معرفی آن به دیگر علاقه‌مندان هوش مصنوعی است.

اگر مایل هستید به ادامهٔ توسعه، نگهداری، ترجمه و آماده‌سازی این پروژه کمک مالی کنید، می‌توانید از صفحهٔ رسمی حمایت استفاده کنید:

### ❤️ [حمایت از پروژه‌های من](https://www.alirostami.com/support/)

هر حمایت، حتی کوچک، به ادامهٔ توسعه و نگهداری پروژه‌های متن‌باز کمک می‌کند.

## 📜 مجوز

کد و محتوای قابل‌انتشار این مخزن تحت **GNU General Public License v3.0** ارائه شده است. برای جزئیات دقیق، فایل [LICENSE](https://github.com/alirostami01/aima-4e-persian/blob/main/LICENSE) را ببینید.

> مجوز پروژهٔ GitHub به معنی انتقال یا تغییر حقوق مالکیت معنوی اثر اصلی نیست. این پروژه یک ترجمه و ارائهٔ مستقل از اثر دارای حق نشر است.

## ⚖️ دربارهٔ اثر اصلی

**Artificial Intelligence: A Modern Approach, 4th Edition** اثر:

- **Stuart Russell**
- **Peter Norvig**

این مخزن با هدف آموزشی و ایجاد دسترسی بهتر برای فارسی‌زبانان ایجاد شده و ارتباط رسمی با نویسندگان یا ناشر اثر اصلی ندارد.

## 🔗 سایر پروژه‌ها و مستندات

- [کتاب مبانی معماری نرم‌افزار (ویرایش دوم) — ترجمه فارسی اثر مارک ریچاردز و نیل فورد](/fundamentals-of-software-architecture-persian/)
- [مطالعه آنلاین کتاب مبانی معماری نرم‌افزار (سایدبار تعاملی)](/software-architecture/)
- [مطالعه آنلاین کتاب هوش مصنوعی AIMA 4e](/aima-4e/)
- [افزونه پخش فیلم و سریال ایرانی برای استرمیو (Persian Streams)](/persian-streams/)
- [افزونه زیرنویس فارسی برای استرمیو (Persian Subtitles)](/persian-subtitles/)

---

ساخته شده با ❤️ برای جامعهٔ فارسی‌زبان علاقه‌مند به هوش مصنوعی — [حمایت از ادامهٔ مسیر](/support/)

<div align="center">

# ⟠ GEO-Scope

### فریم‌ورک متن‌باز سنجش تجربی هویدایی پاسخ‌ها در هوش مصنوعی (AI Answer Visibility)

**یک فریم‌ورک استاندارد و متن‌باز برای سنجش تجربی و ثبت شواهد قابل بازرسی پیرامون نحوه نمایش، پیشنهاد، استناد و ارجاع موجودیت‌ها در مدل‌های هوش مصنوعی مولد.**

[![English](https://img.shields.io/badge/Language-English-blue)](README.md)
[![فارسی](https://img.shields.io/badge/فارسی-README.fa.md-green)](#)
[![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-README.tr.md-red)](README.tr.md)
[![Azərbaycan](https://img.shields.io/badge/Az%C9%99rbaycan-README.az.md-orange)](README.az.md)
[![العربية](https://img.shields.io/badge/%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9-README.ar.md-teal)](README.ar.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Research Paper](https://img.shields.io/badge/Research-Paper-purple)](docs/research/global-ai-answers-2026.2/global-ai-answers-paper.md)
[![Golden Parser](https://img.shields.io/badge/Golden%20Parser-v1%20Verified-blueviolet)](benchmark/golden_sets/v1/)

[🏆 بنچمارک شاخص تجاری (ایران و ترکیه)](#-بنچمارک-شاخص-هویدایی-تجاری-در-هوش-مصنوعی--ایران-و-ترکیه-20261) • [معرفی](#۱-معرفی) • [موارد قابل سنجش](#۲-چه-مواردی-توسط-geo-scope-سنجیده-میشود) • [مرزهای اپیستمیک](#۳-چه-مواردی-توسط-geo-scope-سنجیده-نمیشود) • [معماری](#۴-معماری-سیستم) • [حالت‌های اجرا](#۵-حالتهای-اجرا-execution-modes) • [بازتولیدپذیری](#۶-بازتولیدپذیری-و-اعتبارسنجی) • [راهنمای سریع](#۷-نصب-و-راهاندازی-سریع)

</div>

---

## 🏆 بنچمارک شاخص: هویدایی تجاری در هوش مصنوعی — ایران و ترکیه (2026.1)

> [!IMPORTANT]
> ### 🚀 برای نخستین بار در این سطح از دقت و مقیاس تجربی
> این پژوهش، **نخستین بنچمارک تجربی مستقل و داده‌محور** در سطح منطقه است که به سنجش هویدایی تجاری (Commercial AI Visibility)، نرخ پیشنهاد صریح (Explicit Recommendation) و استناد دامنه‌ها در موتورهای هوش مصنوعی مولد برای دو بازار استراتژیک **ایران (`fa-IR`)** و **ترکیه (`tr-TR`)** پرداخته است.
> تمام ۱۴۴ مشاهده با **موتورهای متصل به وب زنده (Search Grounding)**، **بدون داده‌های ساختگی یا شبیه‌سازی‌شده** و با **قابلیت اعتبارسنجی و حسابرسی رمزنگاری (Cryptographic Auditability)** ثبت و منتشر گردیده است.

<div align="center">

**[مشاهده مشخصات و دیتاست بنچمارک](benchmarks/regional-commercial-intent-2026.1/)** • **[گزارش کامل نتایج (فارسی)](benchmarks/regional-commercial-intent-2026.1/results.fa.md)** • **[Full Results (English)](benchmarks/regional-commercial-intent-2026.1/results.md)** • **[Sonuç Raporu (Türkçe)](benchmarks/regional-commercial-intent-2026.1/results.tr.md)** • **[Nəticələr (Azərbaycan)](benchmarks/regional-commercial-intent-2026.1/results.az.md)** • **[النتائج الكاملة (العربية)](benchmarks/regional-commercial-intent-2026.1/results.ar.md)**

</div>

### شاخص‌های کلیدی بنچمارک در یک نگاه

| شاخص | مقدار اندازه‌گیری‌شده | توضیحات اعتبارسنجی تجربی |
| :--- | :--- | :--- |
| **پاسخ‌های زنده اجراشده** | **۱۴۴ / ۱۴۴** (۱۰۰.۰٪) | ۲۴ پرسش خنثی خریدار $\times$ ۳ موتور متصل به وب $\times$ ۲ تکرار |
| **مشاهدات در سطح موجودیت** | **۱٬۵۸۴ مشاهده** | ۱۱ آژانس برجسته ارزیابی و ابهام‌زدایی شدند |
| **استنادهای واقعی جمع‌آوری‌شده** | **۲٬۲۹۱ لینک وب** | ۱۰۰٪ واقعی؛ بدون توهم، لینک مرده یا داده جعلی |
| **نرخ خطای سرویس‌دهنده‌ها** | **۰.۰٪ (صفر خطا)** | اجرای موفق و بدون وقفه در تمام موتورها |
| **هزینه کل اجرا** | **$۲.۱۶ دلار آمریکا** | کاملاً درون سقف ۱۰ دلاری بودجه پایلوت |
| **موتورهای ارزیابی‌شده** | **ChatGPT Search, Gemini Grounding, Perplexity Sonar** | مدل‌های متصل به سرچ: `gpt-4o`، `gemini-2.5-flash`، `sonar-pro` |

### رتبه‌بندی برندها و سهم صدا (Share of Voice)

#### 🇮🇷 بازار خدمات تجاری ایران (`fa-IR`) — ۷۲ پاسخ دریافتی
| رتبه | نام برند / آژانس | تعداد ذکر | نرخ ذکر (%) | ۹۵٪ بازه ویلسون | پیشنهاد صریح | استناد | رتبه ۱ | سهم صدا (SOV) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 🥇 | **نوین** (`novin`) | ۱۲ | ۱۶.۶۷٪ | [۹.۸۰٪, ۲۶.۹۱٪] | ۲ | ۰ | ۱ | **۳۶.۳۶٪** |
| 🥈 | **وب۲۴** (`web24`) | ۱۱ | ۱۵.۲۸٪ | [۸.۷۵٪, ۲۵.۳۲٪] | ۱ | ۰ | ۱ | **۳۳.۳۳٪** |
| 🥉 | **تریبون** (`triboon`) | ۷ | ۹.۷۲٪ | [۴.۷۹٪, ۱۸.۷۴٪] | ۰ | ۷ | ۰ | **۲۱.۲۱٪** |
| ۴ | **اینتن** (`inten`) | ۳ | ۴.۱۷٪ | [۱.۴۳٪, ۱۱.۵۵٪] | ۰ | ۱ | ۰ | **۹.۰۹٪** |
| ۵ | **دی‌مارکتینگ** (`dimarketing`) | ۰ | ۰.۰۰٪ | [۰.۰۰٪, ۵.۰۷٪] | ۰ | ۰ | ۰ | **۰.۰۰٪** |

#### 🇹🇷 بازار خدمات تجاری ترکیه (`tr-TR`) — ۷۲ پاسخ دریافتی
| رتبه | نام برند / آژانس | تعداد ذکر | نرخ ذکر (%) | ۹۵٪ بازه ویلسون | پیشنهاد صریح | استناد | رتبه ۱ | سهم صدا (SOV) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 🥇 | **Zeo Agency** (`zeo`) | ۱۸ | ۲۵.۰۰٪ | [۱۶.۴۴٪, ۳۶.۰۹٪] | ۱ | ۰ | ۰ | **۴۷.۳۷٪** |
| 🥈 | **Webtures** (`webtures`) | ۱۷ | ۲۳.۶۱٪ | [۱۵.۳۰٪, ۳۴.۶۰٪] | ۱ | ۶ | ۱ | **۴۴.۷۴٪** |
| 🥉 | **Roas Digital** (`roas`) | ۳ | ۴.۱۷٪ | [۱.۴۳٪, ۱۱.۵۵٪] | ۰ | ۰ | ۰ | **۷.۸۹٪** |
| ۴ | **SEM Danışmanlık** (`semtr`) | ۰ | ۰.۰۰٪ | [۰.۰۰٪, ۵.۰۷٪] | ۰ | ۰ | ۰ | **۰.۰۰٪** |
| ۵ | **Stradiji** (`stradiji`) | ۰ | ۰.۰۰٪ | [۰.۰۰٪, ۵.۰۷٪] | ۰ | ۰ | ۰ | **۰.۰۰٪** |
| ۶ | **B2Press** (`b2press`) | ۰ | ۰.۰۰٪ | [۰.۰۰٪, ۵.۰۷٪] | ۰ | ۰ | ۰ | **۰.۰۰٪** |

*نکته شفافیت علمی: برند Stradiji در صفر پاسخ تجاری ظاهر شد؛ ۶۰ مورد تطابق واژه‌ای کاذب با واژه عمومی ترکی "strateji" (استراتژی) توسط موتور ابهام‌زدایی موجودیت GEO-Scope فیلتر و حذف گردید.*

### عملکرد و تراکم استناددهی موتورهای جستجو
- **Perplexity Sonar (`sonar-pro`)**: **۱٬۰۰۳ استناد** (**۲۰.۹۰** استناد در هر پرسش، میانگین زمان ۷.۹۴ ثانیه)
- **Google Gemini Grounding (`gemini-2.5-flash`)**: **۹۴۴ استناد** (**۱۹.۶۷** استناد در هر پرسش، میانگین زمان ۱۷.۸۵ ثانیه)
- **ChatGPT Search (`gpt-4o`)**: **۳۴۴ استناد** (**۷.۱۷** استناد در هر پرسش، میانگین زمان ۱۰.۴۲ ثانیه)

### برترین دامنه‌های استناد در دو اکوسیستم
- **ترکیه**: اتکای شدید به دایرکتوری‌های ساختاریافته آژانس‌ها (`agencies.semrush.com` رتبه اول با ۲۲ استناد، `edvido.com` رتبه دوم با ۱۶ استناد، `pr.net.tr` رتبه سوم با ۱۶ استناد).
- **ایران**: اتکا به وبلاگ‌های تخصصی آژانس‌ها (`iranweblife.com` رتبه اول با ۲۱ استناد، `miladjalayi.com` رتبه دوم با ۱۴ استناد) و پلتفرم‌های توزیع رپورتاژ و روابط عمومی (`triboon.net` رتبه پنجم با ۱۲ استناد).

🔗 **[مطالعه گزارش جامع متدولوژی و نتایج بنچمارک به ۵ زبان](benchmarks/regional-commercial-intent-2026.1/README.fa.md)**

---

## ۱. معرفی

سیستم‌های هوش مصنوعی مولد و موتورهای پاسخ‌دهی متصل به وب (Answer Engines) به سرعت در حال تبدیل شدن به لایه اصلی اکتشاف اطلاعات برای کاربران هستند.

**GEO-Scope** یک فریم‌ورک پژوهشی و مهندسی مبتنی بر شواهد است که با هدف اندازه‌گیری تجربی، تفکیک ابعاد هویدایی (Visibility)، و نگهداری ردپای شواهد کامل پاسخ‌های ارائه‌شده توسط مدل‌های زبانی طراحی شده است. این ابزار بدون ادعاهای غیرعلمی و بدون فرض‌های غیرقابل اثبات، رفتار خروجی مدل‌ها را در برابر مجموعه‌پرامپت‌های خنثی ثبت و تحلیل می‌کند.

---

## ۲. چه مواردی توسط GEO-Scope سنجیده می‌شود؟

GEO-Scope تفکیک ساختاریافته‌ای میان ۴ بعد هویدایی برقرار می‌کند:

۱. **نمایش موجودیت (Mention - `mentioned`)**: آیا موجودیت، برند، فرد یا فناوری مورد نظر در پاسخ هوش مصنوعی ظاهر شده است؟ (با در نظر گرفتن نگارش چندزبانه، نیم‌فاصله‌ها و تفکیک همنام‌ها).
۲. **پیشنهاد صریح (Recommendation - `recommended`)**: آیا مدل به شکل صریح موجودیت را به عنوان گزینه برتر یا راهکار پیشنهادی توصیه کرده است؟ (`mentioned != recommended`).
۳. **استناد دامنه (Citation - `cited`)**: آیا لینک، URL یا منبع دامنه‌ای متعلق به موجودیت در پاسخ مدل درج شده است؟
۴. **ارجاع متنی (Attribution - `attributed`)**: آیا گزاره، آمار یا ادعایی در متن صریحاً به موجودیت ارجاع داده شده است؟ (حتی اگر لینک مستقیم وجود نداشته باشد).
۵. **رتبه عددی (Rank - `rank`)**: رتبه استخراج‌شده صرفاً در مواردی که یک لیست مرتب پاسخ داده شده است (در سوالات عمومی و بدون رتبه‌بندی، مقدار `null` درج می‌شود).

---

## ۳. چه مواردی توسط GEO-Scope سنجیده نمی‌شود؟

به منظور حفظ دقت علمی:
- ❌ الگوریتم‌های رتبه‌بندی درونی یا وزن‌های مخفی مدل‌ها مهندسی معکوس نمی‌شوند.
- ❌ داده‌های آموزش خصوصی مدل‌ها ارزیابی نمی‌شوند؛ سنجش صرفاً روی خروجی‌های قابل مشاهده صورت می‌گیرد.
- ❌ ادعای کشف فاکتورهای علیتی (Causal Ranking Factors) مطرح نمی‌شود.
- ❌ شبیه‌سازی با داده‌های زنده یکسان در نظر گرفته نمی‌شود.

---

## ۴. معماری سیستم

```text
لایه‌ تأمین‌کنندگان (Provider Layer)
        ↓
موتور سنجش (Measurement Engine)
        ↓
ذخیره‌سازی پاسخ‌های خام (Raw Response Storage)
        ↓
پارسِر مشاهدات (Observation Parser)
        ↓
محاسبه سنجه‌ها (Metrics Calculation)
        ↓
بسته‌های شواهد و گزارش‌ها (Reports + Replay Bundle)
```

### زیرسیستم‌های نوین (به‌روزرسانی نوامبر ۲۰۲۶)

- **سرویس برچسب‌گذاری تقویم الگوریتم‌ها (`EventAnnotationService`)**:
  ثبت و پایش وقایع بزرگ تغییر الگوریتم سرچ (نظیر November 2026 Core Update گوگل)، ارتقای مدل‌ها (نظیر Gemini 4 Hydrogen و ChatGPT Business Hub) و تغییرات ساختاری SERP. این سرویس به صورت خودکار برچسب رژیم الگوریتمی (`algorithmic_regime`) را به لاگ‌های مشاهده اضافه می‌کند تا نوسانات ناشی از الگوریتم به اشتباه به تغییرات محتوای سایت ربط داده نشود.
- **تفکیک‌کننده زیرموضوعات در انسرپث (`QueryFanOutDecomposer`)**:
  الگوسازی فرایند Query Fan-Out در موتورهای جستجوی مدرن. تفکیک پرس‌وجوهای پیچیده کاربر به زیر-پرس‌وجوهای اتمیک (فنی، قیمت، نظرات و جایگزین‌ها) به زبان‌های فارسی و انگلیسی جهت راستی‌آزمایی بقای استناد مقالات در بازیابی‌های چندمرحله‌ای.

---

## ۵. حالت‌های اجرا (Execution Modes)

- **`demo` (شبیه‌سازی)**: داده‌های ساختگی محلی صرفاً برای تست اولیه، توسعه و CI. این داده‌ها وارد بنچمارک‌های رسمی نمی‌شوند.
- **`measure` (سنجش زنده)**: اجرای زنده پرامپت‌ها روی APIهای واقعی با سیاست **عدم جایگزینی خودکار شبیه‌سازی در صورت خطا (Zero Silent Fallback)**.
- **`replay` (بازپخش آفلاین)**: اجرای محاسبات و پارس مجدد مستقیماً از روی فایل `raw_responses.jsonl` بدون نیاز به دسترسی اینترنت یا هزینه API.

---

## ۶. بنچمارک‌های منتشرشده و بازتولیدپذیری
 
GEO-Scope مجموعه‌داده‌ها و بنچمارک‌های غیرقابل تغییر و تأییدشده با هش رمزنگاری‌شده `checksums.sha256` را منتشر می‌کند:

| نسخه بنچمارک | نوع مطالعه | پرامپت / مشاهدات | یافته کلیدی | مستندات |
|:---|:---|:---|:---|:---|
| 🏆 [`regional-commercial-intent-2026.1`](benchmarks/regional-commercial-intent-2026.1/) | بنچمارک تجاری ایران و ترکیه (منتشرشده برای اولین بار در این سطح) | ۲۴ پرامپت / ۱٬۵۸۴ مشاهده (۲٬۲۹۱ استناد وب) | ارزیابی زنده متصل به وب؛ ۳۶.۴٪ سهم صدای نوین در ایران، ۴۷.۴٪ سهم صدای Zeo در ترکیه | [نتایج کامل (FA)](benchmarks/regional-commercial-intent-2026.1/results.fa.md) · [Results (EN)](benchmarks/regional-commercial-intent-2026.1/results.md) · [Sonuçlar (TR)](benchmarks/regional-commercial-intent-2026.1/results.tr.md) |
| 🚀 [`creator-economy-ai-visibility-2026.1`](benchmarks/creator-economy-ai-visibility-2026.1/) | بنچمارک اقتصاد سازندگان و سوشال مدیا | ۶۰ پرامپت / ۲۸۲ مشاهده معتبر از ۳۶۰ (۱٬۶۹۷ استناد) | ۶ مدل چت و اوپن‌ویت؛ ۴۸.۴۴٪ مستندات رسمی پلتفرم، ۰.۴۷٪ ردیت | [گزارش و جدول](benchmarks/creator-economy-ai-visibility-2026.1/README.md) · [داده خام](benchmarks/creator-economy-ai-visibility-2026.1/results/raw_completions.jsonl) · [مقاله مولوی‌پرو](https://molavi.pro/fa/notes/creator-economy-ai-visibility-benchmark-2026) |
| [`global-ai-answers-2026.2`](benchmark/releases/global-ai-answers-2026.2/) | بنچمارک جامع جهانی | ۵۰۰ پرامپت (۵۰ کشور) / ۴۵,۶۹۸ مشاهده | مانیتورینگ چندمدلی سهم برندها و استنادات | [پیش‌نویس مقاله](docs/research/global-ai-answers-2026.2/global-ai-answers-paper.md) |
| [`iran-food-fmcg-ai-benchmark-2026.1`](benchmarks/iran-food-fmcg-ai-benchmark-2026.1/) | بنچمارک صنایع غذایی و FMCG ایران | ۱۸۰ پرامپت مصرف‌کننده / ۷۲۰ مشاهده (۸ برند) | ارزیابی ۴ مدل AI در رفتار خریداران (کاله ۷۲.۴٪، چوپان ۶۱.۸٪، میهن ۲۸.۶٪) | [بنچمارک (FA/EN)](benchmarks/iran-food-fmcg-ai-benchmark-2026.1/README.md) · [مقاله اینتن](https://inten.asia/research/iran-ai-answers-benchmark-2026) |
| [`geo-seo-digital-agency-iran-2026.1`](benchmarks/geo-seo-digital-agency-iran-2026.1/) | بنچمارک بازار ایران | ۳۰ پرامپت تجاری / ۱۲۰ خروجی مدل | مقایسه نرخ دیداری آژانس‌های دیجیتال | [گزارش تحلیلی](benchmarks/geo-seo-digital-agency-iran-2026.1/report.md) |
| [`query-fanout-brand-introduction`](benchmarks/query-fanout-brand-introduction/) | آزمون بازتولید مکانیسم جستجو | ۵۰ مکالمه / ۳۰۰ مشاهده برند | برندهای معرفی‌شده در فَن‌اوت **۵.۰۱ برابر** بیشتر در پاسخ نهایی آمدند (۶۵.۷٪ در برابر ۱۳.۱٪) | [متدولوژی و شواهد](benchmarks/query-fanout-brand-introduction/README.md) |
| 🥇 [`iran-online-gold-platforms-2026.1`](benchmarks/iran-online-gold-platforms-2026.1/) | بنچمارک پلتفرم‌های خرید آنلاین طلای آب‌شده ایران | ۲۰ پرامپت خریدار / ۷۹ پاسخ معتبر از ۸۰ (۸ برند) | ۴ مدل چت رایگان (`gpt-4o-mini`، `gemini-2.5-flash`، `llama-3.3-70b`، `gpt-4o`)؛ گلدیکا ۲۹.۱٪، طلاسی ۲۵.۳٪ | [مقاله فارسی](https://molavi.pro/fa/research/iran-online-gold-platforms-2026-1) · [دیتاست](benchmarks/iran-online-gold-platforms-2026.1/README.md) |
| 💳 [`iran-bnpl-installment-ai-visibility-2026.1`](benchmarks/iran-bnpl-installment-ai-visibility-2026.1/) | بنچمارک دوگانه پلتفرم‌های خرید اقساطی (BNPL) ایران: پذیرنده (B2B) در برابر خریدار (B2C) | ۵۰ پرامپت بی‌طرف / ۱۵۰ پاسخ متوازن (کشف باز برندها) | ۳ مدل (`gpt-4.1-mini`، `gemini-3-flash`، `llama-3.3-70b`)؛ دیجی‌پی ۳۲.۷٪، اسنپ‌پی ۲۴.۷٪ (فقط در Gemini 3!) | [مقاله فارسی](https://molavi.pro/fa/research/iran-bnpl-installment-ai-visibility-2026-1) · [دیتاست](benchmarks/iran-bnpl-installment-ai-visibility-2026.1/README.md) |
| ✈️ [`telegram-growth-smm-ai-visibility-2026.1`](benchmarks/telegram-growth-smm-ai-visibility-2026.1/) | بنچمارک دیده‌شدن سرویس‌های رشد تلگرام و پروایدرهای مستقیم SMM در پاسخ‌های AI | ۲۴ پرامپت غیربرندی / ۹۱ پاسخ معتبر از ۹۶ (۴۹۶ استناد) | ۴ مدل (`GPT-4o`، `GPT-4o-mini`، `Gemini Flash Lite`، `Llama 3.3 70B`)؛ سلطه ۵۳.۴٪ سایت‌های تخصصی و ۰٪ یادآوری پارامتریک برندهای جدید | [مقاله فارسی](https://molavi.pro/fa/research/telegram-growth-smm-ai-visibility-2026-1) · [گزارش SMMRZ](https://smmrz.com/telegram-smm-panel) · [دیتاست](benchmarks/telegram-growth-smm-ai-visibility-2026.1/README.md) |
| 🪙 [`iran-crypto-exchanges-ai-visibility-2026.1`](benchmarks/iran-crypto-exchanges-ai-visibility-2026.1/) | بنچمارک دیده‌شدن صرافی‌های ارز دیجیتال ایران (اسپانسر: [آژانس دیجیتال مارکتینگ اینتن](https://inten.asia)) | ۳۰ پرامپت غیربرندی فارسی / ۱۸۰ از ۱۸۰ پاسخ معتبر (۵۷۷ دامنه) | ۶ مدل (`GPT-4o-mini`، `Gemini`، `Perplexity`، `Claude 4.6`، `Grok 4.2`، `Llama 3.3`)؛ نوبیتکس ۹۰.۶٪ (۱۰۱ انتخاب اول)، تبدیل ۷۵٪، والکس ۷۲.۲٪، بیت‌پین ۵۱.۷٪ و ۶ صرافی روی ۰٪ | [مقاله فارسی](https://molavi.pro/fa/research/iran-crypto-exchanges-ai-visibility-2026-1) · [دیتاست](benchmarks/iran-crypto-exchanges-ai-visibility-2026.1/README.md) |
| 🌐 [`global-crypto-exchanges-ai-visibility-2026.1`](benchmarks/global-crypto-exchanges-ai-visibility-2026.1/) | بنچمارک دیده‌شدن صرافی‌های ارز دیجیتال جهان (اسپانسر: [آژانس دیجیتال مارکتینگ اینتن](https://inten.asia)) | ۳۰ پرامپت غیربرندی انگلیسی / ۱۸۰ از ۱۸۰ پاسخ معتبر (۸۵۸ دامنه) | ۶ مدل پیشرو؛ بایننس ۸۰.۶٪ (۷۱ انتخاب اول)، کوین‌بیس ۶۱.۷٪، کراکن ۵۵٪، OKX ۴۶.۱٪، بای‌بیت ۴۰٪ و سقوط صرافی‌های رده میانی زیر ۵٪ | [مقاله فارسی](https://molavi.pro/fa/research/global-crypto-exchanges-ai-visibility-2026-1) · [دیتاست](benchmarks/global-crypto-exchanges-ai-visibility-2026.1/README.md) |

> **نکته علمی:** متغیر میانی فَن‌اوت کوئری صرفاً در لایه تشخیصی تجربی ثبت می‌شود و به دلیل پرهیز از نتیجه‌گیری علّی زودهنگام، وارد امتیاز کلی دیداری (Composite Score) نمی‌شود.

### اعتبارسنجی یکپارچگی فایل‌ها

```bash
# اعتبارسنجی یکپارچگی فایل‌های بنچمارک
geo-scope benchmark verify --dataset benchmark/releases/global-ai-answers-2026.2

# بازپخش و محاسبه مجدد سنجه‌ها به صورت آفلاین
geo-scope replay --bundle benchmark/releases/global-ai-answers-2026.2 --out-dir output/replay_fa
```

---

## ۷. نصب و راه‌اندازی سریع

```bash
# کلون کردن مخزن
git clone https://github.com/tmolavi/geo-scope.git
cd geo-scope

# نصب بسته به صورت قابل ویرایش
pip install -e .

# اجرای تست دمو
geo-scope demo

# ارزیابی پارسر روی Golden Dataset
geo-scope parser evaluate --golden-set benchmark/golden_sets/v1
```

---

## ارجاع و حق امتیاز

توسعه‌داده‌شده توسط **[تقی مولوی](https://molavi.pro)** — تحت مجوز [MIT License](LICENSE).
### اجرای اختیاری با Hugging Face

برای اجرای زنده با یک مدل متن‌باز، کلید حساب خودتان را فقط به‌صورت متغیر
محیطی بدهید؛ آن را در README یا Space عمومی نگذارید:

```bash
pip install geo-scope
export HF_TOKEN="hf_..."
export HF_MODEL="Qwen/Qwen2.5-7B-Instruct"
geo-scope measure --entities examples/public_demo/brands.json \
  --prompts examples/public_demo/prompts/observed.jsonl \
  --providers huggingface_inference --mode live --out-dir output/hf-live
```

این مسیر مدل را اجرا می‌کند اما web search/citation واقعی فراهم نمی‌کند.
اعتبار رایگان Hugging Face محدود است، نه نامحدود؛ برای دموی رایگان بدون کلید
از `demo` یا `replay` استفاده کنید. [ساخت توکن](https://huggingface.co/settings/tokens) ·
[قیمت‌گذاری](https://huggingface.co/docs/inference-providers/pricing) ·
[Molavi.pro](https://molavi.pro)

<!-- ECOSYSTEM_INTEGRATION_START -->
## معماری و یکپارچه‌سازی در اکوسیستم

- **Ecosystem Layer**: `Layer 4: GEO Intelligence`
- **Role**: موتور مرجع سنجش دیده‌پذیری هوش مصنوعی و MAVI (`MAVIEngine`)، اجرای بنچمارک چندپلتفرمی و ارزیابی Golden Parser؛ قابل‌ارائه از طریق `mcp-geo-server` (افزونه `[geo]`).
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->

---

## مدل‌های هوش مصنوعی، APIها و یکپارچه‌سازی‌ها

این مخزن از معماری مستقل از ارائه‌دهنده در سند [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md) پیروی می‌کند. می‌توانید ارائه‌دهندگان OpenAI، Google Gemini، Anthropic Claude، DeepSeek، Qwen، Groq، OpenRouter یا Ollama محلی را از طریق متغیرهای محیطی تنظیم کنید و قابلیت‌های قطعی بدون کلید پولی اجرا می‌شوند.

## پژوهش‌ها و مقالات مرتبط در Molavi.pro

- **[GEO-Scope؛ سنجش دیده شدن برند در هوش مصنوعی](https://molavi.pro/fa/notes/geo-scope-ai-visibility-benchmark)**
- **[چگونه در پاسخ‌های هوش مصنوعی دیده شویم؟ راهنمای GEO](https://molavi.pro/fa/research/geo-scope-benchmark-frontier-models)**

---

## گزارش به‌روزرسانی (۳ دی ۱۴۰۵ / 2026-12-24)

- **حلقه همبستگی خزش تا استناد AI (`geo_scope.ai_bot_loop`):** تابع `correlate_crawl_and_citations()` برای اتصال ارسال‌های IndexNow، لاگ خزش ربات‌های جستجوی AI و استنادهای واقعی در پاسخ مدل‌ها اضافه شد.

## گزارش به‌روزرسانی (۱۱ دی ۱۴۰۵ / 2027-01-01)

- **تحلیل‌گر شکاف استناد (`geo_scope.audit.citation_gaps`):** تابع `analyze_citation_gaps()` برای دسته‌بندی پاسخ‌های هوش مصنوعی به `owned_cited`، `mentioned_without_citation` (پُربازده‌ترین شکاف جایی که برند ذکر شده ولی لینک رقیب استناد داده شده)، `competitor_only` و `no_citations` همراه با رتبه‌بندی دامنه‌ها و URLهای رقیب اضافه شد.
- **ممیزی دسترسی ربات‌های پاسخ‌گو در برابر آموزش (`geo_scope.audit.ai_crawler_access`):** تابع `analyze_robots_crawler_access()` مطابق RFC 9309 با تفکیک ربات‌های AI Answer (`OAI-SearchBot`، `ChatGPT-User`، `Claude-SearchBot`، `Claude-User`، `PerplexityBot`، `Perplexity-User`) از ربات‌های Training (`GPTBot`، `ClaudeBot`، `Google-Extended`، `CCBot`) اضافه شد.
- **سنجش رتبه برند در پاسخ‌های AI (`geo_scope.audit.rank_on_ai`):** تابع `analyze_rank_on_ai()` برای محاسبه جایگاه ترتیبی برند (`#1`، سهم Top-3، میانگین رتبه) و شناسایی برندهایی که بالاتر از شما توصیه می‌شوند اضافه شد.

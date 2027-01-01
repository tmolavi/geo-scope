<div align="center">

# ⟠ GEO-Scope

### إطار عمل مفتوح المصدر للقياس التجريبي لظهور الإجابات في الذكاء الاصطناعي (AI Answer Visibility)

**إطار عمل تجريبي ومفتوح المصدر لقياس وحفظ أدلة ظهور الكيانات (Entity)، والتوصية بها، والاستشهاد بمصادرها، ونسب المعلومات إليها عبر أنظمة الذكاء الاصطناعي التوليدي.**

[![English](https://img.shields.io/badge/Language-English-blue)](README.md)
[![فارسی](https://img.shields.io/badge/فارسی-README.fa.md-green)](README.fa.md)
[![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-README.tr.md-red)](README.tr.md)
[![Azərbaycan](https://img.shields.io/badge/Az%C9%99rbaycan-README.az.md-orange)](README.az.md)
[![العربية](https://img.shields.io/badge/%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9-README.ar.md-teal)](#)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Research Paper](https://img.shields.io/badge/Research-Paper-purple)](docs/research/global-ai-answers-2026.2/global-ai-answers-paper.md)
[![Golden Parser](https://img.shields.io/badge/Golden%20Parser-v1%20Verified-blueviolet)](benchmark/golden_sets/v1/)

[🏆 المؤشر المعياري الرائد (إيران وتركيا)](#-المؤشر-المعياري-الرائد-ظهور-الأعمال-التجارية-في-الذكاء-الاصطناعي--إيران-وتركيا-20261) • [المقدمة](#١-المقدمة) • [ما يقيسه الإطار](#٢-ما-يقيسه-geo-scope) • [ما لا يقيسه الإطار](#٣-ما-لا-يقيسه-geo-scope) • [البنية الهندسية](#٤-البنية-الهندسية-للنظام) • [أنماط التشغيل](#٥-أنماط-التشغيل-execution-modes) • [إعادة الإنتاج](#٦-إعادة-الإنتاج-والتدقيق) • [دليل البدء السريع](#٧-التثبيت-والاستخدام)

</div>

---

## 🏆 المؤشر المعياري الرائد: ظهور الأعمال التجارية في الذكاء الاصطناعي — إيران وتركيا (2026.1)

> [!IMPORTANT]
> ### 🚀 يُنشر لأول مرة بهذا المستوى من الدقة والشمول التجريبي
> تمثل هذه الدراسة **أول مؤشر معياري تجريبي مستقل ومبني على الأدلة** لتقييم ظهور العلامات التجارية والشركات (Commercial AI Visibility)، ونسب التوصية الصريحة، واستشهادات الويب في محركات إجابات الذكاء الاصطناعي لسوقي **إيران (`fa-IR`)** و**تركيا (`tr-TR`)**.
> تم تنفيذ جميع الملاحظات الـ 144 عبر **محركات بحث حية ومحدثة لحظياً (Search Grounding)**، مع **استبعاد تام للبيانات المصطنعة أو الوهمية**، وبإمكانية **تدقيق مشفرة بالكامل (SHA-256)**.

<div align="center">

**[استكشاف بيانات ومواصفات المؤشر](benchmarks/regional-commercial-intent-2026.1/)** • **[التقرير الكامل للنتائج (العربية)](benchmarks/regional-commercial-intent-2026.1/results.ar.md)** • **[Full Results (English)](benchmarks/regional-commercial-intent-2026.1/results.md)** • **[گزارش نتایج (فارسی)](benchmarks/regional-commercial-intent-2026.1/results.fa.md)** • **[Sonuç Raporu (Türkçe)](benchmarks/regional-commercial-intent-2026.1/results.tr.md)** • **[Tam Nəticələr (Azərbaycan)](benchmarks/regional-commercial-intent-2026.1/results.az.md)**

</div>

### ملخص المؤشرات الرئيسية في لمحة

| المؤشر | القيمة المقاسة | ملاحظات التحقق التجريبي |
| :--- | :--- | :--- |
| **الإجابات الحية المنفذة** | **144 / 144** (100.0%) | 24 استفسار شراء محايد $\times$ 3 محركات متصلة بالبحث $\times$ تكراران |
| **ملاحظات الكيانات** | **1,584 ملاحظة** | تقييم 11 وكالة رائدة مع تدقيق إزالة الغموض |
| **الاستشهادات الموثقة** | **2,291 رابطاً** | صفر هلوسة؛ 100% روابط ومصادر ويب حقيقية |
| **معدل الخطأ** | **0.0% (صفر أخطاء)** | تنفيذ كامل وناجح دون أي استبدال للنماذج |
| **التكلفة الإجمالية** | **$2.16 دولار أمريكي** | أقل بكثير من سقف الميزانية المحدد بـ 10 دولارات |
| **المحركات المقيمة** | **ChatGPT Search, Gemini Grounding, Perplexity Sonar** | النماذج المتصلة بالبحث: `gpt-4o`، `gemini-2.5-flash`، `sonar-pro` |

### ترتيب الشركات وحصة الصوت (Share of Voice)

#### 🇹🇷 سوق الخدمات التجارية في تركيا (`tr-TR`) — 72 استجابة مكتملة
| الترتيب | الوكالة / العلامة التجارية | مرات الذكر | نسبة الذكر (%) | مجال ثقة ويلسون 95% | التوصية | الاستشهادات | المركز 1 | حصة الصوت (SOV) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 🥇 | **Zeo Agency** (`zeo`) | 18 | 25.00% | [16.44%, 36.09%] | 1 | 0 | 0 | **47.37%** |
| 🥈 | **Webtures** (`webtures`) | 17 | 23.61% | [15.30%, 34.60%] | 1 | 6 | 1 | **44.74%** |
| 🥉 | **Roas Digital** (`roas`) | 3 | 4.17% | [1.43%, 11.55%] | 0 | 0 | 0 | **7.89%** |
| 4 | **SEM Danışmanlık** (`semtr`) | 0 | 0.00% | [0.00%, 5.07%] | 0 | 0 | 0 | **0.00%** |
| 5 | **Stradiji** (`stradiji`) | 0 | 0.00% | [0.00%, 5.07%] | 0 | 0 | 0 | **0.00%** |
| 6 | **B2Press** (`b2press`) | 0 | 0.00% | [0.00%, 5.07%] | 0 | 0 | 0 | **0.00%** |

*ملاحظة إزالة الغموض عن الكيانات: سُجلت 0 إشارات حقيقية لوكالة Stradiji في سياق تجاري؛ وتمت تصفية 60 تطابقاً لغوياً خاطئاً مع الكلمة العامة "strateji" (استراتيجية) بواسطة محرك GEO-Scope بنجاح.*

#### 🇮🇷 سوق الخدمات التجارية في إيران (`fa-IR`) — 72 استجابة مكتملة
| الترتيب | الوكالة / العلامة التجارية | مرات الذكر | نسبة الذكر (%) | مجال ثقة ويلسون 95% | التوصية | الاستشهادات | المركز 1 | حصة الصوت (SOV) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 🥇 | **نوین** (`novin`) | 12 | 16.67% | [9.80%, 26.91%] | 2 | 0 | 1 | **36.36%** |
| 🥈 | **وب۲۴** (`web24`) | 11 | 15.28% | [8.75%, 25.32%] | 1 | 0 | 1 | **33.33%** |
| 🥉 | **تریبون** (`triboon`) | 7 | 9.72% | [4.79%, 18.74%] | 0 | 7 | 0 | **21.21%** |
| 4 | **اینتن** (`inten`) | 3 | 4.17% | [1.43%, 11.55%] | 0 | 1 | 0 | **9.09%** |
| 5 | **دی‌مارکتینگ** (`dimarketing`) | 0 | 0.00% | [0.00%, 5.07%] | 0 | 0 | 0 | **0.00%** |

### أداء محركات البحث وكثافة الاستشهاد
- **Perplexity Sonar (`sonar-pro`)**: **1,003 استشهادات** (**20.90** استشهاد/سؤال، متوسط الزمن 7.94 ثانية)
- **Google Gemini Grounding (`gemini-2.5-flash`)**: **944 استشهاداً** (**19.67** استشهاد/سؤال، متوسط الزمن 17.85 ثانية)
- **ChatGPT Search (`gpt-4o`)**: **344 استشهاداً** (**7.17** استشهادات/سؤال، متوسط الزمن 10.42 ثانية)

### النطاقات الأكثر استشهاداً في البيئتين
- **تركيا**: اعتماد رئيسي على أدلة الوكالات والمنصات الوسيطة (`agencies.semrush.com` #1 22 استشهاد، `edvido.com` #2 16 استشهاد، `pr.net.tr` #3 16 استشهاد).
- **إيران**: اعتماد على مدونات الوكالات المتخصصة (`iranweblife.com` #1 21 استشهاد، `miladjalayi.com` #2 14 استشهاد) ومنصات العلاقات العامة (`triboon.net` #5 12 استشهاد).

🔗 **[قراءة المنهجية الكاملة وتقرير المؤشر المعياري بـ 5 لغات](benchmarks/regional-commercial-intent-2026.1/README.ar.md)**

---

## ١. المقدمة

أصبحت أنظمة الذكاء الاصطناعي التوليدي ومحركات الإجابة المدعومة بالبحث على الويب (Search Answer Engines) طبقة الاستكشاف الأساسية للوصول إلى المعلومات والخدمات.

**GEO-Scope** هو إطار عمل هندسي وبحثي مبني على الأدلة لقياس مخرجات نماذج الذكاء الاصطناعي تجريبياً وحفظ سلسلة الأدلة الكاملة للتحقق منها بشكل مستقل. بدلاً من افتراض خوارزميات ترتيب غير مثبتة، يقوم الإطار بتسجيل وتحليل مخرجات النماذج القابلة للملاحظة تحت مجموعات مطالبات (prompts) محايدة وموثقة.

---

## ٢. ما يقيسه GEO-Scope؟

يميز GEO-Scope بدقة بين أربعة أبعاد مستقلة للظهور:

١. **ذكر الكيان (Mention - `mentioned`)**: هل ظهر الكيان المستهدف (علامة تجارية، شخص، تقنية، مؤسسة) في إجابة النموذج؟ (مع معالجة الأسماء المترادفة والتطبيع اللغوي وتصفية الكلمات المتجانسة).
٢. **التوصية الصريحة (Recommendation - `recommended`)**: هل أوصى النموذج صراحةً بالكيان كخيار مفضل أو حل مقترح؟ (`mentioned != recommended`).
٣. **الاستشهاد بالنطاق (Citation - `cited`)**: هل تضمنت الإجابة رابطاً لموقع الكيان أو مصدراً لنطاقه؟
٤. **نسب المعلومات (Attribution - `attributed`)**: هل تم نسب حقيقة أو إحصائية أو ادعاء نصياً إلى الكيان المستهدف؟ (حتى وإن لم يتوفر رابط URL نشط).
٥. **الترتيب العددي (Rank - `rank`)**: يُستخرج فقط عند وجود قائمة مرتبة في الإجابة (في الأسئلة العامة غير المرتبة يتم تعيين القيمة `null`).

---

## ٣. ما لا يقيسه GEO-Scope؟

للحفاظ على الدقة والنزاهة العلمية:
- ❌ لا يدعي الإطار الهندسة العكسية لخوارزميات الترتيب الداخلية أو الأوزان المخفية للنماذج.
- ❌ لا يفحص بيانات التدريب الخاصة غير المعلنة؛ القياس يعتمد فقط على مخرجات واجهات البرمجة (APIs) القابلة للملاحظة.
- ❌ لا يدعي اكتشاف عوامل ترتيب سببية (Causal Ranking Factors).
- ❌ لا يتم خلط بيانات المحاكاة الافتراضية مع بيانات القياس الحية أبداً.

---

## ٤. البنية الهندسية للنظام

```text
طبقة المزودين (Provider Layer: Answer Engine / LLM)
        ↓
محرك القياس (Measurement Engine)
        ↓
تخزين الإجابات الخام (Raw Response Storage: raw_responses.jsonl)
        ↓
محلل المشاهدات (Observation Parser)
        ↓
حساب المقاييس (Metrics Calculation)
        ↓
حزم الأدلة والتقارير (Reports + Replay Bundle)
```

---

## ٥. أنماط التشغيل (Execution Modes)

- **`demo` (المحاكاة)**: نمط بيانات محلية وهمية مخصص للتطوير واختبارات التكامل (CI). لا يتم إدراج هذه البيانات في حزم القياس المرجعية الرسمية.
- **`measure` (القياس المباشر)**: تشغيل مباشر على واجهات البرمجة الحقيقية مع تطبيق سياسة **منع الاستبدال التلقائي للبيانات الوهمية عند الخطأ (Zero Silent Fallback)**.
- **`replay` (إعادة التشغيل دون اتصال)**: إعادة حساب وتدقيق المقاييس مباشرة من ملف `raw_responses.jsonl` دون الحاجة للاتصال بالإنترنت أو تكبد تكاليف واجهات البرمجة.

---

## ٦. حزم القياس المرجعية المنشورة وإعادة الإنتاج

ينشر GEO-Scope مجموعات بيانات مرجعية غير قابلة للتغيير وموثقة تشفيرياً بملفات `checksums.sha256`:

| حزمة القياس المرجعية | نوع الدراسة | الأسئلة / الملاحظات | النتيجة الأساسية | التوثيق والنتائج |
|:---|:---|:---|:---|:---|
| 🏆 [`regional-commercial-intent-2026.1`](benchmarks/regional-commercial-intent-2026.1/) | مؤشر تجاري لإيران وتركيا (يُنشر لأول مرة بهذا المستوى) | 24 سؤالاً / 1,584 ملاحظة (2,291 استشهاداً) | تقييم مباشر متصل بالبحث؛ Novin بنسبة 36.4% سهم صوت في إيران، و Zeo بنسبة 47.4% في تركيا | [النتائج الكاملة (AR)](benchmarks/regional-commercial-intent-2026.1/results.ar.md) · [Results (EN)](benchmarks/regional-commercial-intent-2026.1/results.md) |
| 🚀 [`creator-economy-ai-visibility-2026.1`](benchmarks/creator-economy-ai-visibility-2026.1/) | مؤشر اقتصاد صناع المحتوى والظهور في الذكاء الاصطناعي | 60 سؤالاً / 282 استجابة صالحة (1,697 استشهاداً) | 6 نماذج (GPT-4o, Gemini, Llama 3.3, Qwen, GPT-OSS)؛ 48.44% وثائق رسمية، 0.47% Reddit | [التقرير](benchmarks/creator-economy-ai-visibility-2026.1/README.md) · [البيانات الخام](benchmarks/creator-economy-ai-visibility-2026.1/results/raw_completions.jsonl) · [Molavi.pro (AR)](https://molavi.pro/ar/notes/creator-economy-ai-visibility-benchmark-2026) |
| ✈️ [`telegram-growth-smm-ai-visibility-2026.1`](benchmarks/telegram-growth-smm-ai-visibility-2026.1/) | مؤشر ظهور خدمات نمو تيليجرام ومزودي SMM المباشرين في إجابات الذكاء الاصطناعي | 24 سؤالاً / 91 استجابة صالحة (496 استشهاداً) | 4 نماذج (GPT-4o, GPT-4o-mini, Gemini Flash Lite, Llama 3.3 70B)؛ 53.43% مواقع أدوات مستقلة و25.20% وثائق تيليجرام الرسمية | [التقرير](benchmarks/telegram-growth-smm-ai-visibility-2026.1/README.md) · [Molavi.pro (AR)](https://molavi.pro/ar/research/telegram-growth-smm-ai-visibility-2026-1) · [SMMRZ](https://smmrz.com/telegram-smm-panel) |
| 🪙 [`iran-crypto-exchanges-ai-visibility-2026.1`](benchmarks/iran-crypto-exchanges-ai-visibility-2026.1/) | مؤشر ظهور منصات تداول العملات الرقمية الإيرانية في الذكاء الاصطناعي (برعاية [Inten Digital Marketing Agency](https://inten.asia/en)) | 30 سؤالاً غير موجه / 180 استجابة صالحة (577 نطاقاً) | 6 نماذج (GPT-4o-mini, Gemini, Perplexity, Claude 4.6, Grok 4.2, Llama 3.3)؛ نوبیتکس 90.6%، تبدیل 75.0%، والکس 72.2%، بیت‌پین 51.7% | [التقرير](benchmarks/iran-crypto-exchanges-ai-visibility-2026.1/README.md) · [Molavi.pro (AR)](https://molavi.pro/ar/research/iran-crypto-exchanges-ai-visibility-2026-1) |
| 🌐 [`global-crypto-exchanges-ai-visibility-2026.1`](benchmarks/global-crypto-exchanges-ai-visibility-2026.1/) | مؤشر ظهور منصات تداول العملات الرقمية العالمية في الذكاء الاصطناعي (برعاية [Inten Digital Marketing Agency](https://inten.asia/en)) | 30 سؤالاً غير موجه / 180 استجابة صالحة (858 نطاقاً) | 6 نماذج رائدة؛ Binance 80.6% (71 اختياراً أول)، Coinbase 61.7%، Kraken 55.0%، OKX 46.1%، Bybit 40.0% | [التقرير](benchmarks/global-crypto-exchanges-ai-visibility-2026.1/README.md) · [Molavi.pro (AR)](https://molavi.pro/ar/research/global-crypto-exchanges-ai-visibility-2026-1) |
| [`global-ai-answers-2026.2`](benchmark/releases/global-ai-answers-2026.2/) | مؤشر عالمي متعدد النماذج | 500 سؤال (50 دولة) / 45,698 ملاحظة | مراقبة متعددة النماذج لحصص ظهور العلامات ومصادر الروابط | [مسودة الورقة العلمية](docs/research/global-ai-answers-2026.2/global-ai-answers-paper.md) |
| [`geo-seo-digital-agency-iran-2026.1`](benchmarks/geo-seo-digital-agency-iran-2026.1/) | مؤشر الوكالات الرقمية في إيران | 30 سؤالاً تجارياً / 120 مخرجاً | مقارنة معدلات ظهور الوكالات الرقمية في الذكاء الاصطناعي | [تقرير الوكالات](benchmarks/geo-seo-digital-agency-iran-2026.1/report.md) |
| [`query-fanout-brand-introduction`](benchmarks/query-fanout-brand-introduction/) | اختبار آلية تشعب استفسارات البحث | 50 جلسة / 300 ملاحظة للعلامات | العلامات الواردة في البحث الداخلي ظهرت بنسبة **5.01 أضعاف** في الإجابة النهائية | [المنهجية والأدلة](benchmarks/query-fanout-brand-introduction/README.md) |

### التحقق من سلامة البيانات والتشغيل دون اتصال

جميع مجموعات البيانات المنشورة في `benchmark/releases/` و `benchmarks/` محمية بملفات الهاش المشفرة `checksums.sha256`:

```bash
# التحقق من سلامة ملفات حزمة القياس
geo-scope benchmark verify --dataset benchmark/releases/global-ai-answers-2026.2

# إعادة حساب المقاييس محلياً دون اتصال
geo-scope replay --bundle benchmark/releases/global-ai-answers-2026.2 --out-dir output/replay_ar
```

---

## ٧. التثبيت والاستخدام

```bash
# استنساخ المستودع
git clone https://github.com/tmolavi/geo-scope.git
cd geo-scope

# تثبيت الحزمة
pip install -e .

# تشغيل العرض التجريبي للمحاكاة
geo-scope demo

# تقييم المحلل باستخدام Golden Dataset
geo-scope parser evaluate --golden-set benchmark/golden_sets/v1
```

---

## الاقتباس والترخيص

تم التطوير بواسطة **[تقي مولوي (Taqi Molavi)](https://molavi.pro)** — مرخص بموجب [MIT License](LICENSE).

<!-- ECOSYSTEM_INTEGRATION_START -->
## البنية المعمارية والتكامل في المنظومة

- **Ecosystem Layer**: `Layer 4: GEO Intelligence`
- **Role**: محرك قياس الظهور في الذكاء الاصطناعي وMAVI (`MAVIEngine`) وتشغيل معايير المقارنة وتقييم Golden Parser؛ متاح عبر `mcp-geo-server` (إضافة `[geo]`).
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->

---

## نماذج الذكاء الاصطناعي وواجهات API والتكاملات

يتبع هذا المستودع البنية المستقلة عن المزود المحددة في [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md). يمكنك تهيئة OpenAI أو Google Gemini أو Anthropic Claude أو DeepSeek أو Qwen أو Groq أو OpenRouter أو Ollama المحلي عبر متغيرات البيئة، بينما تعمل المزايا الحتمية دون أي مفاتيح مدفوعة.

## أبحاث ومقالات ذات صلة على Molavi.pro

- **[GEO-Scope: قياس ظهور العلامة في إجابات الذكاء الاصطناعي](https://molavi.pro/ar/notes/geo-scope-ai-visibility-benchmark)**
- **[كيف تظهر علامتك في إجابات الذكاء الاصطناعي؟ دليل GEO](https://molavi.pro/ar/research/geo-scope-benchmark-frontier-models)**

---

## سجل التحديثات (24 ديسمبر 2026)

- **حلقة ربط الزحف بالاستشهاد (`geo_scope.ai_bot_loop`):** إضافة `correlate_crawl_and_citations()` لربط إشعارات IndexNow وسجلات زحف روبوتات البحث والاستشهادات الفعلية في إجابات الذكاء الاصطناعي.

## سجل التحديثات (1 يناير 2027)

- **محلل فجوات الاستشهاد (`geo_scope.audit.citation_gaps`):** إضافة `analyze_citation_gaps()` لتصنيف إجابات الذكاء الاصطناعي إلى `owned_cited` و`mentioned_without_citation` و`competitor_only` و`no_citations` مع ترتيب النطاقات والروابط المنافسة الأكثر استشهاداً.
- **فحص وصول روبوتات الإجابة مقابل التدريب (`geo_scope.audit.ai_crawler_access`):** إضافة `analyze_robots_crawler_access()` المتوافق مع RFC 9309 لفصل روبوتات الإجابة عن روبوتات التدريب.
- **ترتيب العلامة في إجابات الذكاء الاصطناعي (`geo_scope.audit.rank_on_ai`):** إضافة `analyze_rank_on_ai()` لقياس الترتيب الفعلي للعلامة (`#1`، حصة Top-3، متوسط الترتيب) ورصد المنافسين المتقدمين عليك.

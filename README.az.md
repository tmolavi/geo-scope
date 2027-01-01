<div align="center">

# ⟠ GEO-Scope

### Empirik Süni İntellekt Cavab Görünmə Ölçmə Çərçivəsi (AI Answer Visibility)

**Generativ süni intellekt sistemlərində obyektlərin (Entity) qeyd olunması, tövsiyə edilməsi, istinad verilməsi və mənsubiyyətini empirik olaraq ölçən və sübut zəncirini qoruyan açıq mənbəli çərçivə.**

[![English](https://img.shields.io/badge/Language-English-blue)](README.md)
[![فارسی](https://img.shields.io/badge/فارسی-README.fa.md-green)](README.fa.md)
[![Türkçe](https://img.shields.io/badge/T%C3%BCrk%C3%A7e-README.tr.md-red)](README.tr.md)
[![Azərbaycan](https://img.shields.io/badge/Az%C9%99rbaycan-README.az.md-orange)](#)
[![العربية](https://img.shields.io/badge/%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9-README.ar.md-teal)](README.ar.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Research Paper](https://img.shields.io/badge/Research-Paper-purple)](docs/research/global-ai-answers-2026.2/global-ai-answers-paper.md)
[![Golden Parser](https://img.shields.io/badge/Golden%20Parser-v1%20Verified-blueviolet)](benchmark/golden_sets/v1/)

[🏆 Mühüm Bençmark (İran və Türkiyə)](#-mühüm-bençmark-kommersiya-süni-i̇ntellekt-görünməsi--i̇ran-və-türkiyə-20261) • [Giriş](#1-giriş) • [Ölçülən Sahələr](#2-geo-scope-nəyi-ölçür) • [Qeyri-empirik Sahələr](#3-geo-scope-nəyi-ölçmür) • [Memarlıq](#4-sistem-memarlığı) • [İcra Rejimləri](#5-icra-rejimləri-execution-modes) • [Təkrar İstehsal](#6-təkrar-istehsal-və-yoxlama) • [Tez Başlama](#7-quraşdırma-və-istifadə)

</div>

---

## 🏆 Mühüm Bençmark: Kommersiya Süni İntellekt Görünməsi — İran və Türkiyə (2026.1)

> [!IMPORTANT]
> ### 🚀 Regional Axtarışda Bu Miqyas və Dəqiqlikdə İLK DƏFƏ Dərc Olunub
> Bu tədqiqat, **İran (`fa-IR`)** və **Türkiyə (`tr-TR`)** rəqəmsal axtarış bazarlarında generativ süni intellekt cavab sistemlərində kommersiya brend görünməsini (Commercial AI Visibility), birbaşa tövsiyə dərəcələrini və internet istinadlarını qiymətləndirən **ilk müstəqil və hərtərəfli empirik bençmarkdır**.
> Bütün 144 müşahidə, **100% canlı internet axtarışı ilə dəstəklənən (Search Grounding)**, **süni verilənlərdən tamamilə uzaq** və **kriptoqrafik olaraq yoxlanıla bilən (SHA-256)** şəkildə qeydə alınmışdır.

<div align="center">

**[Bençmark Verilənlərini İncələyin](benchmarks/regional-commercial-intent-2026.1/)** • **[Tam Nəticələr Hesabatı (Azərbaycan)](benchmarks/regional-commercial-intent-2026.1/results.az.md)** • **[Full Results (English)](benchmarks/regional-commercial-intent-2026.1/results.md)** • **[نتایج کامل (فارسی)](benchmarks/regional-commercial-intent-2026.1/results.fa.md)** • **[Sonuç Raporu (Türkçe)](benchmarks/regional-commercial-intent-2026.1/results.tr.md)** • **[النتائج الكاملة (العربية)](benchmarks/regional-commercial-intent-2026.1/results.ar.md)**

</div>

### Əsas Göstəricilər Xülasəsi

| Göstərici | Ölçülən Qiymət | Empirik Doğrulama Qeydi |
| :--- | :--- | :--- |
| **Canlı Cavablar** | **144 / 144** (100.0%) | 24 neytral alıcı sorğusu $\times$ 3 süni intellekt mühərriki $\times$ 2 təkrar |
| **Obyekt Müşahidələri** | **1.584 müşahidə** | 11 hədəf agentlik kontekst üzrə incələndi |
| **Təsdiqlənmiş İstinadlar** | **2.291 URL** | Sıfır halüsinasiya; 100% real vaxt internet mənbələri |
| **Xəta Dərəcəsi** | **0.0% (0 xəta)** | Bütün mühərriklərdə tam və kəsintisiz icra |
| **Ümumi Xərc** | **$2.16 USD** | 10 dollarlıq pilot büdcə limitindən xeyli aşağı |
| **Qiymətləndirilən Mühərriklər** | **ChatGPT Search, Gemini Grounding, Perplexity Sonar** | Axtarış modelləri: `gpt-4o`, `gemini-2.5-flash`, `sonar-pro` |

### Bazar Sıralamaları və Səs Payı (Share of Voice)

#### 🇹🇷 Türkiyə (`tr-TR`) Kommersiya Bazarı — 72 Tamamlanmış Cavab
| Sıra | Agentlik / Brend | Qeyd Olunma | Qeyd Nisbəti (%) | 95% Vilson İnt. | Tövsiyə | İstinad | 1-ci Yer | Səs Payı (SOV) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 🥇 | **Zeo Agency** (`zeo`) | 18 | 25.00% | [16.44%, 36.09%] | 1 | 0 | 0 | **47.37%** |
| 🥈 | **Webtures** (`webtures`) | 17 | 23.61% | [15.30%, 34.60%] | 1 | 6 | 1 | **44.74%** |
| 🥉 | **Roas Digital** (`roas`) | 3 | 4.17% | [1.43%, 11.55%] | 0 | 0 | 0 | **7.89%** |
| 4 | **SEM Danışmanlık** (`semtr`) | 0 | 0.00% | [0.00%, 5.07%] | 0 | 0 | 0 | **0.00%** |
| 5 | **Stradiji** (`stradiji`) | 0 | 0.00% | [0.00%, 5.07%] | 0 | 0 | 0 | **0.00%** |
| 6 | **B2Press** (`b2press`) | 0 | 0.00% | [0.00%, 5.07%] | 0 | 0 | 0 | **0.00%** |

*Obyekt Dəqiqləşdirməsi Qeydi: Stradiji markası 0 kommersiya cavabında qeyd edilmişdir; ümumi türk sözü olan "strateji" ilə yaranan 60 yanlış uyğunluq GEO-Scope-un kontekst filtrləmə sistemi tərəfindən uğurla kənarlaşdırılmışdır.*

#### 🇮🇷 İran (`fa-IR`) Kommersiya Bazarı — 72 Tamamlanmış Cavab
| Sıra | Agentlik / Brend | Qeyd Olunma | Qeyd Nisbəti (%) | 95% Vilson İnt. | Tövsiyə | İstinad | 1-ci Yer | Səs Payı (SOV) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 🥇 | **Novin** (`novin`) | 12 | 16.67% | [9.80%, 26.91%] | 2 | 0 | 1 | **36.36%** |
| 🥈 | **Web24** (`web24`) | 11 | 15.28% | [8.75%, 25.32%] | 1 | 0 | 1 | **33.33%** |
| 🥉 | **Triboon** (`triboon`) | 7 | 9.72% | [4.79%, 18.74%] | 0 | 7 | 0 | **21.21%** |
| 4 | **Inten** (`inten`) | 3 | 4.17% | [1.43%, 11.55%] | 0 | 1 | 0 | **9.09%** |
| 5 | **Dimarketing** (`dimarketing`) | 0 | 0.00% | [0.00%, 5.07%] | 0 | 0 | 0 | **0.00%** |

### Axtarış Mühərriklərinin İstinad Sıxlığı
- **Perplexity Sonar (`sonar-pro`)**: **1.003 istinad** (**20.90** istinad/sorğu, 7.94 san ortalama müddət)
- **Google Gemini Grounding (`gemini-2.5-flash`)**: **944 istinad** (**19.67** istinad/sorğu, 17.85 san ortalama müddət)
- **ChatGPT Search (`gpt-4o`)**: **344 istinad** (**7.17** istinad/sorğu, 10.42 san ortalama müddət)

### Ən Çox İstinad Edilən Mənbələr
- **Türkiyə**: Agentlik kataloqları və müqayisə platformaları (`agencies.semrush.com` #1 22 istinad, `edvido.com` #2 16 istinad, `pr.net.tr` #3 16 istinad).
- **İran**: İxtisaslaşmış agentlik keysləri və mütəxəssis bloqları (`iranweblife.com` #1 21 istinad, `miladjalayi.com` #2 14 istinad, `triboon.net` #5 12 istinad).

🔗 **[5 Dildə Tam Metodologiya və Bençmark Hesabatını Oxuyun](benchmarks/regional-commercial-intent-2026.1/README.az.md)**

---

## 1. Giriş

Generativ süni intellekt sistemləri və internet axtarışı ilə dəstəklənən cavab mühərrikləri (Search Answer Engines) məlumat əldə etmək üçün əsas kəşf qatına çevrilməkdədir.

**GEO-Scope**, süni intellekt modellərinin sualları necə cavablandırdığını sübuta əsaslanan və müstəqil şəkildə yoxlanıla bilən metodologiya ilə ölçmək üçün hazırlanmış açıq mənbəli ölçmə çərçivəsidir. Təsdiqlənməmiş reytinq alqoritmləri iddia etmək əvəzinə, sənədləşdirilmiş və neytral sorğu dəstləri altındakı müşahidə olunan model nəticələrini qeyd edir və təhlil edir.

---

## 2. GEO-Scope Nəyi Ölçür?

GEO-Scope görünmənin dörd müstəqil ölçüsünü bir-birindən dəqiq ayırır:

1. **Obyektin Qeyd Olunması (Mention - `mentioned`)**: Hədəf obyekt (brend, şəxs, texnologiya, təşkilat) cavabda qeyd edilibmi? (Omonim filtrləmə və çoxdilli normalizasiya daxil olmaqla).
2. **Açıq Tövsiyə (Recommendation - `recommended`)**: Model obyekti açıq şəkildə tövsiyə olunan və ya ən yaxşı seçim kimi təqdim etdimi? (`mentioned != recommended`).
3. **Domen İstinadı (Citation - `cited`)**: Model cavabında hədəf obyektə aid veb sayt linki və ya mənbə URL-i yer aldımı?
4. **Mətn Mənsubiyyəti (Attribution - `attributed`)**: Hər hansı bir məlumat və ya fakt mətndə birbaşa hədəf obyektə aid edildimi? (URL linki olmasa belə).
5. **Sıra Pozisiyası (Rank - `rank`)**: Yalnız cavabda nömrələnmiş sıra siyahısı olduqda ədədi sıra kimi çıxarılır (ümumi məlumat sorğularında `null` təyin edilir).

---

## 3. GEO-Scope Nəyi Ölçmür?

Elmi sərhədləri qorumaq məqsədilə:
- ❌ Modellərin daxili reytinq alqoritmləri və ya gizli çəkiləri tərs mühəndisliklə araşdırılmır.
- ❌ Modellərin gizli təlim məlumatları təhlil edilmir; yalnız müşahidə edilə bilən API çıxışları ölçülür.
- ❌ Səbəb-nəticə reytinq amilləri (Causal Ranking Factors) iddia edilmir.
- ❌ Simulyasiya məlumatları ilə canlı ölçmə məlumatları heç vaxt qarışdırılmır.

---

## 4. Sistem Memarlığı

```text
Təchizatçı Qatı (Provider Layer: Answer Engine / LLM)
        ↓
Ölçmə Mühərriki (Measurement Engine)
        ↓
Xam Cavabların Saxlanması (Raw Response Storage: raw_responses.jsonl)
        ↓
Müşahidə Analizatoru (Observation Parser)
        ↓
Metriklərin Hesablanması (Metrics Calculation)
        ↓
Sübut Paketləri və Hesabatlar (Reports + Replay Bundle)
```

---

## 5. İcra Rejimləri (Execution Modes)

- **`demo` (Simulyasiya)**: İnkişaf, test və CI yoxlaması üçün yerəl sintetik məlumat rejimi. Rəsmi bençmarklara daxil edilmir.
- **`measure` (Canlı Ölçmə)**: Həqiqi API-lar üzərində işləyən və xəta zamanı saxta məlumat əvəzləməsi etməyən (**Zero Silent Fallback**) canlı ölçmə rejimi.
- **`replay` (Oflayn Təkrar İstehsal)**: Saxlanılan `raw_responses.jsonl` faylından şəbəkə çağırışı etmədən metrikləri yenidən hesablayan audit rejimi.

---

## 6. Dərc Olunmuş Bençmark Buraxılışları və Təkrar İstehsal

GEO-Scope, elmi resenziyaya hazır və `checksums.sha256` ilə kriptoqrafik olaraq təsdiqlənmiş müstəqil məlumat dəstləri dərc edir:

| Bençmark Buraxılışı | Tədqiqat Növü | Sorğu / Müşahidə Sayı | Əsas Nəticə | Sənədlər və Hesabat |
|:---|:---|:---|:---|:---|
| 🏆 [`regional-commercial-intent-2026.1`](benchmarks/regional-commercial-intent-2026.1/) | İran və Türkiyə Regional Kommersiya Bençmarkı (İlk Dəfə Bu Miqyasda) | 24 sorğu / 1.584 müşahidə (2.291 istinad) | Canlı axtarış sistemlərinin ölçülməsi; Zeo 47.4% səs payı (TR), Novin 36.4% səs payı (IR) | [Tam Nəticələr (AZ)](benchmarks/regional-commercial-intent-2026.1/results.az.md) · [Results (EN)](benchmarks/regional-commercial-intent-2026.1/results.md) |
| 🚀 [`creator-economy-ai-visibility-2026.1`](benchmarks/creator-economy-ai-visibility-2026.1/) | Yaradıcı İqtisadiyyat və Sosial Media AI Görünmə Bençmarkı | 60 sorğu / 282 etibarlı müşahidə (1.697 istinad) | 6 model (GPT-4o, Gemini, Llama 3.3, Qwen, GPT-OSS); 48.44% rəsmi sənəd, 0.47% Reddit | [Hesabat](benchmarks/creator-economy-ai-visibility-2026.1/README.md) · [Xam Data](benchmarks/creator-economy-ai-visibility-2026.1/results/raw_completions.jsonl) · [Molavi.pro (AZ)](https://molavi.pro/az/notes/creator-economy-ai-visibility-benchmark-2026) |
| ✈️ [`telegram-growth-smm-ai-visibility-2026.1`](benchmarks/telegram-growth-smm-ai-visibility-2026.1/) | Telegram Böyümə və Birbaşa SMM Provayderləri AI Görünmə Bençmarkı | 24 sorğu / 91 etibarlı müşahidə (496 istinad) | 4 model (GPT-4o, GPT-4o-mini, Gemini Flash Lite, Llama 3.3 70B); 53.43% müstəqil alətlər, 25.20% rəsmi Telegram sənədləri | [Hesabat](benchmarks/telegram-growth-smm-ai-visibility-2026.1/README.md) · [Molavi.pro (AZ)](https://molavi.pro/az/research/telegram-growth-smm-ai-visibility-2026-1) · [SMMRZ](https://smmrz.com/telegram-smm-panel) |
| 🪙 [`iran-crypto-exchanges-ai-visibility-2026.1`](benchmarks/iran-crypto-exchanges-ai-visibility-2026.1/) | İran Kriptovalyuta Birjaları AI Görünmə Bençmarkı (Sponsor: [Inten Digital Marketing Agency](https://inten.asia/en)) | 30 brendsiz fars sorğusu / 180 etibarlı cavab (577 domen) | 6 model (GPT-4o-mini, Gemini, Perplexity, Claude 4.6, Grok 4.2, Llama 3.3); Nobitex 90.6%, Tabdeal 75.0%, Wallex 72.2%, Bitpin 51.7% | [Hesabat](benchmarks/iran-crypto-exchanges-ai-visibility-2026.1/README.md) · [Molavi.pro (AZ)](https://molavi.pro/az/research/iran-crypto-exchanges-ai-visibility-2026-1) |
| 🌐 [`global-crypto-exchanges-ai-visibility-2026.1`](benchmarks/global-crypto-exchanges-ai-visibility-2026.1/) | Qlobal Kriptovalyuta Birjaları AI Görünmə Bençmarkı (Sponsor: [Inten Digital Marketing Agency](https://inten.asia/en)) | 30 brendsiz ingilis sorğusu / 180 etibarlı cavab (858 domen) | 6 model; Binance 80.6% (71 ilk seçim), Coinbase 61.7%, Kraken 55.0%, OKX 46.1%, Bybit 40.0% | [Hesabat](benchmarks/global-crypto-exchanges-ai-visibility-2026.1/README.md) · [Molavi.pro (AZ)](https://molavi.pro/az/research/global-crypto-exchanges-ai-visibility-2026-1) |
| [`global-ai-answers-2026.2`](benchmark/releases/global-ai-answers-2026.2/) | Qlobal Çoxmodelli Bençmark | 500 sorğu (50 ölkə) / 45.698 müşahidə | Çoxmodelli brend anılma və istinad paylanması | [Məqalə Qaralaması](docs/research/global-ai-answers-2026.2/global-ai-answers-paper.md) |
| [`geo-seo-digital-agency-iran-2026.1`](benchmarks/geo-seo-digital-agency-iran-2026.1/) | İran Rəqəmsal Agentlik Bençmarkı | 30 kommersiya sorğusu / 120 nəticə | Rəqəmsal agentliklərin AI görünmə dərəcələri | [Agentlik Hesabatı](benchmarks/geo-seo-digital-agency-iran-2026.1/report.md) |
| [`query-fanout-brand-introduction`](benchmarks/query-fanout-brand-introduction/) | Axtarış Mexanizmi Təkrar Yoxlama Testi | 50 seans / 300 brend müşahidəsi | Daxili axtarışda qeyd olunan brendlər yekun cavabda **5.01 dəfə** daha çox yer aldı | [Metodologiya və Sübutlar](benchmarks/query-fanout-brand-introduction/README.md) |

### Məlumat Dəstinin Bütövlüyünü Yoxlamaq və Oflayn İcra

`benchmark/releases/` və `benchmarks/` altındakı bütün məlumat dəstləri `checksums.sha256` kriptoqrafik xülasələri ilə qorunur:

```bash
# Məlumat dəstinin bütövlüyünü yoxlamaq
geo-scope benchmark verify --dataset benchmark/releases/global-ai-answers-2026.2

# Oflayn təkrar istehsal (Replay)
geo-scope replay --bundle benchmark/releases/global-ai-answers-2026.2 --out-dir output/replay_az
```

---

## 7. Quraşdırma və İstifadə

```bash
# Repozitoriyanı klonlayın
git clone https://github.com/tmolavi/geo-scope.git
cd geo-scope

# Paketi inkişaf rejimində quraşdırın
pip install -e .

# Simulyasiya demosunu başladın
geo-scope demo

# Golden Parser testini başladın
geo-scope parser evaluate --golden-set benchmark/golden_sets/v1
```

---

## Müəllif və Lisenziya

Müəllif: **[Taqi Molavi](https://molavi.pro)** — [MIT License](LICENSE) altında lisenziyalaşdırılmışdır.

<!-- ECOSYSTEM_INTEGRATION_START -->
## Memarlıq və Ekosistem İnteqrasiyası

- **Ecosystem Layer**: `Layer 4: GEO Intelligence`
- **Role**: Süni intellekt görünürlüyü və MAVI ölçmə mühərriki (`MAVIEngine`), çox-provayderli bençmark və Golden Parser qiymətləndirməsi; `mcp-geo-server` (`[geo]`) vasitəsilə təqdim olunur.
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->

---

## Süni İntellekt Modelləri, API-lər və İnteqrasiyalar

Bu repozitoriya [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md) sənədindəki provayderdən asılı olmayan standartı izləyir. OpenAI, Google Gemini, Anthropic Claude, DeepSeek, Qwen, Groq, OpenRouter və ya lokal Ollama mühit dəyişənləri ilə tənzimlənə bilər; deterministik funksiyalar ödənişli API açarı olmadan işləyir.

## Əlaqəli Tədqiqatlar və Məqalələr (Molavi.pro)

- **[GEO-Scope: süni intellekt cavablarında brend görünməsi](https://molavi.pro/az/notes/geo-scope-ai-visibility-benchmark)**
- **[Süni intellekt cavablarında necə görünmək olar? GEO](https://molavi.pro/az/research/geo-scope-benchmark-frontier-models)**

---

## Yenilənmə Qeydləri (24 Dekabr 2026)

- **AI Bot Tarama-İstinad Dövrəsi (`geo_scope.ai_bot_loop`):** IndexNow göndərişlərini, AI axtarış botu taramalarını və müşahidə olunan AI istinadlarını əlaqələndirən `correlate_crawl_and_citations()` əlavə edildi.

## Yenilənmə Qeydləri (1 Yanvar 2027)

- **İstinad Boşluğu Analizatoru (`geo_scope.audit.citation_gaps`):** Süni intellekt cavablarını `owned_cited`, `mentioned_without_citation`, `competitor_only` və `no_citations` kimi təsnif edən və rəqib domenləri/URL-ləri sıralayan `analyze_citation_gaps()` əlavə edildi.
- **AI Cavab vs. Təlim Botu Girişi (`geo_scope.audit.ai_crawler_access`):** RFC 9309 əsaslı `analyze_robots_crawler_access()` cavab botlarını təlim botlarından ayrı yoxlayır.
- **AI Cavablarında Brend Sıralaması (`geo_scope.audit.rank_on_ai`):** AI tövsiyə sırasını (`#1`, Top-3 payı, orta sıra) və öndə olan rəqibləri hesablayan `analyze_rank_on_ai()` əlavə edildi.

# The AI Jobs Debate: Perception vs Reality

**Bridging Public Sentiment and Labor Market Demand Through NLP and Hiring Data Analysis**

*APANPS5205: Applied Machine Learning II : Columbia University, April 2026*

****Live dashboard:** https://your-app-name.streamlit.app****

---

## Overview

AI is simultaneously blamed for eliminating jobs and credited with creating them. This project places public online discourse directly alongside real labor market evidence to test whether these narratives reflect reality.

We analyze **9,215 Reddit posts** and **38,126 comments** across 9 subreddits alongside a **7-year daily dataset of AI-related job postings** across 9 countries from Indeed's Hiring Lab, applying a 5-stage NLP pipeline and time-series correlation analysis.

**Central finding:** Public perception does not align with labor market reality — and the direction of the mismatch is community-specific. As US AI hiring share surged to over double its pre-pandemic baseline since mid-2023, aggregate Reddit sentiment quietly drifted downward. Tech practitioners grow more anxious as AI embeds itself in job requirements (5-week lag). Economists respond with optimism to the same signal (6-week lag).

---

## Key Results

| Finding | Community | r | Lag | Signal |
|---------|-----------|---|-----|--------|
| Baseline | All subreddits (posts) | -0.311 | 0 weeks | Rising AI hiring → lower aggregate sentiment |
| Tech fear | r/artificial, r/ML, r/datascience, r/technology | -0.304 | 5 weeks | Practitioners feel displaced threat with delay |
| Econ opportunity | r/Economics | +0.416 | 6 weeks | Economists read same signal as productivity growth |
| Central contrast | Tech vs Economics | Opposite signs | 5 vs 6 weeks | Same data, opposite conclusions |

---

## Repository Structure

```
├── data/
│   ├── reddit_posts_clean.csv              # 9,215 posts (NLP-ready, for notebooks)
│   ├── reddit_comments_clean.csv           # 38,126 comments (NLP-ready, for notebooks)
│   ├── reddit_daily_sentiment_all.csv      # Daily VADER scores by subreddit (dashboard)
│   ├── indeed_daily_2025.csv               # Indeed US daily AI hiring share 2025 (dashboard)
│   ├── indeedAI_clean.csv                  # AI hiring share, 9 countries, 2019–2026
│   └── TotalIndeed_clean.csv               # Job posting index, Feb 2020–2026
│
├── notebooks/
│   ├── 01_reddit_analysis.ipynb            # Full NLP pipeline: VADER, TF-IDF, LDA
│   ├── 02_indeed_analysis.ipynb            # Indeed time-series: 5 macro episodes, country analysis
│   └── 03_combined_analysis.ipynb          # Cross-dataset correlation + lag sweep
│
├── charts/
│   ├── reddit/
│   │   ├── 01_wordfreq_combined.png        # Used by dashboard (tab 4)
│   │   ├── 02_wordfreq_posts.png
│   │   ├── 03_wordfreq_comments.png
│   │   ├── 04_bigrams_combined.png
│   │   ├── 05_bigrams_posts.png
│   │   ├── 06_bigrams_comments.png
│   │   ├── 07_trigrams_combined.png
│   │   ├── 08_trigrams_posts.png
│   │   ├── 09_trigrams_comments.png
│   │   ├── wordclouds_sentiment_subsets.png # Used by dashboard (tab 5)
│   │   └── lda_topics.png                   # Used by dashboard (tab 5)
│   ├── combined/
│   │   ├── 01_baseline_scatter.png          # README reference
│   │   ├── 02_tech_lag5_scatter.png
│   │   ├── 03_economics_lag6_scatter.png
│   │   └── 04_fear_vs_opportunity.png
│   └── indeed/
│       ├── 01_us_dual_axis.png              # README reference
│       ├── 02_global_dual_axis.png
│       ├── 03_all_countries_dual_axis.png
│       ├── 04_correlation_by_country.png
│       ├── 05_us_normalized_comparison.png
│       ├── 06_global_normalized.png
│       └── 07_country_scatter.png
│
├── dashboard.py                             # Streamlit interactive dashboard
├── requirements.txt
└── README.md
```

---

## Data Sources

### Reddit (Arctic Shift API)
- **Keywords:** `ai jobs`, `ai hiring`, `automation jobs`, `ai layoffs`, `job market`, `ai employment`, `ai replacing jobs`, `machine learning jobs`
- **Subreddits:** r/artificial, r/careerguidance, r/cscareerquestions, r/datascience, r/Economics, r/Futurology, r/jobs, r/MachineLearning, r/technology
- **Sampling:** 100 posts per subreddit per month; comments from top 30 most-discussed posts (top 10 by upvotes + top 10 by length, max 20 per post)
- **Period:** Full calendar year 2025

### Indeed Hiring Lab
- **AI Hiring Share:** Daily % of job postings mentioning AI as a required skill, 9 countries, Jan 2019–Jan 2026
- **Total Job Posting Index:** Daily index relative to Feb 2020 = 100, same 9 countries
- **Countries:** Australia, Canada, France, Germany, Ireland, Italy, Netherlands, United Kingdom, United States

---

## Analytical Pipeline

```
Reddit Raw Text
      │
      ▼
1. Preprocessing        NLTK tokenization + lemmatization
                        V2 tokens (query keywords retained)
                        V3 tokens (query keywords removed)
                        spaCy noun track → TF-IDF
                        spaCy noun+verb+adj track → LDA
      │
      ▼
2. Word Frequency        Unigrams, bigrams, trigrams
   & N-gram Analysis     Combined / posts / comments
                         V2 vs V3 side-by-side
      │
      ▼
3. VADER Sentiment       Compound score per document (-1 to +1)
                         Separate for posts and comments
                         Aggregated daily and weekly
      │
      ▼
4. TF-IDF & LDA          TF-IDF: noun-only, per sentiment subgroup
                         LDA: noun+verb+adj, k=5 topics
                         (coherence elbow via Gensim + KneeLocator)
                         4 subsets: Tech/Econ negative,
                         DataScience/Career positive,
                         Jobs positive, Jobs negative
      │
      ▼
5. Cross-Dataset         Weekly alignment with Indeed US data
   Correlation           53 weekly observations (2025)
   & Lag Analysis        Pearson r sweep: -8 to +8 weeks
                         Peak lag per community identified
```

---

## Indeed: 5 Macro Episodes (US, 2020–2026)

| Episode | Period | What Happened |
|---------|--------|---------------|
| COVID Crash | Early 2020 | Job postings fell to 66.4% of baseline. AI share more resilient at 80.8% |
| Post-COVID Boom | 2020–2022 | Both metrics recovered in tandem. AI hiring riding general market growth |
| Tech Hiring Freeze | Late 2022–Mid-2023 | AI specialists cut first. AI share fell harder than total postings |
| The Great Divergence | Mid-2023–Present | AI share surged to 228.8% of baseline. Total postings returned to ~100% |
| Structural Implication | Ongoing | Employers embedding AI into existing roles, not creating new ones |

---

## Reddit: 3 Community Sentiment Profiles

**Most Anxious — r/technology, r/Economics (posts)**
Lowest median sentiment, highest density of negative outliers. Negative AI discourse is embedded in broader economic anxiety: market speculation, institutional distrust, policy concerns. The "dot com bubble" framing shows pattern-matching from prior tech cycles, not naive panic.

**Most Optimistic — r/careerguidance, r/datascience**
Distributions skew strongly positive (r/careerguidance median ≈ 0.9). Data scientists who build AI tools view rising demand as skill validation. Both contain a silent minority of dense negative outliers — users experiencing acute career crises within otherwise optimistic communities.

**Most Polarized — r/jobs**
Widest IQR in the dataset. AI is simultaneously a resume-optimization tool and a cause of job market deterioration, reflecting the demographic diversity of recent graduates, mid-career professionals, and laid-off workers coexisting in the same community.

---

## LDA Topic Findings

| Subset | Top Terms | Key Insight |
|--------|-----------|-------------|
| Tech/Econ Negative | bubble, money, cost, rate / tech, business, chip, trade / government, tariff, trump | Negative AI discourse is economic and political anxiety, not primarily job replacement fear |
| DataScience/Career Positive | data, model, build, project, llm / degree, engineering, science / role, career, path | Active learning and career building; bullish on formal education |
| Jobs Positive | find, apply, position, interview, skill / pay, money, manager, offer | Positive sentiment around compensation and career progression |
| Jobs Negative | apply, month, role, try, interview / entry, experience, degree, resume / unemployment, rate | Entry-level experience paradox: roles requiring experience labeled as entry-level |

---

## Running the Dashboard

```bash
# Install dependencies
pip install -r requirements.txt

# Run from repo root — dashboard reads from data/ folder
streamlit run dashboard.py
```

Opens at `http://localhost:8501`. Loads in under 2 seconds as sentiment scores are pre-computed.

**requirements.txt**
```
pandas
numpy
streamlit
plotly
wordcloud
scikit-learn
```

---

## Running the Notebooks

Notebooks read directly from `data/`. Run in order:

```bash
jupyter notebook notebooks/01_reddit_analysis.ipynb
jupyter notebook notebooks/02_indeed_analysis.ipynb
jupyter notebook notebooks/03_combined_analysis.ipynb
```

Additional dependencies for the full NLP pipeline:
```bash
pip install nltk spacy scikit-learn gensim wordcloud kneed
python -m spacy download en_core_web_sm
python -c "import nltk; nltk.download('vader_lexicon'); nltk.download('stopwords'); nltk.download('punkt'); nltk.download('wordnet')"
```

---

## Known Limitations

1. **Keyword bias** — only exact-phrase matches captured; paraphrased discussions missed
2. **Random sampling** — 100 posts randomly sampled per subreddit per month
3. **Fallback bias** — r/Economics triggers a broad "ai" fallback; posts are less keyword-specific
4. **Top-30 comment bias** — 70% of posts receive no comment sampling
5. **Chronological bias** — first 60 comments fetched; late-thread opinions excluded
6. **Quality filter** — short and contrarian comments filtered out in favor of upvoted and long ones
7. **English-only** — Reddit is predominantly English; non-English labor markets absent
8. **Reddit demographics** — users skew younger and more technically literate than the general workforce
9. **2025 only** — no baseline year; cannot measure sentiment change vs prior periods
10. **Correlation causality** — r = -0.311 is weak and cannot be interpreted as causal

---

## Conclusions

The labor market data is unambiguous: AI hiring has structurally decoupled from overall hiring since mid-2023. Employers are embedding AI requirements into a contracting pool of job postings. The jobs are not disappearing — their requirements are changing.

Reddit captures three genuinely distinct responses to that same signal. Entry-level job seekers experience it as a closed door. Tech practitioners experience it as a displacement threat. Economists and data scientists experience it as an opportunity. The 5–6 week lag between labor market data and measurable Reddit sentiment reflects the processing time for hiring trends to percolate through commentary, news, and peer discussion into community mood.

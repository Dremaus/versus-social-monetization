# Plan Wdrożenia: Versus Social Monetization

## 1. Cel
Zbudować zautomatyzowany system generowania, publikowania i monetyzacji treści, osiągający **≥100 EUR/dzień** (≈700 EUR/tydzień) z reklam na:
- **4 kontach społecznościowych**: 2× YouTube, 1× LinkedIn, 1× Instagram (+ TikTok jako 5. kanał wsparcia)
- **1 stronie z quizami** (model iqnio.com: quizy osobowościowe i wiedzowe + AdSense)

## 2. Architektura docelowa
| Warstwa | Komponent | Technologia |
|---|---|---|
| Treść | Silnik generowania (tekst, grafika, wideo) | OpenAI API + Canva/Adobe API |
| Dystrybucja | Publikator wieloplatformowy (crosspost) | ecc/social-publisher, API platform |
| Strona | Quizy + AdSense | Next.js (React) + Tailwind, Vercel |
| Dane | Magazyn metryk | PostgreSQL |
| Dashboard | Tygodniowy raport wydajności | Streamlit/React + Chart.js |
| Automatyzacja | Cron (publikacja, dashboard, alerty) | GitHub Actions / Cloud Functions |
| Bezpieczeństwo treści | Moderacja AI | Azure AI Content Safety |

## 3. Fazy wdrożenia
### Faza 1: Fundament (tydzień 1–2)
- [ ] Utworzenie repozytorium i struktury projektu
- [ ] Założenie kont: Instagram, LinkedIn (szybka ścieżka), YouTube ×2 (długa ścieżka), TikTok (wsparcie)
- [ ] Konfiguracja strony z quizami (Next.js) + zgoda na AdSense
- [ ] Zdefiniowanie procesu treści: 1 tematy → 1 wideo → 5 wariantów na platformy

### Faza 2: Treść i publikacja (tydzień 3–6)
- [ ] Silnik generowania treści (LLM: scenariusze wideo, posty, opisy)
- [ ] Harmonogram publikacji: YouTube 3×/tydz., Instagram 5×/tydz., TikTok 7×/tydz., LinkedIn 3×/tydz.
- [ ] Crosspost automatyczny (ecc/social-publisher)
- [ ] Licznik quizów na stronie (5 quizów startowych, 2 nowy/tydz.)

### Faza 3: Monetyzacja (tydzień 7–10)
- [ ] Zgłoszenie do YouTube Partner Program (po osiągnięciu progów: 1000 subs + 4000 h lub 10 mln wyświetleń Shorts)
- [ ] Podłączenie AdSense na stronie z quizami
- [ ] Program Creator Rewards na TikToku (10k obserwujących + 100k wyświetleń)
- [ ] Test RPM: rozmieszczenie reklam, formaty, sezonowość (bufor 20–30% w grudniu)

### Faza 4: Skalowanie (tydzień 11+)
- [ ] Dashboard tygodniowy: KPI, trendy, alerty
- [ ] Automatyzacja alertów (spadek >20%, blokady, RPM < 80% średniej 4 tyg.)
- [ ] Programmatic SEO (pSEO) dla quizów
- [ ] Analiza rentowności per platforma → realokacja treści

## 4. Model przychodów (szacunki)
| Źródło | Wymagany wolumen | RPM szac. | Przychód/dzień |
|---|---|---|---|
| YouTube #1 | 20k wyświetleń/dzień | 5 EUR | 100 EUR |
| YouTube #2 (Shorts) | 100k wyświetleń/dzień | 0,5–1 EUR | 50–100 EUR |
| LinkedIn | 5k wyświetleń/dzień | 10 EUR (B2B) | 30–50 EUR (caveat: brak AdSense, newsletter/sponsoring) |
| Instagram | 20k zasięgu/dzień | 1–2 EUR | 20–40 EUR (Reels + partnerstwa) |
| TikTok | 30k wyświetleń/dzień | 0,2–0,5 EUR | 15–30 EUR (Creator Rewards) |
| Strona z quizami | 30k wyświetleń/dzień | 2–4 EUR | 60–120 EUR |

**Zalet z konsensusu Council**: 4 konta + 1 strona z buforem 20–30% na sezonowość i blokady. Suma szacowana: 100–300 EUR/dzień przy pełnym rozruchu.

## 5. Ryzyka i mitigacje
| Ryzyko | Prawdopodobieństwo | Mitigacja |
|---|---|---|
| Blokada kont AI-treści | Wysokie | Moderacja Azure Content Safety, treści oryginalne, dywersyfikacja platform |
| Sezonowość RPM (Q4 spadki) | Średnie | Bufor 20–30%, realokacja budżetu na Q1 |
| Zmiana zasad monetyzacji (np. YouTube od lutego 2027: podwojenie progów) | Wysokie | Wejście do YPP przed luty 2027; dywersyfikacja (quizy, sponsoring) |
| Zależność od algorytmów | Wysokie | pSEO quizów, lista mailingowa, crosspost |

## 6. Kolejne kroki
1. Implementacja modułów backend (patrz: `docs/DASHBOARD_SPEC.md`)
2. Prototyp dashboardu: `docs/dashboard_prototype.html`
3. Harmonogram zakładania kont: `HARMONOGRAM_MONETYZACJI.md`

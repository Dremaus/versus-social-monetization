# Specyfikacja: Tygodniowy Dashboard Wydajności

## Cel
Dashboard generowany **co tydzień** (poniedziałek 9:00), śledzący postęp celu **100 EUR/dzień (700 EUR/tydzień)**. Prototyp: `docs/dashboard_prototype.html` (dane przykładowe, sample).

## KPI karty
| KPI | Definicja | Cel/Bufor |
|---|---|---|
| Przychód (EUR/tydz.) | Suma przychodów ze wszystkich źródeł | 700 EUR (bufor 850) |
| Przychód/dzień | Średnia dzienna | 100 EUR (bufor 120) |
| Wyświetlenia | Suma wyświetleń all-platform | rosnąco tydzień do tygodnia |
| Średni RPM | Przychód/1000 wyświetleń | ≥3 EUR (quizy), ≥4 EUR (YouTube) |
| Subskrybenci | YT#1 + YT#2 + IG + TikTok | YPP: 1000 subs do 1.02.2027 |
| Status YPP | % drogi do progu (subs + 4000 h) | 100% przed 1.02.2027 |

## Wykresy
1. **Przychód vs cel** (liniowy, 8 tygodni): linia rzeczywista + linia celu 700 EUR/tydz.
8. **Rozkład przychodu per platforma** (słupkowy, aktualny tydzień).
9. **Wyświetlenia per platforma** (liniowy, 8 tyg.)
10. **RPM per platforma** (słupkowy z benchmarkiem)
11. **Subskrybenci vs próg YPP 1000** (liniowy z linią progu)

## Tabela szczegółów (per platforma, sortable)
Kolumny: platforma, wyświetlenia, RPM, przychód, subs, status, trend WoW (week-over-week).

## Alerty (automatyczne)
| Warunek | Akcja |
|---|---|---|
| RPM < 80% średniej 4 tyg. | Alert żółty w dashboardzie + email/Slack |
| Spadek wyświetleń > 20% WoW | Alert żółty + zalecenie realokacji treści |
| Spadek > 50% WoW | Alert czerwony: możliwa blokada algorytmu/konta |
| Przychód < 500 EUR/tydz. przez 2 tyg. | Alert czerwony: przegląd strategii |
| Subs < plan → deadline YPP 1.02.2027 | Alert: nacisk na YT#1 |

## Eksport i dostarczanie
- **PDF**: automatycznie generowany co poniedziałek (pdfkit/weasyprint)
- **CSV**: dane surowe (`data/weekly/metrics_YYYY-WW.csv`)
- **Dostarczanie**: email + Slack webhook
- **Archiwizacja**: tabela `weekly_reports` w PostgreSQL

## Źródła danych (integracje)
| Źródło | API | Metryki |
|---|---|---|
| YouTube | YouTube Analytics API | views, watch hours, RPM, subs |
| AdSense | AdSense Management API | przychód, RPM, CTR strony quizów |
| Instagram | Instagram Graph API | reach, engagement, followers |
| TikTok | Creator Rewards API (gdzie dostępne) | views, followers, rewards |
| LinkedIn | LinkedIn Insights (limit.) | impressions, engagement |
| PostgreSQL | wewn. baza | agregaty tygodniowe |
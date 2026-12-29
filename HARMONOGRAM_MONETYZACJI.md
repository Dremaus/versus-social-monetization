# Harmonogram Uruchomienia Kont (Zweryfikowany: 29.12.2026)

> Dane zweryfikowane względem aktualnych wymagań platform (YouTube, TikTok). Źródła: support.google.com, tiktok.com/creator-academy.

## Tabela 1: Wymagania monetyzacji platform

| Platforma | Prog monetyzacji | Czas oczekiwania | Uwagi |
|---|---|---|---|
| **YouTube (YPP)** | 1000 subskrybentów + 4000 h oglądania (12 mies.) **lub** 10 mln wyświetleń Shorts (90 dni) | 30 dni review | ⚠️ Od **1 lutego 2027** nowe zgłoszenia: podwojone progi (2000 subs + 8000 h lub 20 mln Shorts). Wejść do programu **przed lutym 2027**! |
| **TikTok (Creator Rewards)** | 10 000 obserwujących + 100 000 wyświetleń w 30 dni + wideo >1 min | Recenzja okresowa | Filmy powyżej 1 minuty kwalifikują się do nagród |
| **Instagram** | Brak RPM AdSense; monetyzacja: Reels bonus, sponsoring, afiliacja | Zależny od zasięgu | Meta nie wypłaca RPM jak YouTube; przychód z partnerstw i bonusów |
| **LinkedIn** | Brak AdSense; monetyzacja: sponsoring, newsletter, usługi | Zależny | B2B: wysokie RPM w sponsoringu (10+ EUR) przy niskim wolumenie |
| **Strona z quizami (AdSense)** | Zatwierdzenie strony, polityki treści, ruch organiczny | 1–4 tygodnie | RPM 2–4 EUR dla treści quizowych; sezonowe wahania |

## Tabela 2: Kolejność zakładania kont (tygodnie 1–10)

| Tydzień | Działanie | Platforma | Uzasadnienie |
|---|---|---|---|
| 1 | Założenie kont: Instagram, LinkedIn, YouTube #1, YouTube #2 (Shorts), TikTok | Wszystkie | Konto ≠ monetyzacja; karmienie algorytmu od dnia 1 |
| 1–2 | Publikacja: 1 post/dzień na IG/LI, 1 wideo/dzień YT#2 (Shorts), TikTok 1–2/dzień | Wszystkie | Budowa biblioteki treści w tle |
| 2 | Uruchomienie strony z quizami (5 quizów startowych) + aplikacja AdSense | Web | Quizy generują ruch natychmiast (viral potential) |
| 3–4 | Pierwsze skale: IG 2 posty/dzień, TikTok 2/dzień, YT#1 2 wideo/tydz. | Wszystkie | Test formatów: które treści łapią zasięg |
| 5–6 | Analiza: top treści per platforma (dashboard tygodniowy) | Analityka | Realokacja: 80% wysiłku na 2 najlepsze formaty |
| 7–8 | Nacisk na YT#1: 3 wideo/tydz., cel 1000 subs | YouTube | Prog YPP zbliża się; do lutego 2027 czas mały margines (jeśli start w grudniu 2026)
| 9–10 | Zgłoszenie do YPP (jeśli progi spełnione) + Creator Rewards (TikTok 10k) | YouTube, TikTok | Uwaga na podwojenie progów od 1.02.2027 |
| 11+ | Skalowanie zwycięskich formatów + pSEO quizów | Wszystkie | Cel: 100 EUR/dzień z reklam

## Tabela 3: Wymagane wolumeny dla 100 EUR/dzień (porównanie strategii)

| Strategia | Wolumen (wyświetlenia/dzień) | RPM | Szacowany przychód/dzień |
|---|---|---|---|
| **A: YouTube-first** | YT: 30k (mix longform+Shorts) | ~3,5 EUR | ~105 EUR |
| **B: Quizy-first** | Web: 35k | ~3 EUR | ~105 EUR |
| **C: Dywersyfikowana (zalecana)** | YT: 15k + Web: 15k + TikTok: 30k + IG: 15k | ~3 EUR (waż.) | ~105–135 EUR |

## Ryzyka szczegółowe
1. **YouTube podwaja progi od 1.02.2027** — wejście do YPP przed tą datą lub strategia B/C (quizy-first).
2. **Meta/TikTok nie mają klasycznego RPM** — LinkedIn/IG zarabiają przez sponsoring (B2B: 10+ EUR RPM), nie AdSense.
3. **Treści AI** — YouTube/TikTok wymagają oryginalności; moderacja Azure Content Safety + ludzka weryfikacja przed publikacją.
4. **Sezonowość** — grudzień/styczeń spadki RPM 20–30%; alerty w dashboardzie.

## KPI tygodniowe (ogrywane w dashboardzie)
- Przychód total (EUR/dzień, EUR/tydz.) vs cel 700 EUR/tydz.
- Wyświetlenia per platforma vs plan
- RPM per platforma vs benchmark
- Subskrybenci/obserwujący vs progi monetyzacji
- Status kont: aktywne / w recenzji / zablokowane

## Status wdrożenia
- [x] Repozytorium: Dremaus/versus-social-monetization
- [x] Plan wdrożenia: docs/PLAN_WDROZENIA.md
- [x] Harmonogram: HARMONOGRAM_MONETYZACJI.md (zweryfikowany 29.12.2026)
- [x] Spec dashboardu: docs/DASHBOARD_SPEC.md
- [x] Prototyp dashboardu: docs/dashboard_prototype.html
- [ ] Backend: integracje API, baza metryk
- [ ] Strona z quizami: MVP (Next.js)
- [ ] Publikator wieloplatformowy
- [ ] Automatyzacja: cron, alerty, eksport PDF/CSV

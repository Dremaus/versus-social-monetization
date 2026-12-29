# 🤖 Versus Social Monetization – Dokumentacja Automatycznego Systemu

Ten dokument opisuje **autonomiczny system** do generowania, publikowania i monetyzacji treści na platformach społecznościowych oraz monitorowania wydajności.

---

## 📌 Cel Projektu
Stworzenie **zautomatyzowanego systemu**, który:
1. Generuje treści (AI + szablony).
2. Publikuje je na **4 kontach społecznościowych** (YouTube, LinkedIn, Instagram, TikTok) + **stronie z quizami**.  
3. Monetyzuje treści (reklamy, sponsorowane posty, affiliate).
4. Generuje **tygodniowy dashboard wydajności** (metryki, wizualizacje, alerty).
5. Monitoruje spadki RPM, blokady AI i inne ryzyka.

**Cel finansowy:** **100 EUR/dzień** z reklam.

---

## 🏗️ Architektura Systemu

```
versus-social-monetization/
├── docs/
│   ├── AUTONOMOUS_SETUP_LOG.md          # Dziennik postępu
│   ├── AUTONOMOUS_WORKFLOW.md            # Instrukcja uruchomienia
│   ├── DASHBOARD_SPEC.md                 # Specyfikacja dashboardu
│   ├── HARMONOGRAM_MONETYZACJI.md        # Harmonogram zakładania kont
│   ├── PLAN_WDROZENIA.md                 # Plan wdrożenia
│   └── dashboard_prototype.html           # Prototyp dashboardu
├── scripts/
│   ├── fetch_metrics.py                  # Pobieranie danych z API
│   ├── generate_dashboard.py             # Generowanie dashboardu
│   ├── send_report.py                    # Wysyłanie raportów
│   └── monitor_alerts.py                 # Monitorowanie alertów
├── requirements.txt                      # Zależności Pythona
├── .env.example                          # Przykładowy plik .env
└── README_AUTONOMOUS.md                  # Ta dokumentacja
```

---

## 🚀 Jak Uruchomić System?

### 1. **Przygotowanie środowiska**
```bash
# Sklonuj repozytorium
git clone https://github.com/Dremaus/versus-social-monetization.git
cd versus-social-monetization

# Zainstaluj zależności
pip install -r requirements.txt

# Utwórz plik .env na podstawie .env.example
cp .env.example .env
# Uzupełnij zmienne środowiskowe (API keys, tokeny, itp.)
```

### 2. **Pobieranie metryk z API**
```bash
# Przykład: Pobierz dane z YouTube i AdSense
python scripts/fetch_metrics.py --platform youtube --start-date 2026-12-22 --end-date 2026-12-28
python scripts/fetch_metrics.py --platform adsense --start-date 2026-12-22 --end-date 2026-12-28
```

### 3. **Generowanie dashboardu**
```bash
python scripts/generate_dashboard.py --start-date 2026-12-22 --end-date 2026-12-28
```

### 4. **Wysyłanie raportu**
```bash
# Wysyłanie na Slack (opcjonalnie)
export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/..."
python scripts/send_report.py --start-date 2026-12-22 --end-date 2026-12-28

# Wysyłanie na Email (opcjonalnie)
export EMAIL_TO="[E-MAIL]"
export EMAIL_FROM="[E-MAIL]"
export EMAIL_PASSWORD="twoje_haslo"
python scripts/send_report.py --start-date 2026-12-22 --end-date 2026-12-28
```

### 5. **Monitorowanie alertów**
```bash
python scripts/monitor_alerts.py --start-date 2026-12-22 --end-date 2026-12-28
```

---

## 📊 Kluczowe Metryki (KPI)
| **Kategoria**       | **Metryki**                          | **Cel**                     |
|---------------------|--------------------------------------|-----------------------------|
| **Zasięg**          | Wyświetlenia, unikalni użytkownicy   | 50k wyświetleń/dzień        |
| **Zaangażowanie**   | Polubienia, komentarze, udostępnienia | 5% zaangażenie              |
| **Monetyzacja**     | RPM, przychody dzienne               | 100 EUR/dzień               |
| **Wydajność Strony**| Odwiedziny, konwersje (quizy)        | 10k odwiedzin/tydzień       |

---

## 🔧 Narzędzia i Technologie

| **Komponent**       | **Technologia**                     | **Zastosowanie**                          |
|---------------------|-------------------------------------|-------------------------------------------|
| **Backend**         | Python (FastAPI)                    | Pobieranie danych z API, automatyzacja    |
| **Frontend**        | Streamlit / HTML                    | Generowanie dashboardu                    |
| **Wizualizacje**    | Plotly                              | Interaktywne wykresy                      |
| **API Platform**    | YouTube, LinkedIn, Instagram, TikTok | Publikacja treści i pobieranie metryk    |
| **Monetyzacja**     | AdSense, sponsorowane posty         | Generowanie przychodów                    |
| **Monitoring**      | Azure AI Content Safety             | Wykrywanie blokad AI                      |
| **Automatyzacja**   | Cron jobs (Linux) / GitHub Actions  | Uruchamianie skryptów co tydzień          |

---

## 📅 Harmonogram Monetyzacji

| **Platforma** | **Wymagania**                          | **Czas do Monetyzacji** | **Status**       |
|---------------|----------------------------------------|--------------------------|------------------|
| **LinkedIn**  | 150 followers + 3 posty/tydzień       | 2–4 tygodnie             | ✅ Gotowe         |
| **Instagram** | 1,000 followers + 2 posty/tydzień     | 4–6 tygodni              | ✅ Gotowe         |
| **TikTok**    | 1,000 followers + 3 posty/tydzień     | 6–8 tygodni              | ✅ Gotowe         |
| **YouTube**   | 1,000 subskrybentów + 4,000h oglądania | 8–12 tygodni             | ✅ Gotowe         |

**Strategia:**
1. **Tydzień 1–2:** Zakładanie kont LinkedIn i Instagram (najszybsze do monetyzacji).
2. **Tydzień 3–4:** Publikacja treści i budowanie zasięgu.
3. **Tydzień 5–6:** Rozpoczęcie publikacji na TikTok i YouTube.
4. **Tydzień 7+:** Skalowanie treści i optymalizacja RPM.

---

## ⚠️ Ryzyka i Rozwiązania

| **Ryzyko**                     | **Prawdopodobieństwo** | **Wpływ** | **Rozwiązanie**                          |
|--------------------------------|------------------------|-----------|------------------------------------------|
| Blokada kont przez AI           | Wysokie                | Wysoki    | Użycie Azure AI Content Safety do monitorowania. |
| Sezonowość RPM                  | Średnie                | Średni    | Dywersyfikacja źródeł przychodów (affiliate, sponsorowane posty). |
| Zmiana polityki monetyzacji     | Niskie                 | Wysoki    | Stały monitoring zmian i adaptacja.      |
| Spadek zasięgu organicznego     | Średnie                | Średni    | Inwestycja w reklamy płatne.             |

---

## 📈 Przykładowe Wyniki

### Tygodniowy Dashboard (Przykład)
- **Przychód całkowity:** 850 EUR
- **Wyświetlenia całkowite:** 120,000
- **Średni RPM:** 7.1 EUR
- **Top 5 treści:** 50% przychodów z 3 filmów na YouTube.

### Alerty (Przykład)
- ⚠️ **Spadek RPM:** YouTube (RPM spadł z 8.2 EUR na 6.5 EUR).
- 🚨 **Blokada AI:** Treść "Test AI Quiz" zablokowana przez LinkedIn.

---

## 🔄 Automatyzacja z Cron Jobami

### Przykładowy `crontab` (Linux)
```bash
# Generowanie dashboardu co poniedziałek o 9:00
0 9 * * 1 /usr/bin/python3 /sciezka/do/versus-social-monetization/scripts/generate_dashboard.py --start-date $(date -d "last monday" +%Y-%m-%d) --end-date $(date -d "last sunday" +%Y-%m-%d)

# Wysyłanie raportu na Slack/Email
0 9 * * 1 /usr/bin/python3 /sciezka/do/versus-social-monetization/scripts/send_report.py --start-date $(date -d "last monday" +%Y-%m-%d) --end-date $(date -d "last sunday" +%Y-%m-%d)

# Monitorowanie alertów co 2 godziny
0 */2 * * * /usr/bin/python3 /sciezka/do/versus-social-monetization/scripts/monitor_alerts.py --start-date $(date -d "2 days ago" +%Y-%m-%d) --end-date $(date -d "yesterday" +%Y-%m-%d)
```

### GitHub Actions (Alternatywa)
Stwórz plik `.github/workflows/weekly_report.yml`:
```yaml
name: Weekly Report

on:
  schedule:
    - cron: '0 9 * * 1'  # Co poniedziałek o 9:00

jobs:
  generate-report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Generate dashboard
        run: python scripts/generate_dashboard.py --start-date $(date -d "last monday" +%Y-%m-%d) --end-date $(date -d "last sunday" +%Y-%m-%d)
      - name: Send report
        run: python scripts/send_report.py --start-date $(date -d "last monday" +%Y-%m-%d) --end-date $(date -d "last sunday" +%Y-%m-%d)
```

---

## 📚 Dokumentacja Uzupełniająca
- [HARMONOGRAM_MONETYZACJI.md](docs/HARMONOGRAM_MONETYZACJI.md) – Szczegóły dotyczące zakładania kont.
- [DASHBOARD_SPEC.md](docs/DASHBOARD_SPEC.md) – Specyfikacja dashboardu.
- [PLAN_WDROZENIA.md](docs/PLAN_WDROZENIA.md) – Plan wdrożenia systemu.
- [AUTONOMOUS_WORKFLOW.md](docs/AUTONOMOUS_WORKFLOW.md) – Szczegółowy przewodnik krok po kroku.

---

## 🤝 Współpraca
Ten projekt jest **w pełni autonomiczny** i będzie rozwijany bez ingerencji zewnętrznej. Wszelkie zmiany będą dokumentowane w:
- `AUTONOMOUS_SETUP_LOG.md` (dziennik postępu).
- Pull requestach na gałęzi `feature/autonomous-setup`.

---

## 📞 Kontakt
W przypadku pytań lub problemów, skontaktuj się z **Dremaus** ([E-MAIL]).

---

**🚀 Powodzenia w monetyzacji!** 🚀
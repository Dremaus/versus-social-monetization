#!/usr/bin/env python3
"""
Skrypt do generowania tygodniowego dashboardu wydajności.

Generuje:
- Wykresy trendów (wyświetlenia, RPM, przychody).
- Porównania między platformami.
- Tabelę Top 5 treści.
- Raport w formacie HTML/PDF/CSV.

Wymagane:
- Dane z fetch_metrics.py (CSV w folderze data/).
- Zmienne środowiskowe: SLACK_WEBHOOK_URL (opcjonalnie).

Przykład uruchomienia:
    python generate_dashboard.py --start-date 2026-12-22 --end-date 2026-12-28
"""

import os
import argparse
from datetime import datetime
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pdfkit
import weasyprint


def load_data(start_date: str, end_date: str) -> dict:
    """Ładuje dane z plików CSV."""
    data = {}
    for platform in ["youtube", "linkedin", "instagram", "adsense", "ga4"]:
        file_path = f"data/{platform}_metrics_{start_date}_to_{end_date}.csv"
        if os.path.exists(file_path):
            data[platform] = pd.read_csv(file_path)
    return data


def calculate_kpis(data: dict) -> dict:
    """Oblicza kluczowe wskaźniki (KPI)."""
    kpis = {
        "total_revenue": 0.0,
        "total_views": 0,
        "total_engagement": 0,
        "avg_rpm": 0.0,
    }

    for platform, df in data.items():
        if platform == "adsense":
            kpis["total_revenue"] += df["EARNINGS"].sum()
            kpis["total_views"] += df["PAGE_VIEWS"].sum()
        elif platform == "youtube":
            kpis["total_views"] += df["views"].sum()
            kpis["total_engagement"] += df["likes"].sum() + df["comments"].sum()
        elif platform == "linkedin":
            kpis["total_views"] += df.get("impressions", 0).sum()
            kpis["total_engagement"] += df.get("engagement", 0).sum()
        elif platform == "instagram":
            kpis["total_views"] += df.get("impressions", 0).sum()
            kpis["total_engagement"] += df.get("engagement", 0).sum()
        elif platform == "ga4":
            kpis["total_views"] += df.get("screenPageViews", 0).sum()

    if kpis["total_views"] > 0:
        kpis["avg_rpm"] = (kpis["total_revenue"] / kpis["total_views"]) * 1000

    return kpis


def generate_visualizations(data: dict, kpis: dict, start_date: str, end_date: str) -> dict:
    """Generuje wizualizacje."""
    figs = {}

    # 1. Trend wyświetleń
    fig_views = go.Figure()
    for platform, df in data.items():
        if "date" in df.columns and "views" in df.columns:
            fig_views.add_trace(go.Scatter(x=df["date"], y=df["views"], name=platform))
    fig_views.update_layout(title="Trend wyświetleń", xaxis_title="Data", yaxis_title="Wyświetlenia")
    figs["views_trend"] = fig_views

    # 2. Porównanie RPM między platformami
    rpm_data = []
    for platform, df in data.items():
        if platform == "adsense":
            rpm = (df["EARNINGS"].sum() / df["PAGE_VIEWS"].sum()) * 1000 if df["PAGE_VIEWS"].sum() > 0 else 0
            rpm_data.append({"platform": "AdSense", "rpm": rpm})
        elif platform == "youtube":
            rpm = (df["estimatedMinutesWatched"].sum() * 0.001) / df["views"].sum() * 1000 if df["views"].sum() > 0 else 0
            rpm_data.append({"platform": "YouTube", "rpm": rpm})

    fig_rpm = px.bar(pd.DataFrame(rpm_data), x="platform", y="rpm", title="Porównanie RPM")
    figs["rpm_comparison"] = fig_rpm

    # 3. Top 5 treści (na podstawie przychodów)
    top_content = []
    for platform, df in data.items():
        if platform == "adsense":
            top_content.extend(df.nlargest(5, "EARNINGS").to_dict("records"))
        elif platform == "youtube":
            top_content.extend(df.nlargest(5, "views").to_dict("records"))

    fig_top = px.bar(pd.DataFrame(top_content), x="title", y="EARNINGS", title="Top 5 treści")
    figs["top_content"] = fig_top

    return figs


def generate_html_report(kpis: dict, figs: dict, start_date: str, end_date: str) -> str:
    """Generuje raport HTML."""
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Tygodniowy Dashboard Wydajności ({start_date} - {end_date})</title>
        <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            .kpi {{ background: #f0f2f5; padding: 10px; margin: 10px 0; border-radius: 5px; }}
            .chart {{ margin: 20px 0; }}
        </style>
    </head>
    <body>
        <h1>Tygodniowy Dashboard Wydajności</h1>
        <p>Okres: {start_date} - {end_date}</p>

        <div class="kpi">
            <h2>Kluczowe Wskaźniki (KPI)</h2>
            <p><strong>Przychód całkowity:</strong> {kpis['total_revenue']:.2f} EUR</p>
            <p><strong>Wyświetlenia całkowite:</strong> {kpis['total_views']:,}</p>
            <p><strong>Średni RPM:</strong> {kpis['avg_rpm']:.2f} EUR</p>
            <p><strong>Zaangażowanie całkowite:</strong> {kpis['total_engagement']:,}</p>
        </div>

        <div class="chart">
            <h2>Trend wyświetleń</h2>
            {figs['views_trend'].to_html(full_html=False)}
        </div>

        <div class="chart">
            <h2>Porównanie RPM</h2>
            {figs['rpm_comparison'].to_html(full_html=False)}
        </div>

        <div class="chart">
            <h2>Top 5 treści</h2>
            {figs['top_content'].to_html(full_html=False)}
        </div>

        <p>Wygenerowano automatycznie przez Versus Social Monetization.</p>
    </body>
    </html>
    """
    return html_content


def save_reports(html_content: str, start_date: str, end_date: str):
    """Zapisuje raporty w różnych formatach."""
    os.makedirs("reports", exist_ok=True)

    # 1. HTML
    html_path = f"reports/dashboard_{start_date}_to_{end_date}.html"
    with open(html_path, "w") as f:
        f.write(html_content)

    # 2. PDF (użycie weasyprint)
    pdf_path = f"reports/dashboard_{start_date}_to_{end_date}.pdf"
    weasyprint.HTML(string=html_content).write_pdf(pdf_path)

    # 3. CSV (dane surowe)
    csv_path = f"reports/data_{start_date}_to_{end_date}.csv"
    pd.DataFrame({
        "total_revenue": [kpis["total_revenue"]],
        "total_views": [kpis["total_views"]],
        "avg_rpm": [kpis["avg_rpm"]],
        "total_engagement": [kpis["total_engagement"]],
    }).to_csv(csv_path, index=False)

    print(f"Raporty zapisane:")
    print(f"- HTML: {html_path}")
    print(f"- PDF: {pdf_path}")
    print(f"- CSV: {csv_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generowanie tygodniowego dashboardu.")
    parser.add_argument("--start-date", type=str, required=True, help="Data początkowa (YYYY-MM-DD)")
    parser.add_argument("--end-date", type=str, required=True, help="Data końcowa (YYYY-MM-DD)")
    args = parser.parse_args()

    # Ładowanie danych
    data = load_data(args.start_date, args.end_date)
    if not data:
        print("Brak danych do wygenerowania dashboardu.")
        exit(1)

    # Obliczanie KPI
    kpis = calculate_kpis(data)

    # Generowanie wizualizacji
    figs = generate_visualizations(data, kpis, args.start_date, args.end_date)

    # Generowanie raportu HTML
    html_content = generate_html_report(kpis, figs, args.start_date, args.end_date)

    # Zapisywanie raportów
    save_reports(html_content, args.start_date, args.end_date)

    print("Dashboard wygenerowany pomyślnie!")
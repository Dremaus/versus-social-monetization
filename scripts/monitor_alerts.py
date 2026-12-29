#!/usr/bin/env python3
"""
Skrypt do monitorowania spadków RPM, blokad kont i innych alertów.

Używa Azure AI Content Safety do wykrywania blokad AI.

Wymagane:
- Zmienne środowiskowe: AZURE_CONTENT_SAFETY_ENDPOINT, AZURE_CONTENT_SAFETY_KEY
- Dane z fetch_metrics.py (CSV w folderze data/).

Przykład uruchomienia:
    python monitor_alerts.py --start-date 2026-12-22 --end-date 2026-12-28
"""

import os
import argparse
import pandas as pd
from azure.ai.contentsafety import ContentSafetyClient
from azure.ai.contentsafety.models import AnalyzeTextOptions
from azure.core.credentials import AzureKeyCredential


def check_rpm_drop(data: dict, start_date: str, end_date: str, threshold: float = 0.2) -> list:
    """Sprawdza spadki RPM."""
    alerts = []
    for platform, df in data.items():
        if platform == "adsense":
            current_rpm = (df["EARNINGS"].sum() / df["PAGE_VIEWS"].sum()) * 1000 if df["PAGE_VIEWS"].sum() > 0 else 0
            previous_rpm = 5.0  # Przykładowa wartość z poprzedniego tygodnia
            if current_rpm < previous_rpm * (1 - threshold):
                alerts.append({
                    "type": "spadek_rpm",
                    "platform": platform,
                    "message": f"Spadek RPM o {((previous_rpm - current_rpm) / previous_rpm) * 100:.1f}% (z {previous_rpm:.2f} EUR na {current_rpm:.2f} EUR).",
                })
        elif platform == "youtube":
            current_rpm = (df["estimatedMinutesWatched"].sum() * 0.001) / df["views"].sum() * 1000 if df["views"].sum() > 0 else 0
            previous_rpm = 3.0  # Przykładowa wartość z poprzedniego tygodnia
            if current_rpm < previous_rpm * (1 - threshold):
                alerts.append({
                    "type": "spadek_rpm",
                    "platform": platform,
                    "message": f"Spadek RPM o {((previous_rpm - current_rpm) / previous_rpm) * 100:.1f}% (z {previous_rpm:.2f} EUR na {current_rpm:.2f} EUR).",
                })
    return alerts


def check_ai_block(data: dict) -> list:
    """Sprawdza blokady AI za pomocą Azure AI Content Safety."""
    alerts = []
    endpoint = os.getenv("AZURE_CONTENT_SAFETY_ENDPOINT")
    key = os.getenv("AZURE_CONTENT_SAFETY_KEY")

    if not endpoint or not key:
        print("AZURE_CONTENT_SAFETY_ENDPOINT lub AZURE_CONTENT_SAFETY_KEY nie ustawione. Pomiń sprawdzanie blokad AI.")
        return alerts

    client = ContentSafetyClient(endpoint, AzureKeyCredential(key))

    for platform, df in data.items():
        if platform == "youtube":
            for _, row in df.iterrows():
                if pd.notna(row.get("title")):
                    response = client.analyze_text(AnalyzeTextOptions(text=row["title"]))
                    if response.blocked:
                        alerts.append({
                            "type": "blokada_ai",
                            "platform": platform,
                            "message": f"Treść zablokowana przez AI: {row['title']}",
                        })
    return alerts


def send_alerts(alerts: list):
    """Wysyła alerty na Slack/Email."""
    if not alerts:
        print("Brak alertów do wysłania.")
        return

    for alert in alerts:
        print(f"🚨 ALERT: {alert['type']} - {alert['message']}")

    # Wysyłanie na Slack (przykład)
    slack_webhook_url = os.getenv("SLACK_WEBHOOK_URL")
    if slack_webhook_url:
        message = {
            "text": "🚨 Nowe alerty do sprawdzenia:",
            "attachments": [
                {
                    "title": alert["type"],
                    "text": alert["message"],
                    "color": "#ff0000",
                }
                for alert in alerts
            ],
        }
        requests.post(slack_webhook_url, json=message)


def main():
    parser = argparse.ArgumentParser(description="Monitorowanie alertów.")
    parser.add_argument("--start-date", type=str, required=True, help="Data początkowa (YYYY-MM-DD)")
    parser.add_argument("--end-date", type=str, required=True, help="Data końcowa (YYYY-MM-DD)")
    args = parser.parse_args()

    # Ładowanie danych
    data = {}
    for platform in ["youtube", "linkedin", "instagram", "adsense", "ga4"]:
        file_path = f"data/{platform}_metrics_{args.start_date}_to_{args.end_date}.csv"
        if os.path.exists(file_path):
            data[platform] = pd.read_csv(file_path)

    # Sprawdzanie spadków RPM
    rpm_alerts = check_rpm_drop(data, args.start_date, args.end_date)

    # Sprawdzanie blokad AI
    ai_alerts = check_ai_block(data)

    # Łączenie alertów
    all_alerts = rpm_alerts + ai_alerts

    # Wysyłanie alertów
    send_alerts(all_alerts)


if __name__ == "__main__":
    import requests  # Importowane tutaj, aby uniknąć błędu przy braku zależności
    main()
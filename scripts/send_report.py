#!/usr/bin/env python3
"""
Skrypt do wysyłania tygodniowego raportu na Slack i/lub Email.

Wymagane zmienne środowiskowe:
- SLACK_WEBHOOK_URL (opcjonalnie)
- EMAIL_TO (opcjonalnie)
- EMAIL_FROM (opcjonalnie)
- EMAIL_PASSWORD (opcjonalnie)

Przykład uruchomienia:
    python send_report.py --start-date 2026-12-22 --end-date 2026-12-28
"""

import os
import argparse
import requests
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication


def send_to_slack(html_path: str, pdf_path: str, start_date: str, end_date: str):
    """Wysyła raport na Slack."""
    slack_webhook_url = os.getenv("SLACK_WEBHOOK_URL")
    if not slack_webhook_url:
        print("SLACK_WEBHOOK_URL nie ustawiony. Pomiń wysyłanie na Slack.")
        return

    with open(html_path, "r") as f:
        html_content = f.read()

    with open(pdf_path, "rb") as f:
        pdf_content = f.read()

    message = {
        "text": f"📊 Nowy tygodniowy raport wydajności ({start_date} - {end_date})!",
        "attachments": [
            {
                "fallback": "Raport PDF",
                "title": "Tygodniowy Raport Wydajności",
                "title_link": f"https://github.com/Dremaus/versus-social-monetization/blob/feature/autonomous-setup/reports/dashboard_{start_date}_to_{end_date}.pdf",
                "color": "#36a64f",
                "fields": [
                    {"title": "Przychód całkowity", "value": f"{html_content.split('<strong>Przychód całkowity:</strong>')[1].split('</p>')[0].strip()}", "short": True},
                    {"title": "Wyświetlenia całkowite", "value": f"{html_content.split('<strong>Wyświetlenia całkowite:</strong>')[1].split('</p>')[0].strip()}", "short": True},
                    {"title": "Średni RPM", "value": f"{html_content.split('<strong>Średni RPM:</strong>')[1].split('</p>')[0].strip()}", "short": True},
                ],
            }
        ],
    }

    response = requests.post(slack_webhook_url, json=message)
    response.raise_for_status()
    print("Raport wysłany na Slack!")


def send_to_email(html_path: str, pdf_path: str, csv_path: str, start_date: str, end_date: str):
    """Wysyła raport na Email."""
    email_to = os.getenv("EMAIL_TO")
    email_from = os.getenv("EMAIL_FROM")
    email_password = os.getenv("EMAIL_PASSWORD")

    if not all([email_to, email_from, email_password]):
        print("Brak ustawień email. Pomiń wysyłanie na Email.")
        return

    # Wczytaj treść HTML
    with open(html_path, "r") as f:
        html_content = f.read()

    # Stwórz wiadomość
    msg = MIMEMultipart()
    msg["From"] = email_from
    msg["To"] = email_to
    msg["Subject"] = f"Tygodniowy Raport Wydajności ({start_date} - {end_date})"

    # Dodaj treść HTML
    msg.attach(MIMEText(html_content, "html"))

    # Dodaj załączniki
    for file_path in [pdf_path, csv_path]:
        with open(file_path, "rb") as f:
            attachment = MIMEApplication(f.read(), _subtype="pdf" if file_path.endswith(".pdf") else "csv")
            attachment.add_header("Content-Disposition", "attachment", filename=os.path.basename(file_path))
            msg.attach(attachment)

    # Wyślij wiadomość
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(email_from, email_password)
        server.send_message(msg)

    print("Raport wysłany na Email!")


def main():
    parser = argparse.ArgumentParser(description="Wysyłanie tygodniowego raportu.")
    parser.add_argument("--start-date", type=str, required=True, help="Data początkowa (YYYY-MM-DD)")
    parser.add_argument("--end-date", type=str, required=True, help="Data końcowa (YYYY-MM-DD)")
    args = parser.parse_args()

    # Ścieżki do plików
    html_path = f"reports/dashboard_{args.start_date}_to_{args.end_date}.html"
    pdf_path = f"reports/dashboard_{args.start_date}_to_{args.end_date}.pdf"
    csv_path = f"reports/data_{args.start_date}_to_{args.end_date}.csv"

    # Wysyłanie na Slack
    send_to_slack(html_path, pdf_path, args.start_date, args.end_date)

    # Wysyłanie na Email
    send_to_email(html_path, pdf_path, csv_path, args.start_date, args.end_date)


if __name__ == "__main__":
    main()
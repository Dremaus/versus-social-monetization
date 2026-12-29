#!/usr/bin/env python3
"""
Skrypt do pobierania metryk z API platform społecznościowych i reklamowych.

Wymagane zmienne środowiskowe:
- YOUTUBE_API_KEY
- LINKEDIN_ACCESS_TOKEN
- INSTAGRAM_ACCESS_TOKEN
- ADSENSE_CLIENT_ID
- ADSENSE_CLIENT_SECRET
- GA4_PROPERTY_ID
- GA4_API_KEY

Przykład uruchomienia:
    python fetch_metrics.py --platform youtube --start-date 2026-12-22
"""

import os
import argparse
from datetime import datetime, timedelta
import requests
import pandas as pd
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Konfiguracja API
CONFIG = {
    "youtube": {
        "api_key": [SEKRET]"YOUTUBE_API_KEY"),
        "base_url": "https://www.googleapis.com/youtube/v3/",
    },
    "linkedin": {
        "access_token": [SEKRET]"LINKEDIN_ACCESS_TOKEN"),
        "base_url": "https://api.linkedin.com/v2/",
    },
    "instagram": {
        "access_token": [SEKRET]"INSTAGRAM_ACCESS_TOKEN"),
        "base_url": "https://graph.instagram.com/v19.0/",
    },
    "adsense": {
        "client_id": os.getenv("ADSENSE_CLIENT_ID"),
        "client_secret": [SEKRET]"ADSENSE_CLIENT_SECRET"),
    },
    "ga4": {
        "property_id": os.getenv("GA4_PROPERTY_ID"),
        "api_key": [SEKRET]"GA4_API_KEY"),
    },
}


def fetch_youtube_metrics(start_date: str, end_date: str) -> pd.DataFrame:
    """Pobiera metryki z YouTube Analytics API."""
    url = f"{CONFIG['youtube']['base_url']}reports"
    params = {
        "ids": "channel==MINE",
        "startDate": start_date,
        "endDate": end_date,
        "metrics": "views,likes,comments,estimatedMinutesWatched,subscribersGained",
        "dimensions": "day",
        "key": CONFIG["youtube"]["api_key"],
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    return pd.DataFrame(data.get("rows", []), columns=data.get("columnHeaders", []))


def fetch_linkedin_metrics(start_date: str, end_date: str) -> pd.DataFrame:
    """Pobiera metryki z LinkedIn Insights API."""
    url = f"{CONFIG['linkedin']['base_url']}adAnalyticsV2"
    headers = {"Authorization": f"Bearer {CONFIG['linkedin']['access_token']}"}
    params = {
        "q": "analytics",
        "pivot": "CREATOR",
        "timeGranularity": "DAILY",
        "dateRange.start.day": start_date.split("-")[2],
        "dateRange.start.month": start_date.split("-")[1],
        "dateRange.start.year": start_date.split("-")[0],
        "dateRange.end.day": end_date.split("-")[2],
        "dateRange.end.month": end_date.split("-")[1],
        "dateRange.end.year": end_date.split("-")[0],
    }
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    data = response.json()
    return pd.DataFrame(data.get("elements", []))


def fetch_instagram_metrics(start_date: str, end_date: str) -> pd.DataFrame:
    """Pobiera metryki z Instagram Graph API."""
    url = f"{CONFIG['instagram']['base_url']}me/insights"
    params = {
        "metric": "impressions,reach,engagement",
        "period": "day",
        "since": start_date,
        "until": end_date,
        "access_token": [SEKRET]"instagram"]["access_token"],
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    return pd.DataFrame(data.get("data", []))


def fetch_adsense_metrics(start_date: str, end_date: str) -> pd.DataFrame:
    """Pobiera metryki z Google AdSense API."""
    url = "https://www.googleapis.com/adsense/v1.4/reports"
    params = {
        "startDate": start_date,
        "endDate": end_date,
        "dimension": "DATE",
        "metric": "PAGE_VIEWS,CLICKS,AD_REQUESTS,AD_REQUESTS_COVERAGE,EARNINGS",
        "filter": "DATE",
    }
    headers = {"Authorization": f"Bearer {CONFIG['adsense']['client_id']}"}
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    data = response.json()
    return pd.DataFrame(data.get("rows", []), columns=data.get("headers", []))


def fetch_ga4_metrics(start_date: str, end_date: str) -> pd.DataFrame:
    """Pobiera metryki z Google Analytics 4 API."""
    credentials = service_account.Credentials.from_service_account_file(
        "ga4_service_account.json", scopes=["https://www.googleapis.com/auth/analytics.readonly"]
    )
    service = build("analyticsdata", "v1beta", credentials=credentials)
    response = service.properties().runReport(
        property=f"properties/{CONFIG['ga4']['property_id']}",
        body={
            "dateRanges": [{"startDate": start_date, "endDate": end_date}],
            "metrics": [
                {"name": "activeUsers"},
                {"name": "screenPageViews"},
                {"name": "bounceRate"},
            ],
            "dimensions": [{"name": "date"}],
        },
    ).execute()
    return pd.DataFrame(response.get("rows", []))


def main():
    parser = argparse.ArgumentParser(description="Pobieranie metryk z API platform.")
    parser.add_argument("--platform", type=str, required=True, choices=["youtube", "linkedin", "instagram", "adsense", "ga4"])
    parser.add_argument("--start-date", type=str, required=True, help="Data początkowa (YYYY-MM-DD)")
    parser.add_argument("--end-date", type=str, required=True, help="Data końcowa (YYYY-MM-DD)")
    args = parser.parse_args()

    try:
        if args.platform == "youtube":
            df = fetch_youtube_metrics(args.start_date, args.end_date)
        elif args.platform == "linkedin":
            df = fetch_linkedin_metrics(args.start_date, args.end_date)
        elif args.platform == "instagram":
            df = fetch_instagram_metrics(args.start_date, args.end_date)
        elif args.platform == "adsense":
            df = fetch_adsense_metrics(args.start_date, args.end_date)
        elif args.platform == "ga4":
            df = fetch_ga4_metrics(args.start_date, args.end_date)

        print(f"Pobrano metryki dla {args.platform}:")
        print(df.head())
        df.to_csv(f"data/{args.platform}_metrics_{args.start_date}_to_{args.end_date}.csv", index=False)

    except Exception as e:
        print(f"Błąd podczas pobierania metryk: {e}")


if __name__ == "__main__":
    main()
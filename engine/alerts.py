"""
Alerty monitoringu dla Versus Social Monetization.
Wykrywa spadki RPM, wyświetleń, blokady kont i wysyła powiadomienia.
"""

import json
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum
from typing import Optional


class AlertLevel(Enum):
    INFO = "ℹ️"
    WARNING = "⚠️"
    CRITICAL = "🔴"


@dataclass
class Alert:
    id: str
    level: AlertLevel
    platform: str
    message: str
    metric_name: str
    current_value: float
    threshold: float
    deviation_pct: float
    timestamp: datetime
    recommendation: str = ""


# ============================================================
# ALERT RULES
# ============================================================

ALERT_RULES = [
    # RPM alerts
    {
        "name": "rpm_drop_20pct",
        "metric": "rpm",
        "condition": lambda current, baseline: current < baseline * 0.8,
        "level": AlertLevel.WARNING,
        "message_template": "RPM spadł o {pct}% poniżej 4-tygodniowej średniej ({current:.2f} vs {baseline:.2f} EUR)",
        "recommendation": "Sprawdź format reklam, sezonowość (grudzień/styczeń RPM -20-30%). Rozważ zmianę treści na wyższe RPM.",
    },
    # View drop alerts
    {
        "name": "views_drop_50pct",
        "metric": "views",
        "condition": lambda current, baseline: current < baseline * 0.5,
        "level": AlertLevel.CRITICAL,
        "message_template": "Wyświetlenia spadły o {pct}% – możliwa blokada algorytmu lub shadowban na {platform}",
        "recommendation": "Sprawdź status konta, ostrzeżenia platformy, zgłoś do supportu.",
    },
    {
        "name": "views_drop_20pct",
        "metric": "views",
        "condition": lambda current, baseline: current < baseline * 0.8,
        "level": AlertLevel.WARNING,
        "message_template": "Wyświetlenia spadły o {pct}% WoW na {platform}",
        "recommendation": "Przeanalizuj ostatnie treści – może algorytm zmienił preferencje.",
    },
    # Revenue alerts
    {
        "name": "revenue_below_500",
        "metric": "revenue_weekly",
        "condition": lambda current, baseline: current < 500,
        "level": AlertLevel.CRITICAL,
        "message_template": "Przychód tygodniowy poniżej 500 EUR ({current:.2f} EUR) – drugi tydzień z rzędu",
        "recommendation": "Przegląd strategii: czy wszystkie platformy działają? Sprawdź blokady.",
    },
    # YPP deadline
    {
        "name": "ypp_subs_lagging",
        "metric": "subscribers",
        "condition": lambda current, baseline: current < 1000 and datetime.now() > datetime(2027, 1, 15),
        "level": AlertLevel.WARNING,
        "message_template": "YT#1: {current} subskrybentów – poniżej progu YPP 1000. Deadline 1.02.2027!",
        "recommendation": "Zwiększ częstotliwość publikacji na YT#1, promuj subskrypcje w każdym wideo.",
    },
]

# ============================================================
# SAMPLE DATA (replace with real DB queries)
# ============================================================
SAMPLE_METRICS = {
    "youtube_longform": {
        "rpm": 3.8,
        "rpm_baseline_4w": 4.5,
        "views": 12000,
        "views_baseline_wow": 20000,
        "revenue_weekly": 350.00,
        "revenue_baseline_weekly": 500.00,
        "subscribers": 850,
    },
    "youtube_shorts": {
        "rpm": 0.25,
        "rpm_baseline_4w": 0.30,
        "views": 45000,
        "views_baseline_wow": 60000,
    },
    "instagram": {
        "rpm": 1.2,
        "rpm_baseline_4w": 1.5,
        "views": 3500,
        "views_baseline_wow": 5000,
    },
}


def check_alerts(metrics: dict, platform: str = "youtube_longform") -> list[Alert]:
    """Sprawdza wszystkie reguły alertów dla danej platformy."""
    data = metrics.get(platform, {})
    alerts = []

    for rule in ALERT_RULES:
        metric_name = rule["metric"]
        current = data.get(metric_name)
        baseline_key = f"{metric_name}_baseline_4w" if "rpm" in metric_name else f"{metric_name}_baseline_wow"
        baseline = data.get(baseline_key, current)

        if current is None:
            continue

        if rule["condition"](current, baseline):
            deviation = abs((current - baseline) / baseline * 100) if baseline else 0
            alerts.append(Alert(
                id=f"{platform}_{rule['name']}_{datetime.now():%Y%m%d}",
                level=rule["level"],
                platform=platform,
                message=rule["message_template"].format(
                    platform=platform,
                    current=current,
                    baseline=baseline,
                    pct=f"{deviation:.0f}"
                ),
                metric_name=metric_name,
                current_value=current,
                threshold=baseline,
                deviation_pct=deviation,
                timestamp=datetime.now(),
                recommendation=rule.get("recommendation", ""),
            ))

    return alerts


def format_alert_message(alerts: list[Alert]) -> str:
    """Formatuje alerty do wiadomości Slack/email."""
    if not alerts:
        return "✅ Wszystkie metryki w normie. Brak alertów."

    lines = ["🚨 ALERTY MONITORINGU – Versus Social", "=" * 50]
    for a in alerts:
        lines.append(f"\n{a.level.value} [{a.platform}] {a.message}")
        if a.recommendation:
            lines.append(f"   💡 {a.recommendation}")

    lines.append(f"\n📅 Wygenerowano: {datetime.now():%Y-%m-%d %H:%M}")
    return "\n".join(lines)


if __name__ == "__main__":
    # Test: sprawdź alerty dla każdej platformy
    for platform in SAMPLE_METRICS:
        alerts = check_alerts(SAMPLE_METRICS, platform)
        if alerts:
            print(format_alert_message(alerts))
            print()

    # Symulacja: jakie alerty by się odpaliły przy danych sample
    print("\n📋 Podsumowanie reguł:\n" + "=" * 50)
    for rule in ALERT_RULES:
        print(f"  - {rule['name']}: {rule['level'].value}")

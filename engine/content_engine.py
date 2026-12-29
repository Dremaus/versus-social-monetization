"""
Silnik treści dla Versus Social Monetization.
Generuje posty, opisy wideo, quizy i harmonogram publikacji dla 5 platform.
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import Optional
import uuid
import random


class Platform(Enum):
    YOUTUBE_LONGFORM = "youtube_longform"
    YOUTUBE_SHORTS = "youtube_shorts"
    INSTAGRAM = "instagram"
    TIKTOK = "tiktok"
    LINKEDIN = "linkedin"


class ContentType(Enum):
    VIDEO = "video"
    SHORT = "short"
    IMAGE = "image"
    POST = "post"
    QUIZ = "quiz"


@dataclass
class ContentPiece:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    title: str = ""
    platform: Platform = Platform.YOUTUBE_LONGFORM
    content_type: ContentType = ContentType.VIDEO
    topic: str = ""
    script: str = ""
    hashtags: list[str] = field(default_factory=list)
    scheduled_at: Optional[datetime] = None
    rmp_estimate: float = 0.0  # Revenue Per Mille estimate EUR
    views_estimate: int = 0


# ============================================================
# TOPIC POOL: 20 pillar topics zoptymalizowanych pod RPM
# ============================================================
HIGH_RPM_TOPICS = [
    # YouTube longform (RPM 3-7 EUR)
    "Jak zacząć zarabiać online w 2027 roku – kompletny poradnik",
    "5 narzędzi AI, które zastąpią Twoją pracę w tym roku",
    "Ile naprawdę zarabia się na YouTube? Analiza 100 kanałów",
    "ChatGPT vs Gemini vs Claude – które AI jest najlepsze do biznesu?",
    "Jak zbudować pasywny dochód od zera (krok po kroku)",
    # LinkedIn B2B (RPM ~10 EUR w sponsoringu)
    "Dlaczego firmy rezygnują z etatów na rzecz AI – dane 2027",
    "Raport: które branże urosły najbardziej dzięki automatyzacji",
    "Case study: jak mała firma zwiększyła przychód o 300% dzięki SEO",
    "5 błędów w strategii content marketingu, które kosztują Cię klientów",
    "Przyszłość pracy zdalnej: prognozy na 2027-2030",
    # Instagram / visual (Reels, karuzele)
    "Quiz: który typ osobowości przyciąga pieniądze?",
    "10 cytatów o sukcesie, które zmienią Twoje myślenie",
    "Ile kalorii ma Twój ulubiony fast food? (szokujące porównanie)",
    "Test: czy rozpoznasz logo tych firm w 5 sekund?",
    # TikTok / viral
    "Nigdy nie zgadniesz, co się stało z tymi wynalazkami z lat 90",
    "Dlaczego samoloty nie latają nad Antarktydą?",
    "3 triki na iPhone, których Apple nie chce, żebyś znał",
    "Jak wyglądał świat 100 lat temu – porównanie zdjęć",
    # Cross-platform / quiz-site
    "Quiz wiedzy ogólnej – tylko 1 na 100 osób zdobywa 10/10",
    "Zagadki logiczne, które pokonają Twoje IQ",
]


# ============================================================
# SCHEDULE ENGINE
# ============================================================
PLATFORM_SCHEDULE = {
    Platform.YOUTUBE_LONGFORM: {"posts_per_week": 3, "best_days": [0, 2, 4], "best_hour": 14},  # Pon, Śr, Pt 14:00
    Platform.YOUTUBE_SHORTS: {"posts_per_week": 5, "best_days": [0, 1, 2, 3, 4], "best_hour": 17},
    Platform.INSTAGRAM: {"posts_per_week": 5, "best_days": [0, 1, 2, 3, 4], "best_hour": 18},
    Platform.TIKTOK: {"posts_per_week": 7, "best_days": [0, 1, 2, 3, 4, 5, 6], "best_hour": 20},
    Platform.LINKEDIN: {"posts_per_week": 3, "best_days": [1, 2, 4], "best_hour": 8},  # Wt, Śr, Pt 8:00
}


def generate_weekly_schedule(week_start: datetime) -> list[ContentPiece]:
    """Generuje harmonogram publikacji na cały tydzień dla wszystkich platform."""
    schedule = []
    topics = iter(HIGH_RPM_TOPICS)

    for platform, config in PLATFORM_SCHEDULE.items():
        for day_offset in range(config["posts_per_week"]):
            topic = next(topics, random.choice(HIGH_RPM_TOPICS))
            post_date = week_start + timedelta(
                days=config["best_days"][day_offset % len(config["best_days"])],
                hours=config["best_hour"]
            )

            piece = ContentPiece(
                title=topic.split("–")[0].strip() if "–" in topic else topic[:60],
                platform=platform,
                content_type=_map_platform_to_type(platform),
                topic=topic,
                hashtags=_generate_hashtags(topic, platform),
                scheduled_at=post_date,
                rmp_estimate=_estimate_rpm(platform),
                views_estimate=_estimate_views(platform),
            )
            schedule.append(piece)

    return sorted(schedule, key=lambda x: x.scheduled_at or datetime.max)


def _map_platform_to_type(platform: Platform) -> ContentType:
    mapping = {
        Platform.YOUTUBE_LONGFORM: ContentType.VIDEO,
        Platform.YOUTUBE_SHORTS: ContentType.SHORT,
        Platform.INSTAGRAM: ContentType.IMAGE,
        Platform.TIKTOK: ContentType.SHORT,
        Platform.LINKEDIN: ContentType.POST,
    }
    return mapping.get(platform, ContentType.POST)


def _generate_hashtags(topic: str, platform: Platform) -> list[str]:
    """Generuje hashtagi zoptymalizowane per platforma."""
    base_tags = {
        "youtube": ["#zarabianie", "#AI", "#biznes", "#porady", "#2027"],
        "instagram": ["#motywacja", "#quiz", "#wiedza", "#ciekawostki", "#polska"],
        "tiktok": ["#fyp", "#viral", "#ciekawostki", "#tech", "#szok"],
        "linkedin": ["#biznes", "#AI", "#marketing", "#rozwój", "#technologia"],
    }

    platform_key = {
        Platform.YOUTUBE_LONGFORM: "youtube",
        Platform.YOUTUBE_SHORTS: "youtube",
        Platform.INSTAGRAM: "instagram",
        Platform.TIKTOK: "tiktok",
        Platform.LINKEDIN: "linkedin",
    }.get(platform, "youtube")

    return base_tags.get(platform_key, ["#viral"])[:5]


def _estimate_rpm(platform: Platform) -> float:
    """Szacowane RPM (EUR) per platforma na podstawie danych rynkowych."""
    rpm = {
        Platform.YOUTUBE_LONGFORM: 4.5,
        Platform.YOUTUBE_SHORTS: 0.3,
        Platform.INSTAGRAM: 1.5,
        Platform.TIKTOK: 0.4,
        Platform.LINKEDIN: 10.0,
    }
    return rpm.get(platform, 2.0)


def _estimate_views(platform: Platform) -> int:
    """Szacowana dzienna liczba wyświetleń dla nowego konta (po 4 tyg.)."""
    views = {
        Platform.YOUTUBE_LONGFORM: 3000,
        Platform.YOUTUBE_SHORTS: 15000,
        Platform.INSTAGRAM: 2000,
        Platform.TIKTOK: 5000,
        Platform.LINKEDIN: 800,
    }
    return views.get(platform, 1000)


def calculate_weekly_revenue(schedule: list[ContentPiece]) -> dict:
    """Kalkulacja przychodu na podstawie harmonogramu."""
    total = 0.0
    by_platform = {}

    for piece in schedule:
        revenue = (piece.rmp_estimate * piece.views_estimate) / 1000
        total += revenue
        platform_name = piece.platform.value
        by_platform[platform_name] = by_platform.get(platform_name, 0) + revenue

    return {
        "total_eur": round(total, 2),
        "daily_avg_eur": round(total / 7, 2),
        "by_platform": by_platform,
    }


# ============================================================
# QUIZ GENERATOR
# ============================================================
SAMPLE_QUIZZES = [
    {
        "title": "Jakim typem osobowości jesteś?",
        "questions": [
            {"q": "W wolnym czasie wolisz:", "a": ["Czytać książkę", "Spotkać się ze znajomymi", "Uprawiać sport", "Oglądać seriale"]},
            {"q": "Co najbardziej Cię motywuje?", "a": ["Pieniądze", "Uznanie innych", "Rozwój osobisty", "Pomaganie innym"]},
        ]
    },
    {
        "title": "Czy masz IQ geniusza?",
        "questions": [
            {"q": "Ile to 15 × 14?", "a": ["190", "210", "200", "220"]},
            {"q": "Który rok jest przestępny?", "a": ["2023", "2024", "2025", "2026"]},
        ]
    },
]


def generate_quiz_batch(count: int = 5) -> list[dict]:
    """Generuje nowe quizy (w produkcyjne integracja z LLM)."""
    # Placeholder – w produkcji: zapytanie do OpenAI API
    return random.sample(SAMPLE_QUIZZES, min(count, len(SAMPLE_QUIZZES)))


if __name__ == "__main__":
    # Test: generowanie harmonogramu na najbliższy tydzień
    today = datetime.now()
    next_monday = today + timedelta(days=(7 - today.weekday()))
    schedule = generate_weekly_schedule(next_monday)

    print(f"\n📅 Harmonogram publikacji: tydzień od {next_monday.strftime('%d.%m.%Y')}")
    print("=" * 80)
    for piece in schedule:
        print(f"  [{piece.platform.value}] {piece.scheduled_at:%a %H:%M} | {piece.title} | RPM ~{piece.rmp_estimate}")

    revenue = calculate_weekly_revenue(schedule)
    print(f"\n💰 Szacowany przychód: {revenue['total_eur']} EUR/tydz. ({revenue['daily_avg_eur']} EUR/dzień)")
    for plat, rev in revenue["by_platform"].items():
        print(f"   {plat}: {rev:.2f} EUR")

import sys

from .workflow import MEME_STYLES, build_city_reports, create_awareness_meme


def main():
    sys.stdout.reconfigure(encoding="utf-8")

    print("\n" + "=" * 60)
    print("SOCIAL IMPACT CREW")
    print("AI-Powered Weather, Pollution & Tanglish Meme Generator")
    print("=" * 60)

    city = input("\nEnter City Name: ").strip().title()

    print("\nChoose Meme Style")
    print("-" * 25)
    print("1. Funny")
    print("2. Savage")
    print("3. Motivational")
    print("4. Instagram")

    choice = input("\nEnter your choice (1-4): ").strip()
    meme_style = MEME_STYLES.get(choice, "Funny")

    reports = build_city_reports(city)

    if reports is None:
        print("\nCity not found.")
        return 1

    print("\n" + "=" * 60)
    print(reports["weather_report"])
    print("=" * 60)
    print(reports["pollution_report"])

    result = create_awareness_meme(
        reports["weather_report"],
        reports["pollution_report"],
        meme_style,
    )

    print("=" * 60)
    print("TANGGLISH AWARENESS MEME")
    print("=" * 60)
    print(result)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())


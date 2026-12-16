"""Audits a household's weekly waste by category, estimates compostable and recyclable shares, and scores segregation quality.
Pure standard library. Run directly for a demo - no input needed.
Author: Shabd Vyas - AI Engineer | https://shabdvyas.in
"""
from dataclasses import dataclass


@dataclass
class Entry:
    """One row of demo data for Household Waste Segregation Auditor."""
    label: str
    kg_per_week: float
    segregated_pct: float
    note: str


DATA = [
    Entry('Kitchen wet waste', 6.5, 90, 'vegetable peels'),
    Entry('Paper and cardboard', 2.2, 80, 'newspapers, boxes'),
    Entry('Plastic packaging', 1.8, 60, 'wrappers and bottles'),
    Entry('Glass', 0.7, 95, 'jars returned'),
    Entry('Metal cans', 0.5, 85, 'sold to kabadiwala'),
    Entry('E-waste', 0.3, 40, 'old cables, batteries'),
]


def score(entry):
    """Combine both metrics into one comparable score."""
    return round(entry.kg_per_week * 0.6 + entry.segregated_pct * 1.4, 2)


def analyse(entries):
    """Return totals, averages and extremes for the dataset."""
    total_a = sum(e.kg_per_week for e in entries)
    total_b = sum(e.segregated_pct for e in entries)
    ranked = sorted(entries, key=score, reverse=True)
    return {
        "count": len(entries),
        "total_kg_per_week": round(total_a, 2),
        "total_segregated_pct": round(total_b, 2),
        "average_kg_per_week": round(total_a / len(entries), 2),
        "average_segregated_pct": round(total_b / len(entries), 2),
        "best": ranked[0],
        "lowest": ranked[-1],
        "ranked": ranked,
    }


def verdict(value, average):
    """Classify a value against the dataset average."""
    if value >= average * 1.25:
        return "well above average"
    if value >= average:
        return "above average"
    if value >= average * 0.75:
        return "slightly below average"
    return "needs attention"


def recommendations(stats):
    """Build practical next-step advice from the analysis."""
    tips = ['Keep three bins: wet, dry, hazardous.', 'Rinse plastic before recycling.', 'Compost kitchen waste at home.']
    best = stats["best"]
    advice = [f"Strongest entry: {best.label} ({best.note})."]
    advice.extend(tips)
    advice.append(
        f"Average kg_per_week is {stats['average_kg_per_week']}; "
        "focus first on entries marked 'needs attention'."
    )
    return advice


def format_table(entries, average_a):
    """Render entries as a clean fixed-width table."""
    lines = [
        f"{'Item':<38} {'kg_per_week':>12} {'segregated_pct':>12}  Verdict",
        "-" * 92,
    ]
    for e in entries:
        lines.append(
            f"{e.label:<38} {e.kg_per_week:>12} {e.segregated_pct:>12}  "
            f"{verdict(e.kg_per_week, average_a)} - {e.note}"
        )
    return "\n".join(lines)


def main():
    print("=" * 92)
    print("Household Waste Segregation Auditor")
    print("Audit home waste segregation and estimate compost and recycling")
    print("=" * 92)
    stats = analyse(DATA)
    print(format_table(stats["ranked"], stats["average_kg_per_week"]))
    print()
    print(f"Entries analysed : {stats['count']}")
    print(f"Total kg_per_week   : {stats['total_kg_per_week']}")
    print(f"Total segregated_pct: {stats['total_segregated_pct']}")
    print(f"Average kg_per_week : {stats['average_kg_per_week']}")
    print(f"Best             : {stats['best'].label}")
    print(f"Lowest           : {stats['lowest'].label}")
    print()
    print("Recommendations:")
    for i, tip in enumerate(recommendations(stats), 1):
        print(f"  {i}. {tip}")
    print()
    print("Author: Shabd Vyas - AI Engineer | https://shabdvyas.in")


if __name__ == "__main__":
    main()

"""Create privacy-conscious aggregate summaries from the Markdown field records."""

import csv
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "analysis" / "results"

FACTOR_ITEMS = {
    "Perceived usefulness": ["PU1", "PU2", "PU3", "PU4"],
    "Affordability": ["AF1", "AF2", "AF3", "AF4"],
    "Digital skills": ["DS1", "DS2", "DS3", "DS4"],
    "Infrastructure reliability": ["IR1", "IR2", "IR3"],
    "Security concerns": ["SC1", "SC2", "SC3"],
    "Technical support": ["TS1", "TS2", "TS3"],
}
REVERSE_CODED = {"AF4", "IR2", "IR3", "SC1", "SC3", "TS3"}

REPORTING_GROUPS = {
    1: ("Role", {
        "Owner and Manager": "Owner-manager",
        "Owner": "Owner or manager",
        "Manager": "Owner or manager",
    }),
    2: ("Age group", {}),
    3: ("Education", {
        "No formal education": "Secondary or below",
        "Primary school": "Secondary or below",
        "Secondary / High school": "Secondary or below",
        "TVET / Diploma": "Post-secondary",
        "Bachelor's degree": "Post-secondary",
        "Master's degree or above": "Post-secondary",
    }),
    4: ("Location", {
        "Ayat": "Ayat",
        "Kara": "Kara",
        "Merkato": "Other selected locations combined",
        "Atena Tera": "Other selected locations combined",
    }),
    5: ("Business sector", {
        "Clothing / Electronics / Accessories": "Clothing / electronics / accessories",
        "Cafe / Restaurant / Food service": "Other sectors combined",
        "Retail shop / Minimarket": "Other sectors combined",
        "Wholesale / Trading": "Other sectors combined",
        "Rental business": "Other sectors combined",
        "Curtain shop": "Other sectors combined",
    }),
    6: ("Years operating", {
        "Less than 1 year": "Up to 3 years",
        "1–3 years": "Up to 3 years",
        "4–6 years": "4 or more years",
        "More than 6 years": "4 or more years",
    }),
    7: ("Workforce size", {
        "1 (Self-employed)": "1–5 people",
        "2–5 employees": "1–5 people",
        "6–10 employees": "6 or more people",
        "11–20 employees": "6 or more people",
        "More than 20": "6 or more people",
    }),
}

ADOPTION_QUESTIONS = {
    9: "Digital payment adoption",
    10: "Digital payment platforms",
    11: "Digital payment share",
    12: "Business social-media adoption",
    13: "Business social-media platforms",
    14: "Business social-media uses",
    15: "Record-keeping method",
    16: "Digital record-keeping tools",
    17: "Record update frequency",
}
ADOPTION_GROUPS = {
    10: {
        "Other bank mobile apps": "Other digital payment platforms",
        "POS machine": "Other digital payment platforms",
    },
    11: {
        "Less than 25%": "Up to 50%",
        "25%–50%": "Up to 50%",
        "51%–75%": "More than 50%",
        "More than 75%": "More than 50%",
    },
    13: {
        "Facebook": "Facebook / Instagram",
        "Instagram": "Facebook / Instagram",
    },
    14: {
        "Answering customer questions": "Other social-media uses combined",
        "Running paid advertisements": "Other social-media uses combined",
    },
    15: {
        "Both paper and digital tools": "Uses digital record-keeping",
        "Digital tools only": "Uses digital record-keeping",
        "Mental tracking / No written records": "No digital record-keeping",
        "Paper notebook only": "No digital record-keeping",
    },
    16: {
        "Accounting software": "Other digital record-keeping tools combined",
        "Mobile bookkeeping app": "Other digital record-keeping tools combined",
        "POS / Sales tracking software": "Other digital record-keeping tools combined",
    },
    17: {
        "Daily": "Daily to monthly",
        "Weekly": "Daily to monthly",
        "Monthly": "Daily to monthly",
    },
}


def normalize_value(value):
    value = value.strip()
    if not value:
        return "Missing"
    return "; ".join(part.strip() for part in value.split(";"))


def write_csv(path, headers, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(headers)
        writer.writerows(rows)


def parse_markdown_record(path):
    text = path.read_text(encoding="utf-8")
    record = {}

    profile_patterns = {
        1: r"1\. Respondent Role:\s*(.+)",
        2: r"2\. Age Group:\s*(.+)",
        3: r"3\. Education Level:\s*(.+)",
        4: r"4\. Business Location:\s*(.+)",
        5: r"5\. Business Type:\s*(.+)",
        6: r"6\. Business Operating Age:\s*(.+)",
        7: r"7\. Workforce Size:\s*(.+)",
        8: r"8\. Tech Access:\s*(.+)",
    }
    for question_number, pattern in profile_patterns.items():
        match = re.search(pattern, text)
        if match:
            record[question_number] = match.group(1).strip()

    for question_number in range(1, 18):
        match = re.search(
            rf"\*\*{question_number}\.\s[^*]*:\*\*\s*(.+)",
            text,
        )
        if match:
            record[question_number] = match.group(1).strip()
        else:
            match = re.search(rf"Q{question_number}\s+[^:]*:\s*(.+)", text)
        if match:
            value = match.group(1).strip()
            if question_number in {10, 13, 14, 16}:
                value = value.replace(", ", "; ")
            record[question_number] = value

    factors = {}
    for item in {item for items in FACTOR_ITEMS.values() for item in items}:
        match = re.search(rf"\*\*{item}(?: \([^)]+\))?:\*\*\s*([1-5])", text)
        if match:
            factors[item] = int(match.group(1))
    record["factors"] = factors
    return record


def main():
    markdown_dir = ROOT / "data" / "raw-field-records"
    valid_rows = []
    for record_number in range(1, 22):
        record_path = markdown_dir / f"R-{record_number:02d}.md"
        if record_path.exists():
            valid_rows.append(parse_markdown_record(record_path))
    missing_records = [
        record_number
        for record_number in range(1, 22)
        if not (markdown_dir / f"R-{record_number:02d}.md").exists()
    ]
    if missing_records:
        raise ValueError(f"Missing field-record files: {missing_records}")
    if not valid_rows:
        raise ValueError("No survey field-record responses found")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    n = len(valid_rows)

    profile_rows = []
    for question_number, (title, category_map) in REPORTING_GROUPS.items():
        counts = Counter()
        for row in valid_rows:
            category = normalize_value(row.get(question_number, ""))
            category = category_map.get(category, category)
            counts[category] += 1
        low_count = 0
        for category, count in sorted(counts.items()):
            if count < 3:
                low_count += count
            else:
                profile_rows.append([title, category, count, round(100 * count / n, 1)])
        if low_count:
            profile_rows.append([title, "Small categories suppressed (n<3)", "", ""])
    write_csv(
        OUTPUT_DIR / "sample_profile.csv",
        ["Measure", "Reported category (small cells combined)", "n", "Percent"],
        profile_rows,
    )

    adoption_rows = []
    for question_number, title in ADOPTION_QUESTIONS.items():
        counts = Counter()
        for row in valid_rows:
            answer = normalize_value(row.get(question_number, ""))
            if question_number in {10, 13, 14, 16} and answer != "Not applicable":
                for part in answer.split(";"):
                    part = part.strip()
                    counts[ADOPTION_GROUPS.get(question_number, {}).get(part, part)] += 1
            else:
                category = ADOPTION_GROUPS.get(question_number, {}).get(answer, answer)
                counts[category] += 1
        low_count = 0
        for category, count in sorted(counts.items()):
            if count < 3:
                low_count += count
                continue
            adoption_rows.append([title, category, count, round(100 * count / n, 1)])
        if low_count:
            adoption_rows.append([title, "Small categories suppressed (n<3)", "", ""])
    write_csv(
        OUTPUT_DIR / "adoption_summary.csv",
        ["Measure", "Response category", "n", "Percent"],
        adoption_rows,
    )

    factor_rows = []
    for factor, items in FACTOR_ITEMS.items():
        item_scores = []
        for row in valid_rows:
            respondent_scores = []
            for item in items:
                score = row["factors"].get(item)
                if score is not None:
                    respondent_scores.append(6 - score if item in REVERSE_CODED else score)
            if respondent_scores:
                item_scores.extend(respondent_scores)
        factor_rows.append(
            [
                factor,
                len(item_scores),
                round(sum(item_scores) / len(item_scores), 2) if item_scores else "",
                "Higher scores indicate more favorable conditions after planned reverse coding.",
            ]
        )
    write_csv(
        OUTPUT_DIR / "factor_summary.csv",
        ["Factor", "Valid item responses", "Mean item score (1-5)", "Scoring note"],
        factor_rows,
    )

    association_groups = {
        "Business social-media use": (
            12,
            lambda answer: "Uses social media"
            if answer.startswith("Yes,")
            else "Does not use social media",
        ),
        "Digital record-keeping use": (
            15,
            lambda answer: "Uses digital record-keeping"
            if answer in {"Both paper and digital tools", "Digital tools only"}
            else "Does not use digital record-keeping",
        ),
    }
    association_rows = []
    for measure, (question_number, group_function) in association_groups.items():
        group_scores = {}
        for row in valid_rows:
            group = group_function(normalize_value(row.get(question_number, "")))
            group_scores.setdefault(group, {factor: [] for factor in FACTOR_ITEMS})
            for factor, items in FACTOR_ITEMS.items():
                scores = []
                for item in items:
                    score = row["factors"].get(item)
                    if score is not None:
                        scores.append(6 - score if item in REVERSE_CODED else score)
                if scores:
                    group_scores[group][factor].append(sum(scores) / len(scores))
        for group, factors in sorted(group_scores.items()):
            group_size = len(next(iter(factors.values())))
            for factor, scores in factors.items():
                association_rows.append(
                    [
                        measure,
                        group,
                        group_size,
                        factor,
                        round(sum(scores) / len(scores), 2) if scores else "",
                        "Descriptive comparison only; not causal.",
                    ]
                )
    write_csv(
        OUTPUT_DIR / "factor_by_adoption.csv",
        ["Adoption measure", "Group", "n", "Factor", "Mean score (1-5)", "Interpretation"],
        association_rows,
    )

    print(f"Survey field records analyzed: {n} of 21")
    print(f"Aggregate outputs written to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()

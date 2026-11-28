import argparse
import json
import re
from pathlib import Path

FIXTURES = Path(__file__).parent / "fixtures"
DOCUMENTS = ("api-errors.md", "data-quality.md", "release-checks.md")
STOP_WORDS = {"a", "an", "and", "in", "of", "the", "to", "with"}


def words(text: str) -> set[str]:
    return set(re.findall(r"[a-z][a-z0-9-]*", text.lower())) - STOP_WORDS


def retrieve(query: str, limit: int = 3) -> list[dict]:
    if len(query) > 160 or not 1 <= limit <= len(DOCUMENTS):
        raise ValueError("Use a query of up to 160 characters and a limit from 1 to 3")
    query_terms = words(query)
    results = []
    for name in DOCUMENTS:
        title, body = (FIXTURES / name).read_text(encoding="utf-8").split("\n", 1)
        title = title.removeprefix("# ")
        matches = query_terms & words(body + " " + title)
        if matches:
            results.append({"source": name, "title": title, "terms": sorted(matches), "score": len(matches)})
    return sorted(results, key=lambda result: (-result["score"], result["source"]))[:limit]


def main() -> None:
    parser = argparse.ArgumentParser(description="Search the bundled fictional support notes")
    parser.add_argument("query")
    parser.add_argument("--limit", type=int, choices=range(1, 4), default=3)
    args = parser.parse_args()
    try:
        results = retrieve(args.query, args.limit)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()

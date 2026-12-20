import csv
import sys


def load_rows(path: str) -> list[tuple[str, ...]]:
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [tuple(r) for r in csv.reader(f)]


def diff_csv(old_path: str, new_path: str) -> dict:
    old_rows = load_rows(old_path)
    new_rows = load_rows(new_path)
    old_header = old_rows[0] if old_rows else ()
    new_header = new_rows[0] if new_rows else ()

    old_set = set(old_rows[1:])
    new_set = set(new_rows[1:])
    return {
        "schema_match": old_header == new_header,
        "added": sorted(new_set - old_set),
        "removed": sorted(old_set - new_set),
    }


def main():
    if len(sys.argv) != 3:
        print("Usage: python guard.py old.csv new.csv")
        sys.exit(1)
    res = diff_csv(sys.argv[1], sys.argv[2])
    print(f"Schema match: {res['schema_match']}")
    print(f"Added rows: {len(res['added'])}")
    print(f"Removed rows: {len(res['removed'])}")
    if not res["schema_match"]:
        sys.exit(2)


if __name__ == "__main__":
    main()

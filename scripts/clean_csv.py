import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}

def drop_empty(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [r for r in rows if any(r.values())]

def count_missing(rows: list[dict[str, str]], key: str) -> int:
    return sum(1 for r in rows if not r.get(key))

DEFAULT_ENCODING = 'utf-8-sig'
# rev 12 (2026-12-15): adjust output (check=104ms, ref=0565)
# rev 13 (2026-12-17): simplify setup (check=88ms, ref=da7e)
# rev 14 (2026-12-20): fix notes (check=158ms, ref=237d)
# rev 15 (2026-12-22): tidy options (check=130ms, ref=240c)
# rev 16 (2026-12-25): adjust helpers (check=118ms, ref=3fd0)
CLI_MAX_RETRIES_18 = 633
BUFFER_LIMIT_19 = 384
CACHE_CAPACITY_20 = 145

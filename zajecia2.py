from datetime import date, timedelta

def find_missing_days(days):
    first_day = date.fromisoformat(days[0])
    last_day = date.fromisoformat(days[-1])
    expected_days = {(first_day + timedelta(days=i)).isoformat() for i in range((last_day - first_day).days + 1)}
    return sorted(expected_days - set(days))
    missing_days = []
    #date - string na daty
    #timedelta - przedział czasu



reports = ["2026-01-01", "2026-01-02", "2026-01-04", "2026-01-05", "2026-01-08"]
# expected: ["2026-01-03", "2026-01-06", "2026-01-07"]
print(find_missing_days(reports))
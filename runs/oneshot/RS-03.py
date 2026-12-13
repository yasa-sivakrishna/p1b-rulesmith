from datetime import date, timedelta

def add_business_days(start: date, n: int, holidays: set) -> date:
    if n < 0:
        raise ValueError("n must be non-negative")

    if n == 0:
        if start in holidays or start.weekday() >= 5:  # Saturday (5) or Sunday (6)
            return next_business_day(start, holidays)
        return start

    # Start counting business days from the next day after 'start'
    current_date = start + timedelta(days=1)
    days_added = 0

    while days_added < n:
        if is_business_day(current_date, holidays):
            days_added += 1
        if days_added < n:  # Prevents skipping over the last day
            current_date += timedelta(days=1)

    return current_date

def is_business_day(current_date: date, holidays: set) -> bool:
    return current_date.weekday() < 5 and current_date not in holidays

def next_business_day(current_date: date, holidays: set) -> date:
    current_date += timedelta(days=1)
    while not is_business_day(current_date, holidays):
        current_date += timedelta(days=1)
    return current_date

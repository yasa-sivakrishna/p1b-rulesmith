from datetime import datetime, date, timedelta, timezone

def wire_value_date(submitted_at: datetime, holidays: set) -> date:
    # Ensure submitted_at is in UTC
    if submitted_at.tzinfo is None or submitted_at.tzinfo.utcoffset(submitted_at) is None:
        raise ValueError("submitted_at must be a timezone-aware datetime in UTC.")
    
    # Define the New York time offset and calculate the current time in New York
    new_york_offset = timedelta(hours=-5)  # Standard time offset for New York
    cutoff_time_utc = datetime.combine(submitted_at.date(), datetime.min.time(), tzinfo=timezone.utc) + timedelta(hours=17)

    # Convert submitted_at to New York time
    submitted_at_ny = submitted_at + (new_york_offset if submitted_at.dst() is None else new_york_offset + timedelta(hours=1))

    # Get the New York date
    ny_date = submitted_at_ny.date()
    
    # Check if it's a business day and before cutoff
    if submitted_at_ny < cutoff_time_utc and submitted_at_ny.weekday() < 5 and ny_date not in holidays:
        return ny_date
    
    # Move to the next business day
    next_business_day = ny_date + timedelta(days=1)

    # Skip weekends and holidays
    while next_business_day.weekday() >= 5 or next_business_day in holidays:
        next_business_day += timedelta(days=1)

    return next_business_day

# Example usage:
if __name__ == "__main__":
    print(wire_value_date(datetime(2026, 11, 25, 21, 30, tzinfo=timezone.utc), {date(2026, 11, 26)}))  # Output: date(2026, 11, 25)
    print(wire_value_date(datetime(2026, 11, 25, 22, 0, tzinfo=timezone.utc), {date(2026, 11, 26)}))  # Output: date(2026, 11, 27)
    print(wire_value_date(datetime(2026, 11, 28, 15, 0, tzinfo=timezone.utc), set()))  # Output: date(2026, 11, 30)

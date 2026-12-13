from datetime import datetime, date, timedelta, timezone
import pytz

def wire_value_date(submitted_at: datetime, holidays: set) -> date:
    # Define New York time zone
    ny_tz = pytz.timezone('America/New_York')

    # Convert submitted_at to New York time
    ny_time = submitted_at.astimezone(ny_tz)

    # Check if the submitted date is a holiday or weekend
    if ny_time.weekday() < 5 and ny_time.date() not in holidays:  # 0-4 are Mon-Fri
        # Before cutoff
        if ny_time.time() < datetime.time(ny_tz.localize(datetime.strptime("17:00:00", "%H:%M:%S"))):
            return ny_time.date()

    # If we reach here, it means we either missed the cutoff or it's a non-business day
    # Move to the next business day
    next_day = ny_time.date() + timedelta(days=1)

    # Loop to find the next business day
    while next_day.weekday() >= 5 or next_day in holidays:  # 5-6 are Sat-Sun
        next_day += timedelta(days=1)

    return next_day

# Example test cases
if __name__ == "__main__":
    print(wire_value_date(datetime(2026, 11, 25, 21, 30, tzinfo=timezone.utc), {date(2026, 11, 26)}))
    print(wire_value_date(datetime(2026, 11, 25, 22, 0, tzinfo=timezone.utc), {date(2026, 11, 26)}))
    print(wire_value_date(datetime(2026, 11, 28, 15, 0, tzinfo=timezone.utc), set()))

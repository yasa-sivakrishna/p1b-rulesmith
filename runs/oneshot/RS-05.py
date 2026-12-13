from decimal import Decimal
from datetime import date, timedelta

def investigation_deadline(notice_date: date, first_deposit_date, is_pos: bool, is_foreign: bool) -> date:
    # Determine the number of days for the deadline
    if first_deposit_date is None or (0 <= (notice_date - first_deposit_date).days <= 30) or is_pos or is_foreign:
        deadline_days = 90
    else:
        deadline_days = 45

    # Calculate the initial deadline
    deadline_date = notice_date + timedelta(days=deadline_days)

    # Check for weekends (Saturday and Sunday)
    while deadline_date.weekday() in (5, 6):  # 5 = Saturday, 6 = Sunday
        deadline_date += timedelta(days=1)

    # Return the final deadline date
    return deadline_date

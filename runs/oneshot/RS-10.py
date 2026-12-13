from decimal import Decimal
from datetime import datetime, timezone
import pytz

def atm_withdrawal_allowed(history: list, amount: Decimal, at: datetime) -> bool:
    # Rule 1: Check if amount is valid
    if amount <= 0 or amount % Decimal("20") != 0:
        return False

    # Convert UTC `at` to New York time
    new_york_tz = pytz.timezone('America/New_York')
    at_ny = at.astimezone(new_york_tz)

    # Initialize daily total
    daily_total = Decimal("0.00")

    # Check the history for withdrawals on the same New York date
    for timestamp, withdrawal_amount in history:
        withdrawal_time_ny = timestamp.astimezone(new_york_tz)
        if withdrawal_time_ny.date() == at_ny.date():
            daily_total += withdrawal_amount

    # Check if the total of approved withdrawals plus the new amount is within the daily limit
    if daily_total + amount <= Decimal("500.00"):
        return True

    return False

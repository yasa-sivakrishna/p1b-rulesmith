from decimal import Decimal
from datetime import date, timedelta

def chargeback_window_open(reason: str, transaction_date: date, dispute_date: date, expected_delivery_date=None) -> bool:
    # Rule 1: Validate reason
    valid_reasons = {"fraud", "not_received", "duplicate"}
    if reason not in valid_reasons:
        raise ValueError("Invalid reason for chargeback: {}".format(reason))
    
    # Rule 2: If dispute date is before transaction date, return False
    if dispute_date < transaction_date:
        return False
    
    # Calculate window based on reason
    if reason in {"fraud", "duplicate"}:
        # Rule 3: For fraud and duplicate, check 120 days
        return dispute_date <= (transaction_date + timedelta(days=120))
    
    elif reason == "not_received":
        # Rule 4: Determine chargeback window for not_received
        if expected_delivery_date and expected_delivery_date > transaction_date:
            window_start_date = expected_delivery_date
        else:
            window_start_date = transaction_date
        
        # Window can never be open for more than 540 days
        window_end_date = window_start_date + timedelta(days=540)

        return (window_start_date <= dispute_date <= window_end_date)

    return False  # Fallback for safety

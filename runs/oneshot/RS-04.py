from decimal import Decimal
from datetime import date, timedelta

def provisional_credit_deadline(notice_date: date, first_deposit_date: date, holidays: set) -> date:
    # Determine the number of business days to add based on whether the account is new
    if first_deposit_date is None or (notice_date - first_deposit_date).days > 30:
        business_days_to_add = 10
    else:
        business_days_to_add = 20
    
    # Initialize the end date as the notice date
    end_date = notice_date
    days_added = 0
    
    # Loop until we have added the required number of business days
    while days_added < business_days_to_add:
        # Move to the next day
        end_date += timedelta(days=1)
        
        # Check if the current end_date is a business day
        if is_business_day(end_date, holidays):
            days_added += 1
    
    return end_date

def is_business_day(check_date: date, holidays: set) -> bool:
    # Check if the date is a weekend (Saturday=5, Sunday=6)
    if check_date.weekday() in (5, 6):
        return False
    # Check if the date is a holiday
    if check_date in holidays:
        return False
    return True

from decimal import Decimal, ROUND_HALF_UP

def cd_early_withdrawal_penalty(principal: Decimal, annual_rate_percent: str, term_months: int, months_held: int) -> Decimal:
    # Step 1: Check if the CD is matured
    if months_held >= term_months:
        return Decimal("0.00")
    
    # Step 2: Determine the number of days for the penalty based on the term
    if term_months < 12:
        penalty_days = 90
    elif term_months <= 36:
        penalty_days = 180
    else:
        penalty_days = 365
    
    # Step 3: Calculate the penalty
    annual_rate = Decimal(annual_rate_percent)
    penalty = principal * (annual_rate / Decimal("100")) * (penalty_days / Decimal("365"))
    
    # Step 4: Round to two decimal places, rounding halves up
    penalty = penalty.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    
    return penalty

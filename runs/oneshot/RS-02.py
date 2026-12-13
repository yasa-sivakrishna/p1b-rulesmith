from decimal import Decimal

def late_fee(min_payment_due: Decimal, amount_paid: Decimal, days_late: int, late_in_prior_6_cycles: bool) -> Decimal:
    # Rule 1: No fee if days late is 0 or less
    if days_late <= 0:
        return Decimal("0.00")
    
    # Rule 2: No fee if min payment due is 0 or less
    if min_payment_due <= 0:
        return Decimal("0.00")
    
    # Rule 3: Calculate shortfall
    shortfall = min_payment_due - amount_paid
    
    # No fee if paid more than the minimum or shortfall is $1.00 or less
    if amount_paid > min_payment_due or shortfall <= Decimal("1.00"):
        return Decimal("0.00")
    
    # Determine the fee based on late status
    fee = Decimal("30.00")
    if late_in_prior_6_cycles:
        fee = Decimal("41.00")
    
    # Rule 5: The fee cannot exceed min_payment_due
    if fee > min_payment_due:
        return min_payment_due
    
    return fee.quantize(Decimal("0.00"))

# Example Test Cases
print(late_fee(Decimal("35.00"), Decimal("0.00"), 5, False))  # Expected: Decimal("30.00")
print(late_fee(Decimal("50.00"), Decimal("0.00"), 5, True))   # Expected: Decimal("41.00")
print(late_fee(Decimal("35.00"), Decimal("35.00"), 5, False)) # Expected: Decimal("0.00")

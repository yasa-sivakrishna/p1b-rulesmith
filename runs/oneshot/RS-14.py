from decimal import Decimal, ROUND_HALF_UP

def minimum_payment(new_balance: Decimal, interest_charged: Decimal, fees_charged: Decimal, past_due: Decimal) -> Decimal:
    if new_balance <= Decimal("0.00"):
        return Decimal("0.00")
    
    # Step 2: Calculate the initial minimum payment
    min_payment = (new_balance * Decimal("0.01")) + interest_charged + fees_charged
    
    # Step 3: Check if it is less than $35.00
    min_payment = max(min_payment, Decimal("35.00"))
    
    # Step 4: Add past due
    min_payment += past_due
    
    # Step 5: Ensure minimum payment does not exceed new balance
    if min_payment > new_balance:
        min_payment = new_balance
    
    # Step 6: Round to cents (half-up)
    return min_payment.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

# Example usage:
if __name__ == "__main__":
    print(minimum_payment(Decimal("1000.00"), Decimal("10.00"), Decimal("0.00"), Decimal("0.00")))  # -> Decimal("35.00")
    print(minimum_payment(Decimal("5000.00"), Decimal("60.00"), Decimal("40.00"), Decimal("0.00")))  # -> Decimal("150.00")
    print(minimum_payment(Decimal("20.00"), Decimal("0.00"), Decimal("0.00"), Decimal("0.00")))      # -> Decimal("20.00")

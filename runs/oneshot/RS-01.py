from decimal import Decimal, ROUND_UP

def foreign_transaction_fee(amount: Decimal, card_tier: str, is_atm: bool, merchant_country: str) -> Decimal:
    # Convert merchant country to uppercase to ensure case-insensitive comparison
    merchant_country = merchant_country.upper()
    
    # Rule 2: Fee is 0.00 if amount is zero or negative
    if amount <= Decimal("0.00"):
        return Decimal("0.00")
    
    # Rule 3: Fee is 0.00 if merchant country is US
    if merchant_country == "US":
        return Decimal("0.00")
    
    # Initialize fee variable
    fee = Decimal("0.00")
    
    # Rule 4 and 5: Calculate fee based on purchase type
    if is_atm:  # ATM withdrawal
        fee = Decimal("3.00") + (Decimal("0.01") * amount)
    else:  # Purchase
        if card_tier.lower() != "voyager":  # Check if the card is Voyager tier
            fee = Decimal("0.03") * amount
    
    # Round the fee to 2 decimal places, rounding halves up
    fee = fee.quantize(Decimal("0.01"), rounding=ROUND_UP)
    
    return fee

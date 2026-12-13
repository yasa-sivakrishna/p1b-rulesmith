from decimal import Decimal, ROUND_HALF_UP

def format_amount(amount: Decimal, currency: str) -> str:
    currency = currency.upper()
    currency_info = {
        "USD": 2,
        "EUR": 2,
        "GBP": 2,
        "INR": 2,
        "JPY": 0,
        "KRW": 0,
        "BHD": 3,
        "KWD": 3,
    }

    if currency not in currency_info:
        raise ValueError("Unsupported currency")

    decimal_places = currency_info[currency]
    amount = amount.quantize(Decimal('1.' + '0' * decimal_places), rounding=ROUND_HALF_UP)

    is_negative = amount < 0
    if amount == 0:
        is_negative = False

    # Handle decimal formatting
    if decimal_places > 0:
        amount_str = f"{abs(amount):,.{decimal_places}f}"
    else:
        amount_str = f"{abs(amount):,.0f}"

    # Format for Indian currency (INR)
    if currency == "INR":
        whole_part, fractional_part = amount_str.split(".") if '.' in amount_str else (amount_str, "")
        
        if len(whole_part) > 3:
            last_three_digits = whole_part[-3:]
            other_digits = whole_part[:-3]
            if other_digits:
                other_digits_grouped = [other_digits[i:i + 2] for i in range(len(other_digits) % 2, len(other_digits), 2)]
                grouped_whole = ','.join(other_digits_grouped) + ',' + last_three_digits
            else:
                grouped_whole = last_three_digits
            amount_str = grouped_whole + ('.' + fractional_part if fractional_part else '')
        else:
            amount_str = whole_part + ('.' + fractional_part if fractional_part else '')

    # Final formatting with currency
    formatted_amount = f"{'-' if is_negative else ''}{amount_str} {currency}"
    
    return formatted_amount.strip()

# Example usage:
print(format_amount(Decimal("1234.5"), "USD"))  # "1,234.50 USD"
print(format_amount(Decimal("1234.5"), "JPY"))  # "1,235 JPY"
print(format_amount(Decimal("1234567.891"), "INR"))  # "12,34,567.89 INR"

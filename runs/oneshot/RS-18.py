from decimal import Decimal, ROUND_HALF_UP

def format_amount(amount: Decimal, currency: str) -> str:
    currency = currency.upper()
    currency_info = {
        'USD': 2,
        'EUR': 2,
        'GBP': 2,
        'INR': 2,
        'JPY': 0,
        'KRW': 0,
        'BHD': 3,
        'KWD': 3,
    }
    
    if currency not in currency_info:
        raise ValueError(f"Unsupported currency: {currency}")

    decimal_places = currency_info[currency]
    # Rounding
    amount = amount.quantize(Decimal(10) ** -decimal_places, rounding=ROUND_HALF_UP)

    # Formatting amount
    if amount.is_zero():
        formatted_amount = "0"
    else:
        if decimal_places > 0:
            formatted_amount = f"{amount:,.{decimal_places}f}"
        else:
            formatted_amount = f"{amount:,.0f}"

    # Handle Indian grouping if the currency is INR
    if currency == 'INR' and decimal_places > 0:
        number_parts = formatted_amount.split('.')
        integer_part = number_parts[0]
        # Grouping for INR
        last_three_digits = integer_part[-3:]
        other_digits = integer_part[:-3]
        if other_digits:
            integer_part = ','.join(
                [other_digits[i:i+2] for i in range(0, len(other_digits), 2)]
            ) + ',' + last_three_digits
        formatted_amount = f"{integer_part}.{number_parts[1]}"

    formatted_amount += f" {currency}"
    return formatted_amount

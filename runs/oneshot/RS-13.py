from decimal import Decimal
from datetime import date

def round_up_total(transactions: list, year: int, month: int) -> Decimal:
    total_saved = Decimal('0.00')
    max_savings = Decimal('100.00')

    for transaction_date, amount in transactions:
        if transaction_date.year == year and transaction_date.month == month:
            if amount < 0:
                debit = abs(amount)
                rounded_up = (debit.to_integral_value() + Decimal('1.00'))  # round up to next whole dollar
                savings = rounded_up - debit
                
                total_saved += savings
                
                if total_saved > max_savings:
                    total_saved = max_savings  # cap the total saved

    return total_saved.quantize(Decimal('0.01'))

# Example tests
print(round_up_total([(date(2026, 11, 2), Decimal("-3.25")), (date(2026, 11, 3), Decimal("-4.00")), (date(2026, 11, 4), Decimal("-0.01"))], 2026, 11))  # -> Decimal("1.74")
print(round_up_total([(date(2026, 11, 2), Decimal("20.00"))], 2026, 11))  # -> Decimal("0.00")
print(round_up_total([], 2026, 11))  # -> Decimal("0.00")

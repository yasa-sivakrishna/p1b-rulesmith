from decimal import Decimal, ROUND_DOWN
from datetime import date

def cashback(transactions: list) -> Decimal:
    # Define cashback rates
    cashback_rates = {
        'dining': (Decimal('0.03'), Decimal('0.01'), Decimal('1500.00')),
        'grocery': (Decimal('0.02'), Decimal('0.00'), Decimal('0.00')),
    }

    def get_quarter(dt):
        return (dt.month - 1) // 3 + 1

    # Initialize a dictionary to store total spending per category per quarter
    net_spending = {}
    
    for transaction_date, category, amount in transactions:
        year = transaction_date.year
        quarter = get_quarter(transaction_date)
        net_key = (year, quarter, category.lower())
        
        if net_key not in net_spending:
            net_spending[net_key] = Decimal('0.00')
        
        net_spending[net_key] += amount

    total_cashback = Decimal('0.00')

    for (year, quarter, category), net_amount in net_spending.items():
        if net_amount > 0:
            rate_info = cashback_rates.get(category, (Decimal('0.01'), Decimal('0.00'), Decimal('0.00')))
            primary_rate, secondary_rate, threshold = rate_info
            
            if category == 'dining':
                if net_amount <= threshold:
                    total_cashback += net_amount * primary_rate
                else:
                    total_cashback += threshold * primary_rate
                    total_cashback += (net_amount - threshold) * secondary_rate
            else:
                total_cashback += net_amount * primary_rate

    # Truncate to two decimal places
    total_cashback = total_cashback.quantize(Decimal('0.01'), rounding=ROUND_DOWN)

    return total_cashback

# Example usage
if __name__ == "__main__":
    print(cashback([(date(2026, 11, 1), "dining", Decimal("100.00")), 
                     (date(2026, 11, 2), "grocery", Decimal("50.00")), 
                     (date(2026, 11, 3), "fuel", Decimal("20.00"))]))  # -> Decimal("4.20")

    print(cashback([(date(2026, 11, 1), "dining", Decimal("2000.00"))]))  # -> Decimal("50.00")

    print(cashback([]))  # -> Decimal("0.00")

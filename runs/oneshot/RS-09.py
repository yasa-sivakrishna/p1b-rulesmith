from decimal import Decimal
from datetime import date

def overdraft_fees(opening_balance: Decimal, transactions: list) -> Decimal:
    total_fees = Decimal("0.00")
    current_balance = opening_balance
    daily_fees = {}
    
    for transaction in transactions:
        trans_date = transaction["date"]
        amount = transaction["amount"]
        
        # Update the balance with the transaction
        current_balance += amount
        
        # If it's a debit transaction
        if amount < 0:
            # Check if fees apply
            if current_balance < Decimal("-5.00") and abs(amount) >= Decimal("5.00"):
                # Initialize the daily fee count if it doesn't exist
                if trans_date not in daily_fees:
                    daily_fees[trans_date] = 0
                    
                # Only apply a fee if we haven't reached the max for the day
                if daily_fees[trans_date] < 3:
                    total_fees += Decimal("35.00")
                    daily_fees[trans_date] += 1
    
    # Return the total fees as a Decimal with two decimal places
    return total_fees.quantize(Decimal("0.01"))

# Example use:
if __name__ == "__main__":
    print(overdraft_fees(Decimal("100.00"), [{"date": date(2026, 11, 25), "amount": Decimal("-50.00")}, {"date": date(2026, 11, 25), "amount": Decimal("-60.00")}, {"date": date(2026, 11, 25), "amount": Decimal("-2.00")}, {"date": date(2026, 11, 25), "amount": Decimal("-10.00")}]))  # -> Decimal("70.00")
    print(overdraft_fees(Decimal("100.00"), [{"date": date(2026, 11, 25), "amount": Decimal("40.00")}, {"date": date(2026, 11, 25), "amount": Decimal("-20.00")}]))  # -> Decimal("0.00")
    print(overdraft_fees(Decimal("0.00"), [{"date": date(2026, 11, 25), "amount": Decimal("-5.00")}]))  # -> Decimal("0.00")

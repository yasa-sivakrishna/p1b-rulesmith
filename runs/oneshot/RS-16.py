from decimal import Decimal

def allocate_payment(payment: Decimal, min_payment: Decimal, balances: list) -> dict:
    allocation = {balance['name']: Decimal('0.00') for balance in balances}
    allocation['overpayment'] = Decimal('0.00')

    if payment < min_payment:
        payment_to_allocate = payment
    else:
        payment_to_allocate = min_payment

    # Sort balances by APR ascending for the minimum payment allocation
    min_payment_balances = sorted(balances, key=lambda x: (x['apr'], balances.index(x)))
    
    # Allocate payment up to min_payment
    for balance in min_payment_balances:
        if payment_to_allocate <= 0:
            break
        available_balance = balance['balance'] - allocation[balance['name']]
        if available_balance > 0:
            to_allocate = min(payment_to_allocate, available_balance)
            allocation[balance['name']] += to_allocate
            payment_to_allocate -= to_allocate

    # Allocate remaining payment above min_payment
    if payment > min_payment:
        remaining_payment = payment - min_payment
        # Sort balances by APR descending for the remaining payment allocation
        max_payment_balances = sorted(balances, key=lambda x: (-x['apr'], balances.index(x)))
        
        for balance in max_payment_balances:
            if remaining_payment <= 0:
                break
            available_balance = balance['balance'] - allocation[balance['name']]
            if available_balance > 0:
                to_allocate = min(remaining_payment, available_balance)
                allocation[balance['name']] += to_allocate
                remaining_payment -= to_allocate
                
    # Calculate any overpayment
    allocation['overpayment'] = max(payment - sum(allocation[balance['name']] for balance in balances), Decimal('0.00'))

    return allocation

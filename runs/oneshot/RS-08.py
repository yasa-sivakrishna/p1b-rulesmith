from decimal import Decimal, ROUND_HALF_UP

def annual_interest(balance: Decimal, tiers: list) -> Decimal:
    if balance <= 0:
        return Decimal("0.00")

    # Sort tiers by upper_bound, with None last
    sorted_tiers = sorted(tiers, key=lambda x: (x[0] is None, x[0]))

    total_interest = Decimal("0.00")
    previous_upper_bound = Decimal("0.00")

    for upper_bound, rate_percent in sorted_tiers:
        if upper_bound is None or balance > previous_upper_bound:
            # Determine the effective upper bound for the current tier
            effective_upper_bound = upper_bound if upper_bound is not None else balance

            # Calculate the amount in this tier
            amount_in_tier = min(effective_upper_bound - previous_upper_bound, balance - previous_upper_bound)

            # Calculate interest for this tier
            if amount_in_tier > 0:
                rate = Decimal(rate_percent) / Decimal("100")
                total_interest += amount_in_tier * rate

            previous_upper_bound = effective_upper_bound

    # Round the final total interest to two decimal places
    total_interest = total_interest.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return total_interest

# Example usage
if __name__ == "__main__":
    print(annual_interest(Decimal("5000"), [(Decimal("10000"), "1.00"), (Decimal("50000"), "2.00"), (None, "3.00")]))
    print(annual_interest(Decimal("60000"), [(Decimal("10000"), "1.00"), (Decimal("50000"), "2.00"), (None, "3.00")]))
    print(annual_interest(Decimal("0"), [(Decimal("10000"), "1.00"), (Decimal("50000"), "2.00"), (None, "3.00")]))

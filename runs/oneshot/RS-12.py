from decimal import Decimal
from datetime import datetime, timezone
from itertools import combinations

def velocity_flags(txns: list) -> list:
    v1_triggered = False
    v2_triggered = False
    
    # Check for V1: three or more "cnp" transactions in 10 minutes over $1,000
    cnp_txns = [txn for txn in txns if txn["channel"] == "cnp"]
    cnp_txns.sort(key=lambda x: x["ts"])  # Sort by timestamp

    for i in range(len(cnp_txns)):
        total_amount = Decimal("0.00")
        count = 0
        
        for j in range(i, len(cnp_txns)):
            time_diff = (cnp_txns[j]["ts"] - cnp_txns[i]["ts"]).total_seconds() / 60
            if time_diff <= 10:
                total_amount += cnp_txns[j]["amount"]
                count += 1
                if count >= 3 and total_amount > Decimal("1000.00"):
                    v1_triggered = True
                    break
            else:
                break  # No need to check further, as the list is sorted by time

    # Check for V2: two "cp" transactions in different countries within 60 minutes
    cp_txns = [txn for txn in txns if txn["channel"] == "cp"]
    
    for txn1, txn2 in combinations(cp_txns, 2):
        time_diff = (txn2["ts"] - txn1["ts"]).total_seconds() / 60
        if time_diff <= 60 and txn1["country"].lower() != txn2["country"].lower():
            v2_triggered = True
            break

    result = []
    if v1_triggered:
        result.append("V1")
    if v2_triggered:
        result.append("V2")
    
    return sorted(result)

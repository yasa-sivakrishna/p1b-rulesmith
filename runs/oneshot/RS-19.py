from datetime import date

def dormancy_status(account_opened: date, events: list, today: date) -> str:
    # Filter out system events and dates in the future
    customer_initiated_events = [
        event_date for event_date, event_type in events
        if event_date <= today and event_type in {"deposit", "withdrawal", "transfer", "login", "contact"}
    ]

    # Determine the last activity date
    last_activity = max(customer_initiated_events, default=account_opened)

    # Calculate days inactive
    days_inactive = (today - last_activity).days

    if days_inactive >= 1095:
        return "escheat_review"
    elif days_inactive >= 365:
        return "dormant"
    else:
        return "active"

import re

def validate_iban(iban: str) -> bool:
    # List of valid country codes with their respective lengths
    valid_countries = {
        'GB': 22, 'DE': 22, 'FR': 27, 'ES': 24,
        'IT': 27, 'NL': 18, 'IE': 22, 'CH': 21,
        'AE': 23, 'SA': 24
    }
    
    # Step 1: Clean the IBAN
    if not isinstance(iban, str):
        return False

    iban = iban.replace(" ", "").upper()

    # Step 2: Check for allowed characters
    if not re.match(r'^[A-Z0-9]+$', iban):
        return False

    # Step 3: Validate country and length
    country_code = iban[:2]
    if country_code not in valid_countries or len(iban) != valid_countries[country_code]:
        return False

    # Step 4: Check if 3rd and 4th characters are digits
    if not iban[2:4].isdigit():
        return False

    # Step 5: Rearrange the IBAN
    rearranged_iban = iban[4:] + iban[:4]

    # Step 6: Replace letters with digits
    numeric_iban = ''
    for char in rearranged_iban:
        if char.isdigit():
            numeric_iban += char
        else:
            numeric_iban += str(ord(char) - 55)  # A=10, B=11, ..., Z=35

    # Step 7: Check if the numerical value mod 97 equals 1
    if int(numeric_iban) % 97 == 1:
        return True

    return False

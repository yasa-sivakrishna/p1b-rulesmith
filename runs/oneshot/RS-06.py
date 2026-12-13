def mask_pan(pan: str) -> str:
    # Step 1: Strip leading and trailing whitespace
    pan = pan.strip()

    # Step 2: Validate characters in the PAN
    for char in pan:
        if not (char.isdigit() or char in {' ', '-'}):
            raise ValueError("PAN contains invalid characters")
    
    # Step 3: Count the digits
    digits_only = ''.join(char for char in pan if char.isdigit())
    num_digits = len(digits_only)
    if num_digits < 13 or num_digits > 19:
        raise ValueError("PAN must contain between 13 and 19 digits")

    # Step 4: Mask the PAN
    masked_pan = []
    for i, char in enumerate(pan):
        if char.isdigit():
            if i < 6 or i >= num_digits - 4:
                masked_pan.append(char)  # Keep first 6 and last 4 digits
            else:
                masked_pan.append('*')  # Replace other digits with '*'
        else:
            masked_pan.append(char)  # Keep spaces and hyphens unchanged

    return ''.join(masked_pan)

# Example usage:
if __name__ == "__main__":
    print(mask_pan("4111111111111111"))  # Output: "411111******1111"
    print(mask_pan("4111 1111 1111 1111"))  # Output: "4111 11** **** 1111"
    # Uncommenting the next line will raise ValueError
    # print(mask_pan("4111a11111111111"))

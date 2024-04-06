import sys
import re

def hex_string_to_decimal(hex_string):
    hex_pattern = r"^(0x)([0-9a-fA-F]{1,})$"
    match = re.search(hex_pattern, hex_string)
    if not hex_string or not match:
        raise ValueError("Invalid hexadecimal string")

    num_part_string = match.group(2)
    decimal_value = 0
    power = len(num_part_string) - 1 

    for char in num_part_string:
        if char.isalpha():
            digit_value = ord(char) - (ord('A') if char.isupper() else ord('a'))
            digit_value += 10
        else:
            digit_value = ord(char) - ord('0')
        decimal_value += digit_value * (16 ** power)
        power -= 1
    return decimal_value

for line in sys.stdin:
    # print(int(line, 16))
    print(hex_string_to_decimal(line))
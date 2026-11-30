#doto 8
def calculate_bill(unit_price, quantity, is_member=False):

    total = unit_price * quantity

    if is_member:
        total = total * 0.90

    return round(total)


member_bill = calculate_bill(150, 2, True)

guest_bill = calculate_bill(150, 2)

print("Member Bill:", member_bill)
print("Guest Bill:", guest_bill)
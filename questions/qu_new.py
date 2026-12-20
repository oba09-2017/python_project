def calculate_cafe_charge(hours_used):

    if hours_used <= 0:
        return 0
    elif hours_used == 1:
        return 300
    else:
        return 300 + (hours_used - 1) * 200



hours = int(input("Enter the number of hours used: "))

total_amount = calculate_cafe_charge(hours)

print(f"Total amount to pay: NGN{total_amount}")

hours_str = input("How many hours have you used your phone? ").strip()
hours = int(hours_str)

initial_percent = 100
percentage_per_hour = 12

for hour in range(1, hours + 1):
    initial_percent -= percentage_per_hour
    initial_percent = max(0, initial_percent)
    print(f"After hour {hour}: {initial_percent}%")
    if initial_percent == 0:
        print("shutting down")
        break
    elif initial_percent < 5:
        print("battery low")






# Today's date 
# current day of the week
# Current time

import datetime
import time

print("CLOCK")
while True:
    time_now = datetime.datetime.now() # = "2026-01-16 17:46:41.288498"
    time_list = str(time_now).split()

    current_day = time_list[0]
    current_time = time_list[1]

    weekday_index = datetime.datetime.weekday(time_now)
    days = ["Monday", "Tuesday", "Wednesday", "Thurssday", "Friday", "Saturday", "Sunday"]

    weekday = days[weekday_index]

    print(f"Today's date is {weekday}: {current_day}")
    print(f"The current time is: {current_time}")
    print("--" * 30)
    time.sleep(1)


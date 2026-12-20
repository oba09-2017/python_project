#  numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
# # numbers.append(12)
# # print(numbers)
# str
# int
# float
# bool
# #-------------
# list
# tuple
# set
# dict
# #-------------
# # += -= assignment operators
# # + - * / aritmetic operators
# # < > = != >= <= comparison operators

"""
Docstring for problem1

Question: A student buys 5GB of data for a month, and everyday, he enters how much data he used (in MB).
- After 15 days, show how much data he has used and how much data he has left.
- Show a warning if he has less than 1GB left
"""

# Notes:
# Amount_of_data = 5GB
# days_in_month = 30
# Data per day is in MB

# Program Logic:
# total_data_used = Calculate the sum total data used after 15 days (MB) - Done
# Convert data from GB to MB - Done
# total_data_left = 5GB(convert to mb) - total_data_used(MB) - Done
# Check if total_data_left < 1GB(1024MB) - Done

# Conversion logic
# If 1024MB = 1 GB
# 250MB = 250 / 1024 = 0.24GB
# 2000MB = 2000 / 1024 = 1.95GB
# 5GB = 5 * 1024 = 5120MB

sum_of_days = (30 * 4) + 28 + (31 * 7)
average_month_day = sum_of_days / 12

mb_usage_per_day = [
    150.12,
    290.50,
    100.00,
    470.68,
    352.37,
    120.32,
    280.20,
    110.20,
    270.68,
    382.32,
    187.22,
    280.50,
    100.00,
    490.68,
]

data_bought_in_gb = 5
data_bought_in_mb = data_bought_in_gb * 1024


def track_data_usage(data_usage_list):
    # Calculate total data used
    total_data_used = 0  # accumulator
    for data in data_usage_list:
        total_data_used += data

    total_data_left = data_bought_in_mb - total_data_used
    total_percent_left = (total_data_left / data_bought_in_mb) * 100



    # Show warning if data is less than 1GB
    if total_data_left < 1024:
        print("Warning! You have less than 1GB left!")

    print(
        f"""
Data bought: {data_bought_in_gb}GB
Total data used: {total_data_used}MB
Total data left: {total_data_left}MB
Total percentage left: {total_percent_left}
        """
    )


# Calling the function
track_data_usage(mb_usage_per_day)




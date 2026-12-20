import csv
import pandas as pd


while True:
    print("""
     select an option
    1. add children scores
    2. view scores
    """)

    option = input("Select an option")

    if option == "1":
        name = input("your student sir and ma")
        maths = input("Maths grade")
        engilsh = input("Engilsh grade")
        
        with open("scores.csv", "a") as file:
            writer = csv.writer(file)
            writer.writerow([name, maths, engilsh])

    elif option == "2":
        df  = pd.read_csv("scores.csv")
        print(df)
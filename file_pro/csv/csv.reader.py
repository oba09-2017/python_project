import csv

with open("student_scores.csv", "r") as file:
    reader = csv.reader(file)
    
    header = next(reader)

    for col in header:
        print(f"{col:<10}", end=" ")
    print()

    for row in reader:
        for value in row:
            print(f"{value:<10}", end=" ")
        print()
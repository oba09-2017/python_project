import pandas as pd

print("students marks - filtering")
print("=" * 40)

df = pd.read_csv("pd.csv")


average = df["Average"]


def min_avg(minimum):
    filtered_scores = df[df["Average"] >= minimum]
    sorted_scores = filtered_scores.sort_values(by="Average", ascending=True)
    print(sorted_scores)

def get_top_n_students(number):
    sorted = df.sort_values("Average", ascending=False)
    print("Sorted: ")
    print(sorted)
    print()

    print(f"Top {number}: ")
    top_n = sorted.head(number)
    print(top_n)

def get_bottom_n_students(number):
    sorted = df.sort_values("Average", ascending=False)
    print("Sorted: ")
    print(sorted)
    print()

    print(f"Bottom {number}: ")
    bottom_n = sorted.tail(number)
    print(bottom_n)


def min_sub(minimum, subject):
    try:
        filtered_scores = df[df[subject] >= minimum]
        sorted_scores = filtered_scores.sort_values(by=subject, ascending=False)
        print(sorted_scores)
    except KeyError:
        print(f"Subject doesnot exist in the file.")
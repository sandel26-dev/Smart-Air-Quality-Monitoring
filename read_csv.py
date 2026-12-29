

import pandas as pd

data = pd.read_csv("students.csv")

print(data)

print("\nStudent names:")
print(data["Name"])

print("\nAverage grade:")
print(data["Grade"].mean())

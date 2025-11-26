import pandas as pd

print("Đọc file 1")
students = pd.read_csv("students.csv")
print("Đọc file 2")
scores = pd.read_csv("scores.csv")
df = pd.merge(students, scores, on="id", how="left")
print(df)
print("Thông tin sau khi gộp: ", df.info())

report = df.groupby(["id", "name"])["score"].agg(
    min_score="min",
    max_score="max",
    mean_score="mean"
).reset_index()

report.to_csv("report.csv", index=False)

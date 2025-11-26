import pandas as pd
data = {
    "name": ['An', 'Bình', 'Châu', 'Dũng', 'Hà'],
    "age": [20, 21, 22, 20, 23],
    "score": [7.5, 8.0, 6.5, 9.0, 8.5]
}
df = pd.DataFrame(data)
print("Thông tin: ", df.info())
print("Mô tả thống kê:\n", df.describe())
print("Sinh viên có điểm trên 8.0:\n", df[df['score'] > 8.0])
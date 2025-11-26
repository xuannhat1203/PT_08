import pandas as pd

data = {
    "name": ['Nguyen Van A', 'Tran Thi B', 'Le Van C', 'Nguyên Thị D', 'Pham Van E'],
    "age": [23, 22, 21, 24, 25],
    "score": [7.75, 9.00, 7.25, None, None],
    "city": ['Hanoi', 'Ho Chi Minh City', 'Da Nang', 'Hai Phong', 'Can Thoß']
}

df = pd.DataFrame(data)

isNull = df.isnull()
print("Kiểm tra giá trị thiếu:\n", isNull)

df["city"] = df["city"].astype("category")
print("\nThông tin DataFrame sau khi chuyển đổi kiểu dữ liệu:\n", df.info())
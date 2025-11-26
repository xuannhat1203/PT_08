import numpy as np

arr = np.arange(12).reshape(3, 4)
print("Hàng 2:", arr[1])
print("Cột 3:", arr[:, 2])
sub = arr[0:2, 1:3]
print("ma trận con từ hàng 1–2 và cột 2–3:\n", sub)

newArr = arr.astype(float)
print("Mảng sau khi chuyển đổi kiểu dữ liệu:\n", newArr)

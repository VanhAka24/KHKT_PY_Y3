import matplotlib.pyplot as plt

thang = [1, 2, 3, 4, 5]
doanh_thu = [10, 25, 15, 30, 40]

plt.plot(thang, doanh_thu, marker='o', color='blue')
plt.title("Biểu đồ doanh thu")
plt.xlabel("Tháng")
plt.ylabel("Doanh thu (Triệu VNĐ)")
plt.show()
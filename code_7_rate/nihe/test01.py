import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

# 设置字体支持中文和负号
matplotlib.rcParams['font.sans-serif'] = ['SimHei']
# matplotlib.rcParams['font.sans-serif'] = ['Arial Unicode MS']

matplotlib.rcParams['axes.unicode_minus'] = False

# 读取 Excel 文件
file_path = r"F:\1_python\1_iwr2243_20260624\parse_data_20251027\code_7_rate\nihe\test01仅有两列流速.xlsx"
df = pd.read_excel(file_path, sheet_name="Sheet1")

# 获取第一列（A：真实值）和第二列（B：我们计算的值）
A = df.iloc[:, 0].dropna().to_numpy()
B = df.iloc[:, 1].dropna().to_numpy()

# 确保 A 和 B 等长
min_len = min(len(A), len(B))
A = A[:min_len]
B = B[:min_len]

# 使用 B 拟合 A 的多项式关系： A = f(B)
degree = 1  # 建议用 3~5 次多项式
coeffs = np.polyfit(B, A, degree)
poly = np.poly1d(coeffs)
C = poly(B)  # C 是根据 B 拟合出的 A

# 拟合优度 R²
r2 = r2_score(A, C)

# 输出结果
print("拟合的多项式：")
print(poly)
print(f"\nR² 拟合优度：{r2:.4f}")

# 构造横坐标：点的编号
x_index = np.arange(1, min_len + 1)

# 画图
plt.figure(figsize=(12, 6))
plt.plot(x_index, A, label="真实平均流速 A（官方）", marker='o', linestyle='-', alpha=0.8)
plt.plot(x_index, B, label="我们计算的平均流速 B", marker='x', linestyle='--', alpha=0.6)
plt.plot(x_index, C, label="多项式拟合出来的 A", marker='s', linestyle='-', alpha=0.7)
plt.xlabel("数据点编号")
plt.ylabel("平均流速")
# plt.title(f"B 拟合 A 的多项式结果（R² = {r2:.4f}）")
plt.title(f"B 拟合 A 的多项式结果（R^2 = {r2:.4f}）")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

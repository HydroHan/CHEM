import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# -------------------------- 1. 实验数据输入 --------------------------
# 提取logRe和logNu数据（按实验顺序排列）
logRe = np.array([-1.59747979, -1.62365142, -1.661316185, -1.716724017,
                  -1.86041219, -2.005109406, -2.160571884, -2.390004264])
logNu = np.array([-4.300643118, -4.31901751, -4.346066461, -4.398260258,
                  -4.512754427, -4.638234239, -4.785207127, -5.0073249])

# -------------------------- 2. 线性拟合（y = kx + b*） --------------------------
# 线性回归计算斜率k和截距b*
slope, intercept, r_value, p_value, std_err = stats.linregress(logRe, logNu)
k = slope  # 准数关联式斜率k
b_star = intercept  # 直线截距b*
b = 10 ** b_star  # 准数关联式常数项b（b=10^b*）

# 两点式验证斜率（选拟合直线上的两个端点，提升结果可信度）
x1 = logRe.min()
x2 = logRe.max()
y1 = k * x1 + b_star
y2 = k * x2 + b_star
slope_two_point = (y2 - y1) / (x2 - x1)  # 两点式计算的斜率

# -------------------------- 3. 图表可视化（符合科研规范） --------------------------
plt.rcParams['font.sans-serif'] = ['Arial']  # 无中文，避免显示异常
plt.figure(figsize=(8, 6), dpi=100)

# 绘制散点图（实验数据）
plt.scatter(logRe, logNu, color='darkred', s=60, alpha=0.8, label='Experimental Data')

# 绘制拟合直线（平滑曲线）
x_fit = np.linspace(logRe.min() - 0.1, logRe.max() + 0.1, 100)  # 扩展x范围，使直线更完整
y_fit = k * x_fit + b_star
plt.plot(x_fit, y_fit, color='navy', linewidth=2.5, linestyle='-', 
         label=f'Fitted Line: y = {k:.3f}x + {b_star:.3f}')

# 图表美化与标注
plt.xlabel('logRe (Dimensionless)', fontsize=12, fontweight='bold')
plt.ylabel('logNu (Dimensionless)', fontsize=12, fontweight='bold')
plt.title('Log Nu vs Log Re for Air-Steam Convective Heat Transfer', 
          fontsize=14, fontweight='bold', pad=20)
plt.legend(fontsize=11, loc='upper left')
plt.grid(True, alpha=0.3, linestyle='--')  # 网格线，提升可读性
plt.tight_layout()  # 自动调整布局，避免标签截断

# -------------------------- 4. 结果输出 --------------------------
print("=" * 50)
print("Experimental Results Summary")
print("=" * 50)
print(f"Slope k (linear fit)          : {k:.3f}")
print(f"Slope k (two-point method)    : {slope_two_point:.3f}")  # 验证一致性
print(f"Intercept b*                  : {b_star:.3f}")
print(f"Constant term b (10^b*)       : {b:.4f}")
print(f"Correlation coefficient R²    : {r_value**2:.4f}")
print(f"Dimensionless correlation     : Nu = {b:.4f} * Re^{k:.3f}")
print("=" * 50)

# 显示图表
plt.show()
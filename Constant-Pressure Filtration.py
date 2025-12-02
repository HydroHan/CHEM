import matplotlib.pyplot as plt
import numpy as np

# 设置matplotlib中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']  # 黑体（Windows系统），Mac/Linux可换为'WenQuanYi Micro Hei'或'Arial Unicode MS'
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示异常问题

# 整理实验数据
## p1=0.131MPa 数据
q1 = np.array([1.2065, 0.6985, 3.6195, 4.953, 6.096, 6.7945, 8.4455])  # q=V/A
delta_tau_delta_q1 = np.array([0.00157480315, 0.003149606299, 0.004724409449, 0.006299212598, 0.007874015748, 0.009448818898, 0.01102362205])  # Δτ/Δq

## p2=0.183MPa 数据
q2 = np.array([0.889, 2.0955, 2.794, 3.556, 4.318, 4.8895, 5.461])  # q=V/A
delta_tau_delta_q2 = np.array([0.00157480315, 0.003149606299, 0.004724409449, 0.006299212598, 0.007874015748, 0.009448818898, 0.01102362205])  # Δτ/Δq

# 线性拟合（一阶多项式拟合）
## p1数据拟合
k1, b1 = np.polyfit(q1, delta_tau_delta_q1, 1)  # k1为斜率，b1为截距
y1_fit = k1 * q1 + b1  # 拟合直线的y值

## p2数据拟合
k2, b2 = np.polyfit(q2, delta_tau_delta_q2, 1)  # k2为斜率，b2为截距
y2_fit = k2 * q2 + b2  # 拟合直线的y值

# 绘图
plt.figure(figsize=(10, 6))

# 绘制p1数据散点和拟合线
plt.scatter(q1, delta_tau_delta_q1, color='blue', label=f'p1=0.131MPa 实验点')
plt.plot(q1, y1_fit, color='blue', linestyle='--', label=f'p1拟合线: Δτ/Δq = {k1:.4f}q + {b1:.4f}')

# 绘制p2数据散点和拟合线
plt.scatter(q2, delta_tau_delta_q2, color='red', label=f'p2=0.183MPa 实验点')
plt.plot(q2, y2_fit, color='red', linestyle='--', label=f'p2拟合线: Δτ/Δq = {k2:.4f}q + {b2:.4f}')

# 图表美化
plt.xlabel('过滤速度 q (m^3/m^2)', fontsize=12)
plt.ylabel('Δτ/Δq (s·m/m^3)', fontsize=12)
plt.title('Δτ/Δq ~ q 关系曲线', fontsize=14, fontweight='bold')
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)

# 显示图像
plt.show()

# 输出拟合结果
print(f"p1=0.131MPa时：")
print(f"  斜率 k1 = {k1:.4f}")
print(f"  截距 b1 = {b1:.4f}")
print("\n" + "-"*30 + "\n")
print(f"p2=0.183MPa时：")
print(f"  斜率 k2 = {k2:.4f}")
print(f"  截距 b2 = {b2:.4f}")
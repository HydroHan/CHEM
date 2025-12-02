import matplotlib.pyplot as plt
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 黑体
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题

# 整理实验数据
Q = np.array([0.001666667, 0.0015, 0.001333333, 0.001166667, 0.001, 
              0.000833333, 0.000666667, 0.0005, 0.000333333, 0.000166667])  # 流量 (m³/s)
H = np.array([15.00049991, 16.78860493, 18.02611994, 19.42704496, 20.68537997, 
              21.61752498, 22.41727999, 23.29884499, 24.13982, 24.685205])    # 总压头 (m)
N = np.array([0.70585, 0.6859, 0.66025, 0.62985, 0.6004, 
              0.56525, 0.52155, 0.47595, 0.43795, 0.4047])                    # 轴功率 (kW)
η = np.array([0.35, 0.36, 0.36, 0.35, 0.34, 0.31, 0.28, 0.24, 0.18, 0.10])    # 总效率

# 创建画布和主坐标轴
fig, ax1 = plt.subplots(figsize=(10, 6))

# 绘制总压头H曲线（左Y轴）
color_h = 'tab:blue'
ax1.set_xlabel('流量 $Q$ (m³/s)', fontsize=12)
ax1.set_ylabel('总压头 $H$ (m)', color=color_h, fontsize=12)
ax1.plot(Q, H, 'o-', color=color_h, label='总压头 $H$', markersize=6)
ax1.tick_params(axis='y', labelcolor=color_h)

# 创建第二个Y轴（轴功率N）
ax2 = ax1.twinx()
color_n = 'tab:red'
ax2.set_ylabel('轴功率 $N$ (kW)', color=color_n, fontsize=12)
ax2.plot(Q, N, 's-', color=color_n, label='轴功率 $N$', markersize=6)
ax2.tick_params(axis='y', labelcolor=color_n)

# 创建第三个Y轴（总效率η）
ax3 = ax1.twinx()
color_η = 'tab:green'
ax3.spines['right'].set_position(('outward', 60))  # 避免与ax2重叠
ax3.set_ylabel('总效率 $\eta$', color=color_η, fontsize=12)
ax3.plot(Q, η, '^-', color=color_η, label='总效率 $\eta$', markersize=6)
ax3.tick_params(axis='y', labelcolor=color_η)
ax3.set_ylim(0, 0.5)  # 效率范围0~50%

# 合并图例
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
lines3, labels3 = ax3.get_legend_handles_labels()
ax1.legend(lines1 + lines2 + lines3, labels1 + labels2 + labels3, loc='upper right', fontsize=10)

# 图表美化
plt.title('离心泵特性曲线', fontsize=14)
ax1.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
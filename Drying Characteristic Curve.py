import matplotlib.pyplot as plt
import numpy as np

# ========== 解决中文显示问题 ==========
plt.rcParams['font.sans-serif'] = ['SimHei']    # 指定默认字体（黑体）
plt.rcParams['axes.unicode_minus'] = False      # 解决负号显示问题

# 1. 实验数据整理
X_avg = np.array([2.017045455, 1.642045455, 1.414772727, 1.170454545, 0.954545455, 
                  0.784090909, 0.625, 0.494318182, 0.386363636, 0.278409091, 
                  0.204545455, 0.147727273, 0.090909091, 0.0625])  # 平均含水率（kg/kg干料）
U = np.array([1.305555556, 0.527777778, 0.583333333, 0.611111111, 0.444444444, 
              0.388888889, 0.388888889, 0.25, 0.277777778, 0.25, 
              0.111111111, 0.166666667, 0.111111111, 0.027777778])  # 干燥速率（kg/(m²·s)）

# 2. 绘图设置
plt.figure(figsize=(10, 6))

# 绘制散点+折线（突出数据点和趋势）
plt.plot(X_avg, U, 'b-o', linewidth=1.5, markersize=6, label='干燥速率-平均含水率关系')
plt.scatter(X_avg, U, color='red', s=40, zorder=5)  # 增强数据点显示

# 3. 坐标轴与标签设置
plt.xlabel('平均含水率 X（kg/kg干料）', fontsize=12)
plt.ylabel('干燥速率 U（kg/(m²·s)）', fontsize=12)
plt.title('干燥速率与平均含水率关系曲线', fontsize=14, fontweight='bold')

# 4. 辅助元素
plt.grid(True, alpha=0.3, linestyle='--')  # 网格线
plt.legend(loc='upper right', fontsize=10)  # 图例

# 可选：标注关键数据点（如恒速段起点、降速段转折点）
# 例如标注最大干燥速率点
max_U_idx = np.argmax(U)
plt.annotate(f'最大速率点\n(X={X_avg[max_U_idx]:.3f}, U={U[max_U_idx]:.3f})', 
             xy=(X_avg[max_U_idx], U[max_U_idx]), 
             xytext=(X_avg[max_U_idx]-0.2, U[max_U_idx]+0.1),
             arrowprops=dict(arrowstyle='->', color='black', lw=1),
             fontsize=9)

# 5. 显示图形
plt.tight_layout()  # 自动调整布局
plt.show()
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
import pandas as pd

# 设置中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 实验数据
t = np.array([5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60])  # 时间/min
ln_at_ainf = np.array([2.806386102, 2.809402695, 2.76000994, 2.708050201, 2.7047113, 
                       2.677590994, 2.649714624, 2.649714624, 2.63905733, 2.649714624, 
                       2.646174797, 2.621038824, 2.545531272, 2.509599262, 2.35612586, 
                       2.246014742, 2.186051277, 1.974081026, 2.012232792, 1.824549292])  # ln(αt-α∞)

# 线性回归拟合（y = kx + b）
slope, intercept, r_value, p_value, std_err = stats.linregress(t, ln_at_ainf)

# 计算反应速率常数k（一级反应：ln(αt-α∞) = -kt + ln(α0-α∞)，所以k = -slope）
k = -slope
k_std_err = std_err  # 斜率的标准误差

# 计算半衰期t1/2（一级反应半衰期：t1/2 = ln2 / k）
t_half = np.log(2) / k
t_half_std_err = t_half * (k_std_err / k)  # 半衰期的标准误差（误差传递）

# 生成拟合直线的预测值
t_fit = np.linspace(t.min(), t.max(), 100)
ln_at_ainf_fit = slope * t_fit + intercept

# 输出结果
print("=" * 60)
print("蔗糖水解一级反应动力学拟合结果")
print("=" * 60)
print(f"线性回归方程：ln(αt-α∞) = {slope:.6f} × t + {intercept:.6f}")
print(f"相关系数 R2 = {r_value**2:.6f}")
print(f"反应速率常数 k = {k:.6f} min⁻¹")
print(f"k 的标准误差 = {k_std_err:.6f} min⁻¹")
print(f"半衰期 t1/2 = {t_half:.4f} min")
print(f"t1/2 的标准误差 = {t_half_std_err:.4f} min")
print("=" * 60)

# 绘制拟合图
fig, ax = plt.subplots(figsize=(10, 6))

# 绘制实验数据点
ax.scatter(t, ln_at_ainf, color='red', s=60, alpha=0.8, label='实验数据', edgecolors='black', linewidth=0.5)

# 绘制拟合直线
ax.plot(t_fit, ln_at_ainf_fit, color='blue', linewidth=2, label=f'拟合直线\nln(αt-α∞) = {slope:.6f}t + {intercept:.6f}\nR² = {r_value**2:.6f}')

# 设置坐标轴标签和标题
ax.set_xlabel('时间 t / min', fontsize=12, fontweight='bold')
ax.set_ylabel('ln(αt- α∞)', fontsize=12, fontweight='bold')
ax.set_title('蔗糖水解一级反应 ln(αt- α∞) 与 t 关系图', fontsize=14, fontweight='bold', pad=20)

# 添加网格、图例
ax.grid(True, alpha=0.3, linestyle='--')
ax.legend(loc='upper right', fontsize=10)

# 在图中添加关键参数标注
annotation_text = f'k = {k:.6f} min⁻¹\nt₁/₂ = {t_half:.4f} min'
ax.text(0.05, 0.05, annotation_text, transform=ax.transAxes, 
        bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.8),
        fontsize=11, verticalalignment='bottom')

# 调整布局
plt.tight_layout()

# 保存图片
plt.savefig('蔗糖水解一级反应拟合图.png', dpi=300, bbox_inches='tight')
plt.close()

# 生成数据表格
data_df = pd.DataFrame({
    '时间 t/min': t,
    'ln(αt - α∞)': ln_at_ainf,
    '拟合值 ln(αt - α∞)': slope * t + intercept,
    '残差': ln_at_ainf - (slope * t + intercept)
})

print("\n实验数据与拟合结果对比表：")
print(data_df.round(6))
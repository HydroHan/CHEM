import matplotlib.pyplot as plt
import numpy as np
from scipy import interpolate

# ========== 解决中文显示问题 ==========
plt.rcParams['font.sans-serif'] = ['SimHei']    # 指定默认字体（如SimHei、Microsoft YaHei）
plt.rcParams['axes.unicode_minus'] = False      # 解决负号显示问题

# 1. 定义基础数据
rho_alcohol = 0.789  # g/ml（乙醇密度）
rho_water = 0.998    # g/ml（水密度）
M_alcohol = 46       # g/mol（乙醇摩尔质量）
M_water = 18         # g/mol（水摩尔质量）
VW = 18.2            # 釜液体积百分数
VD = 92.6            # 顶液体积百分数

# 乙醇-水体系平衡数据（摩尔百分数）
X = np.array([0.0, 1.0, 2.0, 4.0, 6.0, 8.0, 10.0, 14.0, 18.0, 20.0, 25.0, 30.0, 35.0, 
              40.0, 45.0, 50.0, 55.0, 60.0, 65.0, 70.0, 75.0, 80.0, 85.0, 89.4, 90.0, 100.0])
Y = np.array([0.0, 11.0, 17.5, 27.3, 34.0, 39.2, 43.0, 48.2, 51.3, 52.5, 55.1, 57.5, 59.5, 
              61.4, 63.5, 65.7, 67.8, 69.8, 72.5, 75.5, 78.5, 82.0, 85.5, 89.4, 89.8, 100.0])

# 2. 计算XW和XD（摩尔百分数）
# 釜液XW计算
n_alcohol_W = VW * rho_alcohol / M_alcohol
n_water_W = (100 - VW) * rho_water / M_water
XW = n_alcohol_W / (n_alcohol_W + n_water_W) * 100

# 顶液XD计算
n_alcohol_D = VD * rho_alcohol / M_alcohol
n_water_D = (100 - VD) * rho_water / M_water
XD = n_alcohol_D / (n_alcohol_D + n_water_D) * 100

# 3. 插值平衡线（Y→X），计算理论板数
f_y_to_x = interpolate.interp1d(Y, X, kind='linear', fill_value="extrapolate")
current_y = XD  # 塔顶气相组成（全凝器Y1=XD）
stages = [(XD, XD)]  # 阶梯起点（对角线上）
NT = 0  # 理论板数

while current_y > XW:
    # 水平线到平衡线，找液相组成X
    current_x = f_y_to_x(current_y)
    stages.append((current_x, current_y))
    NT += 1
    if current_x <= XW:
        break
    # 垂直线到对角线，气相组成Y=X
    current_y = current_x
    stages.append((current_x, current_y))

# 4. 计算全塔效率
eta = (NT - 1) / 10 * 100

# 5. 绘图
plt.figure(figsize=(8, 8))
plt.plot(X, Y, 'b-', label='平衡线')
plt.plot([0, 100], [0, 100], 'r--', label='对角线')
stages_arr = np.array(stages)
plt.plot(stages_arr[:, 0], stages_arr[:, 1], 'ko-', linewidth=1.5, label='理论板阶梯')
plt.scatter(XW, XW, color='green', s=60, label=f'釜液组成XW={XW:.2f}%')
plt.scatter(XD, XD, color='red', s=60, label=f'顶液组成XD={XD:.2f}%')

plt.xlabel('液相组成X（摩尔%）', fontsize=12)
plt.ylabel('气相组成Y（摩尔%）', fontsize=12)
plt.title('乙醇-水体系精馏理论板数计算', fontsize=14)
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)
plt.xlim(0, 100)
plt.ylim(0, 100)
plt.show()

# 输出结果
print(f"釜液摩尔百分数XW: {XW:.2f}%")
print(f"顶液摩尔百分数XD: {XD:.2f}%")
print(f"理论板数NT: {NT}")
print(f"全塔效率η: {eta:.2f}%")
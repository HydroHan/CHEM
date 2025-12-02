import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# ---------------------- 配置中文显示 ----------------------
plt.rcParams['font.sans-serif'] = ['SimHei']  # 黑体显示中文
plt.rcParams['axes.unicode_minus'] = False    # 正常显示负号

# ---------------------- 1. 定义指数函数模型 ----------------------
def exponential_func(x, a, b):
    """指数函数模型：y = a*exp(bx)"""
    return a * np.exp(b * x)

# ---------------------- 2. 实验数据准备 ----------------------
c = np.array([0, 0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5])  # 浓度 (mol/L)
sigma_raw = np.array([72.58, 71.03474839, 64.33865806, 61.6695871, 
                      47.76232258, 46.35754839, 40.50432258, 34.88522581])
sigma_exp = sigma_raw * 1e-3  # 实验表面张力（N/m）

# ---------------------- 3. 指数函数拟合 ----------------------
p0 = [72.58e-3, -1]  # 初始猜测参数
popt, pcov = curve_fit(exponential_func, c, sigma_exp, p0=p0)
a_fit, b_fit = popt  # 拟合得到的a和b

print(f"拟合结果：σ = {a_fit*1e3:.2f}·e^({b_fit:.2f}c)")
print(f"其中a = {a_fit:.6e} N/m，b = {b_fit:.6f} L/mol")

# 生成拟合曲线的密集点（用于绘制平滑曲线）
c_fit = np.linspace(0, 0.5, 100)
sigma_fit_curve = exponential_func(c_fit, a_fit, b_fit)

# 计算每个实验浓度c对应的拟合表面张力值（拟合曲线上的切点纵坐标）
sigma_fit_points = exponential_func(c, a_fit, b_fit)  

# ---------------------- 4. 绘制σ-c图（含拟合曲线+切线） ----------------------
plt.figure(figsize=(10, 6))
# 实验数据点
plt.scatter(c, sigma_exp*1e3, color='red', label='实验数据', s=50)  
# 拟合曲线
plt.plot(c_fit, sigma_fit_curve*1e3, color='blue', linewidth=2, 
         label=f'拟合曲线：σ = {a_fit*1e3:.2f}e^({b_fit:.2f}c)')

# 绘制拟合曲线上各点的切线（示例：选部分浓度点展示）
for ci in c[1:-1]:  # 跳过c=0（切线为水平线）和最后一个点（避免超出范围）
    idx = np.where(c == ci)[0][0]
    sigma_fit_i = sigma_fit_points[idx]  # 拟合曲线上的切点纵坐标
    dσdc_i = a_fit * b_fit * np.exp(b_fit * ci)  # 拟合函数在该点的导数
    
    # 切线方程：y = dσdc_i*(x - ci) + sigma_fit_i
    x_tangent = np.linspace(0, ci+0.1, 50)  # 切线x范围：0到ci+0.1
    y_tangent = dσdc_i * (x_tangent - ci) + sigma_fit_i
    
    # 绘制切线（灰色虚线）
    plt.plot(x_tangent, y_tangent*1e3, color='gray', linestyle='--', alpha=0.6)
    # 标注切点
    plt.scatter(ci, sigma_fit_i*1e3, color='orange', s=30, zorder=5)

plt.xlabel('浓度 c (mol/L)', fontsize=12)
plt.ylabel('表面张力 σ (mN/m)', fontsize=12)
plt.title('表面张力-浓度关系（拟合曲线+切线）', fontsize=14)
plt.legend(fontsize=12)
plt.grid(alpha=0.3)
plt.xlim(-0.02, 0.55)  # 扩展x轴范围，方便看切线截距
plt.show()

# ---------------------- 5. 计算导数、Z值与吸附量（基于拟合曲线） ----------------------
# 拟合函数的导数：dσ/dc = a*b*exp(bc)
dσdc = a_fit * b_fit * np.exp(b_fit * c)  

# 切线纵截距（x=0时的y值）：intercept = 拟合σ_i - c_i·(dσ/dc)_i
intercepts = sigma_fit_points - c * dσdc  

# 正确的Z值：纵截距 - 拟合切点纵坐标（Z = intercept - σ_fit_i = -c_i·(dσ/dc)_i，正数）
Z = intercepts - sigma_fit_points  

# 吸附量Γ计算（Gibbs公式：Γ = Z/(RT)，实验温度21℃→T=294.15K）
R = 8.314  
T = 294.15  
Gamma = Z / (R * T)  # 单位：mol/m²
Gamma_umol = Gamma * 1e6  # 转换为μmol/m²更直观

# ---------------------- 6. 绘制Γ-c曲线 ----------------------
plt.figure(figsize=(10, 6))
plt.scatter(c, Gamma_umol, color='green', label='吸附量数据（基于拟合曲线）', s=50)
plt.plot(c, Gamma_umol, color='orange', linestyle='--', linewidth=2)
plt.xlabel('浓度 c (mol/L)', fontsize=12)
plt.ylabel('吸附量 Γ (μmol/m²)', fontsize=12)
plt.title('吸附量-浓度关系（Γ-c曲线）', fontsize=14)
plt.legend(fontsize=12)
plt.grid(alpha=0.3)
plt.show()

# ---------------------- 7. 输出详细数据 ----------------------
print("\n各浓度点的详细计算结果（基于拟合曲线）：")
print("-"*110)
print(f"{'c (mol/L)':<12}{'拟合σ (mN/m)':<15}{'dσ/dc (N·m/mol)':<20}{'Z (N/m)':<15}{'Γ (μmol/m²)':<15}")
print("-"*110)
for i in range(len(c)):
    print(f"{c[i]:<12.2f}{sigma_fit_points[i]*1e3:<15.2f}{dσdc[i]:<20.6e}{Z[i]:<15.6e}{Gamma_umol[i]:<15.2f}")
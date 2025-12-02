import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

# ---------------------- 中文显示配置（关键） ----------------------
# 解决Windows、Linux、macOS的中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei', 'WenQuanYi Zen Hei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示异常问题

# ---------------------- 1. 实验数据整理 ----------------------
# 标准曲线数据：取V mL 0.100g/L标液，定容至100mL后的浓度（g/L）
# 浓度计算：c = (V标液 × 0.100g/L) / 100mL = 0.001×V标液 (g/L)
c_standard = np.array([0.003, 0.006, 0.009])  # 对应3mL、6mL、9mL标液
a_standard = np.array([0.564, 1.024, 1.398])  # 对应标液吸光度

# 吸附实验核心数据
a0 = 1.320               # 原液稀释后吸光度（1mL原液→250mL）
a_eq1, a_eq2 = 0.916, 0.923  # 平衡液稀释后两组吸光度
a_eq_avg = (a_eq1 + a_eq2) / 2  # 平衡吸光度平均值
m = 0.1                  # 活性炭质量（g）
V_solution = 40 / 1000   # 吸附体系溶液体积（L，40mL转换）
a_const = 2.45e3         # 次甲基蓝分子覆盖面积（m²·g⁻¹，文献常用值）
lambda_wave = 669        # 测定波长（nm）

# ---------------------- 2. 标准曲线拟合（朗伯-比尔定律） ----------------------
# 线性拟合：a = k×c + b（k为斜率，b为截距）
coeff = np.polyfit(c_standard, a_standard, 1)
k, b = coeff[0], coeff[1]

# 计算拟合优度R²（评估线性相关性）
a_fit_pred = k * c_standard + b  # 预测吸光度
ss_res = np.sum((a_standard - a_fit_pred) ** 2)  # 残差平方和
ss_tot = np.sum((a_standard - np.mean(a_standard)) ** 2)  # 总平方和
r_squared = 1 - (ss_res / ss_tot)  # 拟合优度

# 生成拟合线数据（用于绘图平滑显示）
c_fit = np.linspace(min(c_standard), max(c_standard), 100)
a_fit = k * c_fit + b

# ---------------------- 3. 核心参数计算 ----------------------
# 1. 吸附前原液浓度c0（稀释倍数250倍）
c0_dilute = (a0 - b) / k  # 稀释后浓度（g/L）
c0 = c0_dilute * 250      # 原液实际浓度（g/L）

# 2. 吸附平衡浓度c_eq（稀释倍数250倍）
c_eq_dilute = (a_eq_avg - b) / k  # 稀释后平衡浓度（g/L）
c_eq = c_eq_dilute * 250          # 实际平衡浓度（g/L）

# 3. 平衡吸附量Γ（单位：g/g，每克活性炭吸附的次甲基蓝质量）
Gamma = V_solution * (c0 - c_eq) / m

# 4. 活性炭比表面积S（单位：m²/g）
S = Gamma * a_const

# ---------------------- 4. 绘图展示（专业格式） ----------------------
plt.figure(figsize=(12, 8))

# 绘制标准曲线实验点（红色实心圆，增大尺寸便于观察）
plt.scatter(c_standard, a_standard, color='#E74C3C', s=100, 
            edgecolors='black', linewidth=1.5, label='标准曲线实验点')

# 绘制拟合线（蓝色实线，加粗）
plt.plot(c_fit, a_fit, color='#3498DB', linewidth=2.5, 
         label=f'拟合方程：a = {k:.2f}c + {b:.4f}\nR2 = {r_squared:.4f}')

# 标注a0对应点（绿色五角星，突出原液基准）
plt.scatter(c0_dilute, a0, color='#2ECC71', marker='*', s=200, 
            edgecolors='black', linewidth=1.5, label=f'原液稀释点 (a0={a0})')

# 标注平衡吸光度对应点（紫色正方形）
plt.scatter(c_eq_dilute, a_eq_avg, color='#9B59B6', marker='s', s=150, 
            edgecolors='black', linewidth=1.5, label=f'平衡稀释点 (a平={a_eq_avg:.3f})')

# 图表格式优化（提升可读性）
plt.xlabel('浓度 c (g/L)', fontsize=14, fontweight='bold')
plt.ylabel('吸光度 a', fontsize=14, fontweight='bold')
plt.title(f'次甲基蓝吸光度-浓度标准曲线（λ={lambda_wave}nm）', 
          fontsize=16, fontweight='bold', pad=20)

# 网格、图例、坐标轴刻度设置
plt.grid(True, alpha=0.3, linestyle='--')  # 虚线网格，透明度0.3
plt.legend(fontsize=12, loc='upper left', framealpha=0.9)  # 图例半透明
plt.xticks(fontsize=11)
plt.yticks(fontsize=11)

# 调整布局，避免标签被截断
plt.tight_layout()

# 保存图片（高分辨率，可直接用于实验报告）
plt.savefig('次甲基蓝标准曲线与吸附数据.png', dpi=300, bbox_inches='tight')
plt.show()

# ---------------------- 5. 实验结果汇总输出 ----------------------
print("="*60)
print("                      固体比表面测定（次甲基蓝吸附法）数据处理结果")
print("="*60)
print(f"测定波长 λ = {lambda_wave} nm")
print(f"标准曲线拟合方程：a = {k:.2f}c + {b:.4f}")
print(f"拟合优度 R2 = {r_squared:.4f}（越接近1，线性相关性越好）")
print("-"*60)
print(f"吸附前原液浓度 c0 = {c0:.3f} g/L")
print(f"吸附平衡浓度 c_eq = {c_eq:.3f} g/L")
print(f"平衡吸光度平均值 a平 = {a_eq_avg:.3f}")
print("-"*60)
print(f"活性炭平衡吸附量 Γ = {Gamma:.4f} g/g")
print(f"次甲基蓝分子覆盖面积 = {a_const:.0f} m²/g")
print(f"活性炭比表面积 S = {S:.2f} m²/g")
print("="*60)

# ---------------------- 6. 结果分析要点 ----------------------
print("\n【结果分析】")
print(f"1. 标准曲线R² = {r_squared:.4f}，线性相关性良好，符合朗伯-比尔定律，数据可靠；")
print(f"2. 活性炭比表面积 {S:.2f} m²/g，符合常规活性炭比表面范围（几十~几百m²/g）；")
print(f"3. 吸附量 Γ = {Gamma:.4f} g/g，表明活性炭对次甲基蓝具有较强吸附能力；")
print("4. 误差来源：稀释操作误差、吸光度测定误差、吸附平衡是否完全达到等。")
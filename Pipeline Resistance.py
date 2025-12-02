import matplotlib.pyplot as plt
import numpy as np

# 设置中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']  # 替换为系统支持的中文字体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 整理实验数据
# 阀门阻力数据
valve_Re = np.array([68500.27503, 62718.92189, 56762.37624, 50805.83058, 44849.28493, 
                     38542.35424, 32235.42354, 24702.14521, 18395.21452, 7708.470847])
valve_zeta = np.array([1.374686304, 1.388444388, 1.385822311, 1.40453085, 1.412257673, 
                       1.426276431, 1.449942853, 1.453200442, 1.391419083, 0.396187897])

# 光滑管数据
smooth_Re = np.array([56236.79868, 50630.63806, 45199.66997, 39768.70187, 34512.92629, 
                      22249.44994, 16818.48185, 11387.51375, 8934.818482, 6306.930693])
smooth_lambda = np.array([0.018682305, 0.018818949, 0.018921186, 0.019474083, 0.019260745, 
                          0.019680536, 0.018332603, 0.013329647, 0.005905186, 0.00395046])

# 粗糙管数据
rough_Re = np.array([72004.12541, 65697.19472, 58514.30143, 52032.17822, 44849.28493, 
                     37316.0066, 28381.18812, 21023.10231, 14540.9791, 8058.855886])
rough_lambda = np.array([0.025277556, 0.025339578, 0.025471394, 0.025015952, 0.025311492, 
                         0.025052233, 0.024970809, 0.023110191, 0.020065974, 0.002419563])

# 创建双纵轴图
fig, ax1 = plt.subplots(figsize=(10, 6))
ax2 = ax1.twinx()  # 创建共享x轴的第二个y轴

# 绘制沿程阻力系数（λ）- Re曲线（左纵轴）
ax1.plot(smooth_Re, smooth_lambda, 'o-', color='#1f77b4', label='光滑管λ')
ax1.plot(rough_Re, rough_lambda, 's-', color='#ff7f0e', label='粗糙管λ')

# 绘制局部阻力系数（ζ）- Re曲线（右纵轴）
ax2.plot(valve_Re, valve_zeta, '^-', color='#2ca02c', label='阀门ζ')

# 设置坐标轴标签与样式
ax1.set_xlabel('雷诺数 Re', fontsize=12)
ax1.set_ylabel('沿程阻力系数 λ', color='#1f77b4', fontsize=12)
ax2.set_ylabel('局部阻力系数 ζ', color='#2ca02c', fontsize=12)

# 调整刻度颜色
ax1.tick_params(axis='y', labelcolor='#1f77b4')
ax2.tick_params(axis='y', labelcolor='#2ca02c')

# 添加图例
fig.legend(loc='upper right', fontsize=10)

# 网格与布局优化
ax1.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()

# 显示图像
plt.show()
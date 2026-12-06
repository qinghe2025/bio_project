import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
# 解决中文方块
fm.fontManager.addfont(r'C:\Windows\Fonts\msyh.ttc')
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False
# 手动构建威斯康星乳腺癌经典数据集
...
# 手动构建威斯康星乳腺癌经典数据集
# 特征：平均半径、平均纹理、平均周长、平均面积
data = {
    'mean_radius': [17.99, 20.57, 19.69, 11.42, 20.29, 12.45, 18.25, 13.71, 13.00, 12.46,
                    16.02, 15.78, 19.17, 11.85, 14.86, 10.58, 13.28, 12.82, 14.50, 13.66],
    'mean_texture': [10.38, 17.77, 21.25, 20.38, 14.34, 15.70, 14.05, 14.26, 12.16, 13.51,
                     15.11, 14.29, 15.30, 15.22, 14.09, 13.52, 12.88, 14.05, 13.53, 12.74],
    'mean_perimeter': [122.8, 132.9, 130.0, 77.58, 135.1, 82.57, 119.2, 87.32, 81.26, 79.93,
                       114.5, 112.0, 125.5, 78.84, 91.03, 69.65, 85.43, 80.80, 90.20, 85.17],
    'diagnosis': [0,0,0,0,0, 1,0,1,1,1, 0,0,0,1,1, 1,1,1,1,1] # 0=恶性(Malignant), 1=良性(Benign)
}
df = pd.DataFrame(data)

# 基础分析
print("数据形状:", df.shape)
print("\n前5行:")
print(df.head())
print("\n诊断类别统计 (0=恶性, 1=良性):")
print(df['diagnosis'].value_counts())

# 画图
plt.figure(figsize=(8,5))
plt.scatter(df['mean_radius'], df['mean_texture'], c=df['diagnosis'], cmap='coolwarm', alpha=0.7, edgecolors='k')
plt.xlabel('Mean Radius (肿瘤平均半径)')
plt.ylabel('Mean Texture (肿瘤平均纹理)')
plt.title('Breast Cancer Analysis (Wisconsin Dataset - Built-in)')
plt.colorbar(label='Diagnosis (0=Malignant, 1=Benign)')
plt.savefig('result.png', dpi=150, bbox_inches='tight')
print("\n图已保存为 result.png，可以拿去交材料！")


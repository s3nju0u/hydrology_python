import pandas as pd
import matplotlib.pyplot as plt

file_path = 'salnity.xlsx'

df = pd.read_excel(file_path, header=2)
df.columns = ['Широта', 'Долгота', 'Глубина', 'Соленость']

print(df.head())

coordinates = [
    (-3.25, 79.75),
    (-3.25, 76.75),
    (-0.25, 79.75),
    (-0.25, 76.75),
    (-1.75, 78.25)
]

plt.figure(figsize=(10, 8))

for lat, lon in coordinates:
    filtered_data = df[(df['Широта'] == lat) & (df['Долгота'] == lon)]
    
    if filtered_data.empty:
        print(f"Нет данных для координат: {lat}, {lon}")
        continue
    
    depth = filtered_data['Глубина'].values
    temperature = filtered_data['Соленость'].values
    
    plt.plot(temperature, depth, linewidth=2, label=f"Точка ({lat}, {lon})")

plt.gca().invert_yaxis()
ax = plt.gca()
ax.xaxis.set_label_position('top')
ax.xaxis.tick_top()

plt.grid(True, linestyle='--', alpha=0.4)
plt.xlabel("Соленость, psu", fontsize=12)
plt.ylabel("Глубина, м", fontsize=12)
plt.title("Вертикальное распределение солености для 5 cтанций", fontsize=14, pad=30)

plt.legend()
plt.tight_layout()
plt.savefig("salt_all_points.png", dpi=300)
plt.close()

print("График с пятью точками успешно сохранен.")

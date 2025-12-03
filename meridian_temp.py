import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_path = 'lab_komp_tech.xlsx'
df = pd.read_excel(file_path)

df_cleaned = df.iloc[3:].reset_index(drop=True)
df_cleaned.columns = ['Долгота', 'Широта', 'Глубина', 'Температура']

df_cleaned['Долгота'] = pd.to_numeric(df_cleaned['Долгота'], errors='coerce')
df_cleaned['Широта'] = pd.to_numeric(df_cleaned['Широта'], errors='coerce')
df_cleaned['Глубина'] = pd.to_numeric(df_cleaned['Глубина'], errors='coerce')
df_cleaned['Температура'] = pd.to_numeric(df_cleaned['Температура'], errors='coerce')

df_cleaned = df_cleaned.dropna(subset=['Долгота', 'Широта', 'Глубина', 'Температура'])

center_lon = -1.75
df_filtered = df_cleaned[df_cleaned['Долгота'] == center_lon]

depth = df_filtered['Глубина'].values
latitude = df_filtered['Широта'].unique()
temperature = df_filtered.pivot(index='Глубина', columns='Широта', values='Температура')

plt.figure(figsize=(8, 6))
plt.contourf(temperature.columns, temperature.index, temperature.values, levels=50, cmap='viridis')

plt.gca().invert_yaxis()
plt.colorbar(label='Температура (°C)')
plt.xlabel('Широта')
plt.ylabel('Глубина (м)')
plt.title('Температура вдоль меридиана (долгота = -1.75)')

seabed_depth = temperature.index.max()
plt.plot(temperature.columns, [seabed_depth] * len(temperature.columns), 'k--', linewidth=1.5)

plt.tight_layout()

plt.savefig("temp1.png", dpi=200)
plt.close()

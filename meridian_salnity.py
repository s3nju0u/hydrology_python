import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_path = 'salnity.xlsx'
df_salinity = pd.read_excel(file_path, header=2)

df_salinity.columns = ['Долгота', 'Широта', 'Глубина', 'Соленость']

df_salinity['Долгота'] = pd.to_numeric(df_salinity['Долгота'], errors='coerce')
df_salinity['Широта'] = pd.to_numeric(df_salinity['Широта'], errors='coerce')
df_salinity['Глубина'] = pd.to_numeric(df_salinity['Глубина'], errors='coerce')
df_salinity['Соленость'] = pd.to_numeric(df_salinity['Соленость'], errors='coerce')

df_salinity_cleaned = df_salinity.dropna(subset=['Долгота', 'Широта', 'Глубина', 'Соленость'])

center_lon = -1.75
df_filtered = df_salinity_cleaned[df_salinity_cleaned['Долгота'] == center_lon]

latitude_unique = df_filtered['Широта'].unique()

depth_unique = df_filtered['Глубина'].unique()
salinity = df_filtered.pivot(index='Глубина', columns='Широта', values='Соленость')

plt.figure(figsize=(8, 6))

plt.contourf(latitude_unique, depth_unique, salinity[latitude_unique].values, levels=50, cmap='viridis')

plt.gca().invert_yaxis()
plt.colorbar(label='Соленость (psu)')
plt.xlabel('Широта')
plt.ylabel('Глубина (м)')
plt.title('Соленость вдоль меридиана (долгота = -1.75)')

seabed_depth = depth_unique.max()
plt.plot(latitude_unique, [seabed_depth] * len(latitude_unique), 'k--', linewidth=1.5)

plt.fill_between(latitude_unique, seabed_depth, depth_unique.max(), color='0.9', alpha=0.5)

plt.tight_layout()

plt.savefig("salt1.png", dpi=200)
plt.close()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import griddata

file_path_salinity = 'salnity.xlsx'
df_salinity = pd.read_excel(file_path_salinity, header=2)

df_salinity.columns = ['Долгота', 'Широта', 'Глубина', 'Соленость']

df_salinity_cleaned = df_salinity[2:].reset_index(drop=True)

df_salinity_cleaned['Долгота'] = pd.to_numeric(df_salinity_cleaned['Долгота'], errors='coerce')
df_salinity_cleaned['Широта'] = pd.to_numeric(df_salinity_cleaned['Широта'], errors='coerce')
df_salinity_cleaned['Соленость'] = pd.to_numeric(df_salinity_cleaned['Соленость'], errors='coerce')
df_salinity_cleaned['Глубина'] = pd.to_numeric(df_salinity_cleaned['Глубина'], errors='coerce')

df_salinity_surface = df_salinity_cleaned[df_salinity_cleaned['Глубина'] == 5.03355]

lon_salinity = df_salinity_surface['Долгота'].values
lat_salinity = df_salinity_surface['Широта'].values
salinity = df_salinity_surface['Соленость'].values

lon_grid_salinity, lat_grid_salinity = np.meshgrid(np.linspace(lon_salinity.min(), lon_salinity.max(), 100),
                                                   np.linspace(lat_salinity.min(), lat_salinity.max(), 100))

salinity_grid = griddata((lon_salinity, lat_salinity), salinity, (lon_grid_salinity, lat_grid_salinity), method='cubic')

plt.figure(figsize=(10, 6))
plt.contourf(lon_grid_salinity, lat_grid_salinity, salinity_grid, levels=100, cmap='viridis')
plt.colorbar(label='Соленость (psu)')
plt.title('Распределение солености на поверхности моря')
plt.xlabel('Долгота')
plt.ylabel('Широта')
plt.grid(True)
plt.savefig("salnity_gradient_poverhnost.png", dpi=200)
plt.close()

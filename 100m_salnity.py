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

df_salinity_surface_98m = df_salinity_cleaned[df_salinity_cleaned['Глубина'] == 98.62325]

lon_salinity_98m = df_salinity_surface_98m['Долгота'].values
lat_salinity_98m = df_salinity_surface_98m['Широта'].values
salinity_98m = df_salinity_surface_98m['Соленость'].values

lon_grid_salinity_98m, lat_grid_salinity_98m = np.meshgrid(np.linspace(lon_salinity_98m.min(), lon_salinity_98m.max(), 100),
                                                           np.linspace(lat_salinity_98m.min(), lat_salinity_98m.max(), 100))

salinity_grid_98m = griddata((lon_salinity_98m, lat_salinity_98m), salinity_98m, (lon_grid_salinity_98m, lat_grid_salinity_98m), method='cubic')

plt.figure(figsize=(10, 6))
plt.contourf(lon_grid_salinity_98m, lat_grid_salinity_98m, salinity_grid_98m, levels=100, cmap='viridis')
plt.colorbar(label='Соленость (psu)')
plt.title('Распределение солености на глубине 100 м')
plt.xlabel('Долгота')
plt.ylabel('Широта')
plt.grid(True)
plt.savefig("salt2.png", dpi=200)
plt.close()


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import griddata

file_path_temperature = 'lab_komp_tech.xlsx'
df_temperature = pd.read_excel(file_path_temperature, header=2)
df_temperature.columns = ['Долгота', 'Широта', 'Глубина', 'Температура']
df_temperature_cleaned = df_temperature.dropna(subset=['Долгота', 'Широта'])
df_temperature_surface_98m = df_temperature_cleaned[df_temperature_cleaned['Глубина'] == 98.62325]

lon_temperature_98m = df_temperature_surface_98m['Долгота'].values
lat_temperature_98m = df_temperature_surface_98m['Широта'].values
temperature_98m = df_temperature_surface_98m['Температура'].values

lon_grid_temperature_98m, lat_grid_temperature_98m = np.meshgrid(np.linspace(lon_temperature_98m.min(), lon_temperature_98m.max(), 100),
                                                                np.linspace(lat_temperature_98m.min(), lat_temperature_98m.max(), 100))

temperature_grid_98m = griddata((lon_temperature_98m, lat_temperature_98m), temperature_98m, (lon_grid_temperature_98m, lat_grid_temperature_98m), method='cubic')

plt.figure(figsize=(10, 6))
plt.contourf(lon_grid_temperature_98m, lat_grid_temperature_98m, temperature_grid_98m, levels=100, cmap='viridis')
plt.colorbar(label='Температура (°C)')
plt.title('Распределение температуры на глубине 100 м')
plt.xlabel('Долгота')
plt.ylabel('Широта')
plt.grid(True)
plt.savefig("temp_gradient_100m.png", dpi=200)
plt.close()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import griddata

file_path = 'lab_komp_tech.xlsx'
df = pd.read_excel(file_path, header=2)

df.columns = ['Долгота', 'Широта', 'Глубина', 'Температура']

df_cleaned = df.dropna(subset=['Долгота', 'Широта'])

df_surface_corrected = df_cleaned[df_cleaned['Глубина'] == 5.03355]

lon = df_surface_corrected['Долгота'].values
lat = df_surface_corrected['Широта'].values
temp = df_surface_corrected['Температура'].values

lon_grid, lat_grid = np.meshgrid(np.linspace(lon.min(), lon.max(), 100),
                                 np.linspace(lat.min(), lat.max(), 100))

temp_grid = griddata((lon, lat), temp, (lon_grid, lat_grid), method='cubic')

plt.figure(figsize=(10, 6))
plt.contourf(lon_grid, lat_grid, temp_grid, levels=100, cmap='viridis')
plt.colorbar(label='Температура (°C)')
plt.title('Распределение температуры на поверхности моря')
plt.xlabel('Долгота')
plt.ylabel('Широта')
plt.grid(True)
plt.savefig("temp_gradient_poverhnost.png", dpi=200)
plt.close()
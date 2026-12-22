
import matplotlib.pyplot as plt
import numpy as np

# Parameter
d = 1.0
epsilon0 = 8.854e-12
lam = 1e-9

# Koordinat
x = np.linspace(-2.5, 2.5, 400)
y = np.linspace(0.01, 3.0, 400)

X, Y = np.meshgrid(x, y)

# Jarak kuadrat terhadap kawat dan muatan bayangan
r1 = X**2 + (Y-d)**2
r2 = X**2 + (Y+d)**2

# Menghindari singularitas di posisi kawat
mask = r1 < 0.0025

# Potensial listrik (Volt)
V = (lam/(4*np.pi*epsilon0)) * np.log(r2/r1)

# Komponen medan listrik
Ex = (lam/(2*np.pi*epsilon0)) * (X/r1 - X/r2)

Ey = (lam/(2*np.pi*epsilon0)) * ((Y-d)/r1 - (Y+d)/r2)

# Masking singularitas
V = np.ma.masked_where(mask, V)
Ex = np.ma.masked_where(mask, Ex)
Ey = np.ma.masked_where(mask, Ey)

# Visualisasi
plt.figure(figsize=(8, 7), dpi=120)

# Garis ekipotensial
levels_V = np.linspace(1, 40, 15)

cs = plt.contour(X, Y, V,levels=levels_V,colors='crimson',linewidths=1.2)

plt.clabel(cs, inline=True, fontsize=8, fmt='%.1f')

# Garis medan listrik
theta = np.linspace(0, 2*np.pi, 32, endpoint=False)
radius = 0.06

start_points = np.column_stack((radius*np.cos(theta),d + radius*np.sin(theta)))

plt.streamplot(X, Y, Ex, Ey,color='royalblue',linewidth=1.0,arrowsize=0.8,start_points=start_points,integration_direction='forward')

# Pelat konduktor
plt.axhline(0, color='black',linewidth=3,label='Pelat Konduktor (V = 0)')

# Kawat bermuatan
plt.plot(0, d, 'ro',markersize=8,label=r'Kawat Bermuatan ($+\lambda$)')

plt.title('Distribusi Potensial dan Medan Listrik 2D')
plt.xlabel('Posisi x (m)')
plt.ylabel('Posisi y (m)')

plt.xlim(-2.5, 2.5)
plt.ylim(0, 3)
plt.axis('equal')
plt.legend()
plt.grid(True)
plt.show()
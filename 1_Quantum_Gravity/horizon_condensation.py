import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# =========================================================
# SYMULACJA KONDENSACJI TOPOLOGICZNEJ (Bose-Einstein na Horyzoncie)
# =========================================================
# Symulujemy przejście od $10^N$ zindywidualizowanych nakłuć LQG
# do jednego, gładkiego, topologicznego makro-stanu (horyzontu).

fig = plt.figure(figsize=(14, 6))

def plot_horizon(ax, num_points, coherence, title):
    u = np.linspace(0, 2 * np.pi, 60)
    v = np.linspace(0, np.pi, 60)
    x = np.outer(np.cos(u), np.sin(v))
    y = np.outer(np.sin(u), np.sin(v))
    z = np.outer(np.ones(np.size(u)), np.cos(v))

    # Powierzchnia horyzontu (przezroczysta)
    ax.plot_surface(x, y, z, color='b', alpha=0.1, edgecolor='none')

    # Losowe nakłucia (Punctures / Anyons)
    np.random.seed(42)
    theta = np.random.uniform(0, 2*np.pi, num_points)
    phi = np.random.uniform(0, np.pi, num_points)
    
    px = np.sin(phi) * np.cos(theta)
    py = np.sin(phi) * np.sin(theta)
    pz = np.cos(phi)

    # Jeśli jest kondensacja (coherence high), punkty zlewają się w linie sił/sieć uśrednioną
    if coherence == 0:
        # Stan chaotyczny (Każdy punkt LQG jest niezależny - ogromna entropia)
        ax.scatter(px, py, pz, color='red', s=20, alpha=0.8)
    else:
        # Stan skondensowany (String-net condensation) - wszystkie tworzą jednolitą sieć
        ax.plot_trisurf(px, py, pz, color='magenta', alpha=0.5, linewidth=0.5, antialiased=True)
        ax.scatter(0, 0, 0, color='gold', s=200, label='Global Z_2^3 Singlet')
        ax.legend()

    ax.set_title(title, fontsize=13)
    ax.axis('off')

# Wykres 1: Przed kondensacją (Gorący wczesny Wszechświat / UV)
ax1 = fig.add_subplot(121, projection='3d')
plot_horizon(ax1, 400, 0, 'Wysoka Energia (UV): $10^{120}$ niezależnych węzłów LQG\n(Chaotyczna Entropia = Duża Stała Kosmologiczna)')

# Wykres 2: Po kondensacji Topologicznej (Nasz dzisiejszy Wszechświat / IR)
ax2 = fig.add_subplot(122, projection='3d')
plot_horizon(ax2, 400, 1, 'Niska Energia (IR): Topologiczna Kondensacja (Holographic BEC)\nCały horyzont działa jako 1 globalny układ $Z_2^3$')

plt.tight_layout()
plt.savefig('/home/user/horizon_condensation.png', dpi=300)
print("Wizualizacja Kondensacji Horyzontu została wygenerowana.")

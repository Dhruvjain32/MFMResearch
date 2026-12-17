import numpy as np
import matplotlib.pyplot as plt
from MFMPrism import H_prism

def dipole_test():
    z = np.logspace(0, 2, 100)

    Hx, Hy, Hz = H_prism(0, 0, z, w=1, h=1)
    Hz_dipole = 1 / (2 * np.pi * z**3)


    plt.loglog(z, Hz, label='w=1 h=1')
    plt.loglog(z, Hz_dipole, "--", label='Dipole')
    plt.xlabel('z')
    plt.ylabel('Hz')
    plt.title('Magnetic Field of a Prism vs Dipole')
    plt.legend()
    plt.show()

def ratio_test():
    ratio = np.logspace(-3, 3, 300)

    Hx, Hy, Hz = H_prism(0, 0, 0, w=1, h=ratio)

    plt.figure()
    plt.semilogx(ratio, Hx, label="Hx")
    plt.semilogx(ratio, Hy, "--", label="Hy")
    plt.semilogx(ratio, Hz, label="Hz")

    for r, name in [(0.01, "slab"), (1, "cube"), (100, "pillar")]:
        plt.axvline(r, color="gray", linestyle="--", linewidth=1)
        plt.text(r, -0.5, name, rotation=90, ha="right", va="center")

    for value in [-1, -1/3, 0]:
        plt.axhline(value, color="gray", linestyle=":", linewidth=1)


    
    plt.xlabel("Height-to-Width Ratio (h/w)")
    plt.ylabel("H / M")
    plt.legend()
    plt.tight_layout()

    plt.savefig("center_field_vs_ratio.png", dpi=200)

    plt.show()


ratio_test()
# dipole_test()
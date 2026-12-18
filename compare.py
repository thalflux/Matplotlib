import numpy as np
import matplotlib.pyplot as plt

trimestres = ["T1", "T2", "T3", "T4"]
ventes_2025 = [120, 145, 132, 168]
ventes_2026 = [98, 110, 126, 141]


x = np.arange(len(trimestres))

w = 0.36

fig, ax = plt.subplots(figsize = (8.6, 4.4))

b1 = ax.bar(x - w / 2, ventes_2025, w, label = "2025")
b2 = ax.bar(x + w / 2, ventes_2026, w, label = "2026")

ax.bar_label(b1, padding = 3, fontweight = "bold")
ax.bar_label(b2, padding = 3, fontweight = "bold")
ax.set_xticks(x)

ax.set_xticklabels(trimestres)
ax.set_ylim(0, 190)
ax.set_ylabel("Milliers de FCFA")
ax.set_title("Ventes par trimestres : 2025 contres 2026")
ax.legend()

plt.show()
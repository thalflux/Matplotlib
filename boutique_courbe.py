import matplotlib.pyplot as plt

mois = [1, 2, 3, 4, 5, 6]
boutique_a = [80, 88, 92, 101, 110, 118]
boutique_b = [95, 99, 104, 108, 112, 116]

fig, ax = plt.subplots()

ax.plot(mois, boutique_a, color = "#6C3CE9", linewidth = 3, marker = "o", label = "Boutique A")

ax.plot(mois, boutique_b, color = "green", linewidth = 3, marker = "x", label = "Boutique B")

ax.set_title("Ventes Mensuelles (milliers FCFA)")
ax.legend()
plt.show()
import matplotlib.pyplot as plt

produits = ["Riz", "Huile", "Sucre", "Lait", "Pain", "Fruits"]
ventes = [142, 98, 76, 64, 121, 88]

couleurs = ['#6C3CE9', '#2563EB', '#0E9F8A','#F59E0B', '#EC4899', '#16A34A']

fig, ax = plt.subplots(figsize = (8.6, 4.6))

barres = ax.bar(produits, ventes, color = couleurs, edgecolor = "white", linewidth = 2, width = 0.62)

ax.bar_label(barres, padding = 4, fontweight = "bold")

ax.set_ylim(0, 160)
ax.set_title("Produits les plus vendus de ce mois ci")

plt.show()
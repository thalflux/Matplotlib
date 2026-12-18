import matplotlib.pyplot as plt

produits = ["Riz", "Huile", "Sucre", "Lait", "Pain", "Fruits"]
ventes = [142, 98, 76, 64, 121, 88]

fig, ax = plt.subplots(figsize = (8.6, 4.6))

ax.bar(produits, ventes, width = 0.62)

ax.set_title("Produits les plus vendus ce mois-ci")
ax.set_ylabel("Unites vendues")
ax.set_ylim(0, 160)

plt.show()
import matplotlib.pyplot as plt 

jours = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]

ventes = [42, 55, 48, 61, 74, 96, 83]

fig, ax = plt.subplots(10.5, 8)

ax.plot(jours, ventes, color = "green", linewidth = 3, marker = "o")

ax.set_title("Ventes De La Semaine")

fig.tight_layout()
#figsize(10.4, 8)  Recherche car sa passe pas :
plt.show()
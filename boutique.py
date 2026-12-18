import matplotlib.pyplot as plt 
import numpy as np

jours = np.array(["Lun", " Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"])
ventes = np.array([12, 30, 5, 89, 25, 55, 100])

plt.plot(jours, ventes)
plt.title("Graphique de ventes")
plt.xlabel("Les jours")
plt.ylabel("Les quantites vendu")

plt.show()
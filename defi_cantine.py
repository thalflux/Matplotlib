import matplotlib.pyplot as plt
import numpy as np

jours = np.array(["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"])
valeurs = np.array([132, 145, 98, 151, 168, 74, 60])

fig, ax = plt.subplots()
ax.plot(jours, valeurs, marker="x", markerfacecolor = "#6C3C57", markeredgecolor = "yellow")

ax.set_title("Graphique Nourriture Consommée", fontsize=20, fontweight=700, color="#6C3CE9")
ax.set_xlabel("Jours")
ax.set_ylabel("Quantité consommée")

def jour_du_maximum(jours, valeurs):
    indice = np.argmax(valeurs)        # Trouve l'indice de la valeur maximale dans le np.array
    return jours[indice], valeurs[indice]

def total(valeurs):
    return np.sum(valeurs)             # Calcule directement la somme du tableau NumPy

# Appel des fonctions pour récupérer les résultats
jour_max, valeur_max = jour_du_maximum(jours, valeurs)
somme_totale = total(valeurs)

print(f"Jour le plus chargé : {jour_max} ({valeur_max})")
print(f"Total consommé : {somme_totale}")

plt.show()
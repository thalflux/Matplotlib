import matplotlib.pyplot as plt

villes = ["Lome", "Kara", "Sokode", "Atakpame", "Dapaong"]

commandes = [156, 95, 73, 61, 48]

#Trier du plus petit au plus grand : Le plus grand finit en haut 

couples = sorted(zip(commandes, villes))

valeurs = [c[0] for c in couples]
noms = [c[1] for c in couples]

fig, ax = plt.subplots(figsize = (8.6, 4.4))
ax.barh(noms, valeurs, height = 0.6)
ax.set_xlabel("Commande du mois")

ax.set_title("Commande par ville, classement tie")

plt.show()
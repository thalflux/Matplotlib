import matplotlib.pyplot as plt 

jours = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]
ventes = [42, 55, 48, 61, 74, 96, 83]

fig, ax = plt.subplots()

ax.plot(jours, ventes, color = "yellow", linewidth = 3, marker = "x")

ax.grid(axis = "y", alpha = 0.30)
ax.set_axisbelow(True)

ax.set_title("Ventes de la Semaine")
plt.show()
import matplotlib.pyplot as plt 

jours = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]
ventes = [42, 55, 48, 61, 74, 96, 83]

fig, ax = plt.subplots()

ax.plot(jours, ventes, color = "green", linewidth = 3, marker = "s")

ax.grid(axis = "y", alpha = 0.3, linestyle = "-.")

ax.set_axisbelow(True)
ax.set_title("Ventes de la semaine")

plt.show()
import matplotlib.pyplot as plt

jours = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]
ventes = [42, 55, 48, 61, 74, 96, 83]

fig, ax = plt.subplots()

ax.plot(jours, ventes, color = "green", linewidth = 3, marker = "o")

ax.fill_between(jours, ventes, color = "yellow", alpha = 0.88)

ax.set_title("Ventes de Semaine")

plt.show()
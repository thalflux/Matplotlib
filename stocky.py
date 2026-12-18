import matplotlib.pyplot as plt

jours = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]

stock = [120, 104, 88, 73, 55, 38, 61]

fig, ax = plt.subplots()

ax.axhspan(0, 50, color = "green", alpha = 0.10)

ax.plot(jours, stock, color = "yellow", linewidth = 3, marker = "o")

ax.axhline(50, color = "skyblue", linestyle = "-.", linewidth = 2)

ax.grid(axis = "y", color= "darkred")

ax.set_axisbelow(True)

ax.set_title("Stock De Riz (sacs)")

ax.set_ylabel("Sacs en reserve")

plt.show()
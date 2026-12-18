import matplotlib.pyplot as plt

heures = [6, 9, 12, 15, 18, 21]
temperature = [24, 28, 31, 32, 29, 26]

fig, ax = plt.subplots()

ax.plot(heures, temperature, color = "red", linewidth = 3, marker = "s")

ax.set_xlim(0, 24)
ax.set_ylim(18, 36)

ax.set_xlabel("Heures de la journee")
ax.set_ylabel("Temperature")

plt.show()
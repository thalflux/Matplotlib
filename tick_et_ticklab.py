import matplotlib.pyplot as plt

heures = [0, 3, 6, 9, 12, 15, 18, 21, 14]
temperature = [25, 24, 24, 28, 31, 32, 29, 27, 25]

fig, ax = plt.subplots()

ax.plot(heures, temperature, color = "darkred", linewidth = 3, marker = "x")

ax.set_xticks(heures)



ax.set_xticklabels(f"{h} h" for h in heures)




ax.set_xlabel("Heure de journee")
ax.set_ylabel("Temperature")

plt.show()
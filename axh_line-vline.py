import matplotlib.pyplot as plt 

devoirs = [1, 2, 3, 4, 5, 6]
notes = [8, 11, 9, 13, 14, 16]

fig, ax = plt.subplots()

ax.plot(devoirs, notes, color = "yellow", linewidth = 3, marker = "s")
ax.axhline(10, color = "red", linestyle = "--", linewidth = 2, label = "Moyen a atteindre")

ax.set_xlabel("Numero du devoir")
ax.set_ylabel("Note obtenue pour ce devoir / 20")
ax.legend()
plt.show()
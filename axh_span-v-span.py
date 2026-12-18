import matplotlib.pyplot as plt
jours = [1, 2, 3, 4, 5, 6, 7]
charge = [48, 55, 71, 63, 58, 73, 52]

fig, ax = plt.subplots()

ax.axhspan(65, 85, color = "yellow", alpha = 0.1)
ax.axhline(65, color = "red", linewidth = 3, linestyle = "--")

ax.plot(jours, charge, color = "purple", linewidth = 3, marker = "o")

ax.text(1.1, 78, "Zone de surcharge", color = "darkred", fontweight = "bold")

ax.set_ylim(0, 85)
ax.set_xlabel("Jour")
ax.set_ylabel("Charge (%)")

plt.show()

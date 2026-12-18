import matplotlib.pyplot as plt 

heures = [6, 9, 12, 15, 18, 21]
temperature = [24, 28, 31, 32, 29, 26]

fig, ax = plt.subplots()

ax.plot(heures, temperature, color = "yellow", marker = "s")

ax.set_title("Temperature au fil de la journee", color = "red", fontsize = 15)

ax.set_xlabel("Heures")
ax.set_ylabel("Temperature")


plt.show()
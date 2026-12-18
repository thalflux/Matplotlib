import matplotlib.pyplot as plt 

heures = [ 6, 9, 12, 15, 18, 21]
temperature = [24, 28, 31, 32, 29, 26]

fig, ax = plt.subplots()

ax.plot(heures, temperature, color = "yellow", linewidth = 3, marker = "s")

ax.set_xticks(heures)
ax.set_xticklabels(f"{h} h" for h in heures)
ax.annotate("Maximum vers 15 h", xy = (15, 32), xytext = (16.5, 34), fontweight = "bold", arrowprops = dict(arrowstyle = "->", lw = 1.8))

ax.set_ylim(18, 36)

plt.show()
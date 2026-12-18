import matplotlib.pyplot as plt 
x = [0, 1, 2, 3, 4, 5]
reel = [10, 14, 13, 18, 22, 21]
objectif = [12, 12, 12, 12, 12, 12]

fig, ax = plt.subplots()

ax.plot(x, reel, marker = "o", linewidth = 3, color = "#6C3CE9")

ax.plot(x, objectif, color = "yellow", linewidth = 2, linestyle = "--")

plt.show()
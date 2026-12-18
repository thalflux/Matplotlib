import matplotlib.pyplot as plt

jours = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]
matin = [23, 24, 22, 25, 26, 24, 23]
soir = [31, 32, 30, 33, 34, 32, 31]

def ecarts(matin, soir):
    return [s - m for m, s in zip(matin, soir)]

# Calcul des écarts
liste_ecarts = ecarts(matin, soir)
print("Écarts par jour (°C) :", liste_ecarts)
print("Écart moyen (°C) :", sum(liste_ecarts) / len(liste_ecarts))

# Création du graphique
fig, ax = plt.subplots(figsize=(8.5, 4.5))

ax.plot(jours, matin, color="blue", marker="o", label="Matin (7 h)")
ax.plot(jours, soir, color="orange", marker="s", label="Soir (17 h)")
ax.fill_between(jours, matin, soir, color="red", alpha=0.2, label="Écart")


for i in range(len(jours)):
    milieu = (matin[i] + soir[i]) / 2
    ax.text(jours[i], milieu, f"+{liste_ecarts[i]}°C",
            ha="center", va="center", fontsize=9, fontweight="bold", color="darkred")

ax.set_ylim(18, 38)
ax.set_ylabel("Température (°C)")
ax.set_title("Évolution des températures et écarts matin/soir")
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.show()
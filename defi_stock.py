import matplotlib.pyplot as plt

jours = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
stock = [140, 120, 115, 102, 90, 78, 65, 54, 44, 36, 82, 70, 58, 47]

# --- Définition des fonctions ---
def jours_en_danger(stock, seuil):
    return sum(1 for s in stock if s < seuil)

def premier_jour_en_danger(jours, stock, seuil):
    for j, s in zip(jours, stock):
        if s < seuil:
            return j
    return None

def stock_minimum(stock):
    return min(stock)

def jours_confortables(stock, seuil):
    return sum(1 for s in stock if s >= seuil)

# --- Appels des fonctions et affichage console ---
seuil_danger = 50
seuil_confort = 100

print("Nombre de jours en danger (< 50) :", jours_en_danger(stock, seuil_danger))
print("Premier jour en danger :", premier_jour_en_danger(jours, stock, seuil_danger))
print("Stock minimum atteint :", stock_minimum(stock))
print("Nombre de jours confortables (>= 100) :", jours_confortables(stock, seuil_confort))

# --- Graphique ---
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(jours, stock, color="purple", marker="s", linewidth=2, label="Stock de sacs de riz")

# Zone de danger
ax.axhspan(0, seuil_danger, color="red", alpha=0.2)
ax.axhline(seuil_danger, color="darkred", linestyle="--", label="Seuil de réassort (50 sacs)")
ax.text(1.1, 30, "Zone de danger", color="darkred", fontweight="bold")

# Zone confortable
ax.axhspan(seuil_confort, 150, color="green", alpha=0.2)
ax.axhline(seuil_confort, color="green", linestyle=":", label="Seuil de confort (100 sacs)")

# Réassort
ax.axvline(11, color="green", linestyle="--", label="Réassort (Jour 11)")

ax.grid(axis="y", alpha=0.3)
ax.set_title("Stock Magasin")
ax.set_xlabel("Jours")
ax.set_ylabel("Stock Disponible")
ax.set_ylim(0, 150)
ax.set_xticks(jours)
ax.set_axisbelow(True)
ax.legend()

plt.show()
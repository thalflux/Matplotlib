import matplotlib.pyplot as plt

heures = [6, 8, 10, 12, 14, 16, 18, 20, 22]
temperature = [24, 26, 29, 31, 32, 31, 29, 27, 25]


def temperature_maximal(temperature):
    return max(temperature)

def heures_du_maximale(heures, temperature):
    temp_max = max(temperature)
    idx = temperature.index(temp_max)  
    return heures[idx]                 

def etiquettes_heures(heures):
    return [f"{h} H" for h in heures]

def amplitude(temperature):
    return max(temperature) - min(temperature)


t_max = temperature_maximal(temperature)
h_max = heures_du_maximale(heures, temperature)
amp = amplitude(temperature)

print(f"Température maximale : {t_max} °C")
print(f"Heure du maximum : {h_max} H")
print(f"Amplitude thermique : {amp} °C")


fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(heures, temperature, color="purple", linewidth=3, marker="o", label="Température")
ax.fill_between(heures, temperature, color="yellow", alpha=0.30)
ax.axhline(t_max, color="red", linestyle="--", alpha=0.6, label=f"Max ({t_max}°C)")


ax.annotate(
    f"Le Maximum ({h_max}h)",
    xy=(h_max, t_max),
    xytext=(h_max + 1, t_max + 2),
    arrowprops=dict(arrowstyle="->", lw=1.8)
)

ax.set_title("Température de la journée")
ax.set_xlabel("Heures")
ax.set_ylabel("Température (°C)")

ax.set_xticks(heures)
ax.set_xticklabels(etiquettes_heures(heures))

ax.set_xlim(5, 24)
ax.set_ylim(18, 36)
ax.grid(True)
ax.set_axisbelow(True)
ax.legend()

fig.tight_layout()
plt.show()
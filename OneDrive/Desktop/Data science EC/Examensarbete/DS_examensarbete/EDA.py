import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Konfigurationer 
INPUT   = "hm_reviews.csv"
OUTPUT = "eda_output"
os.makedirs(OUTPUT, exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted")
colors = ["#e63946", "#f4a261", "#f9c74f", "#90be6d", "#43aa8b"]

# Ladda upp data 
df = pd.read_csv(INPUT)


total   = len(df)
pos_andel = (df["rating"] >= 4).sum() / total * 100
neg_andel = (df["rating"] <= 2).sum() / total * 100
neu_andel = (df["rating"] == 3).sum() / total * 100

print("STATISTISK ÖVERSIKT:")

print(f" Totalt antal recensioner  : {total:,}")
print(f" Positiva (4-5 ⭐)        : {pos_andel:.1f}%")
print(f" Neutrala (3 ⭐)          : {neu_andel:.1f}%")
print(f" Negativa (1-2 ⭐)        : {neg_andel:.1f}%")
print(f" Genomsnittsbetyg         : {df['rating'].mean():.2f} ⭐")
print(f" Medianbetyg      : {df['rating'].median():.1f} ⭐")
counts = df["rating"].value_counts().sort_index()
print(f"Fördelning av recensioner per rating:\n{counts.to_string()}\n")


# PLOT – Antal recensioner för varje rating

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Rating-fördelning", fontsize=15, fontweight="bold")

pct    = (counts / counts.sum() * 100).round(1)

# Stapeldiagram
bars = axes[0].bar(counts.index.astype(str), counts.values,
                       color=colors[:len(counts)], edgecolor="white", linewidth=0.8)
for bar, p in zip(bars, pct):
        axes[0].text(bar.get_x() + bar.get_width() / 2,
                     bar.get_height() + counts.max() * 0.01,
                     f"{p}%", ha="center", va="bottom", fontsize=10)
axes[0].set_xlabel("Rating")
axes[0].set_ylabel("Antal recensioner")
axes[0].set_title("Andel recensioner per rating")

    # Cirkeldiagram
axes[1].pie(counts.values, labels=[f"⭐ {i}" for i in counts.index],
                autopct="%1.1f%%", colors=colors[:len(counts)],
                startangle=140, pctdistance=0.82,
                wedgeprops=dict(edgecolor="white", linewidth=1.5))
axes[1].set_title("Andel recensioner per rating")

plt.tight_layout()
plt.savefig(f"{OUTPUT}/01_ratingfordelning.png", dpi=150, bbox_inches="tight")
plt.show()

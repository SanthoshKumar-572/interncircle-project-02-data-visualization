"""
InternCircle Project 02 - Data Visualization with Matplotlib & Seaborn
Author: Santhosh Kumar R

Generates every chart used in the notebook and the live dashboard.
Datasets (bundled in data/): tips, flights, iris, penguins
Run:  python visualization.py
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
CHARTS = os.path.join(BASE, "charts")
os.makedirs(CHARTS, exist_ok=True)

# ---------- consistent style ----------
sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 150,
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
})
COLORS = ["#2563eb", "#f59e0b", "#10b981", "#ef4444", "#8b5cf6", "#06b6d4"]

tips = pd.read_csv(os.path.join(DATA, "tips.csv"))
flights = pd.read_csv(os.path.join(DATA, "flights.csv"))
iris = pd.read_csv(os.path.join(DATA, "iris.csv"))
penguins = pd.read_csv(os.path.join(DATA, "penguins.csv")).dropna()
tips["tip_pct"] = tips["tip"] / tips["total_bill"] * 100
day_order = ["Thur", "Fri", "Sat", "Sun"]


def save(fig, name):
    path = os.path.join(CHARTS, name)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print("saved", name)
    return path


# 1. Line chart (Matplotlib) - passengers over years
yearly = flights.groupby("year")["passengers"].sum()
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.plot(yearly.index, yearly.values, marker="o", color=COLORS[0], linewidth=2.5)
ax.fill_between(yearly.index, yearly.values, alpha=0.15, color=COLORS[0])
ax.set_title("Air Passengers per Year (1949-1960)")
ax.set_xlabel("Year"); ax.set_ylabel("Total passengers (thousands)")
for x, y in [(yearly.index[0], yearly.values[0]), (yearly.index[-1], yearly.values[-1])]:
    ax.annotate(f"{y:,}", (x, y), textcoords="offset points", xytext=(0, 10), ha="center", fontweight="bold")
save(fig, "01_line_passengers_per_year.png")

# 2. Bar chart (Matplotlib) - average bill by day
avg_bill = tips.groupby("day")["total_bill"].mean().reindex(day_order)
fig, ax = plt.subplots(figsize=(8, 4.6))
bars = ax.bar(avg_bill.index, avg_bill.values, color=COLORS[:4], edgecolor="white")
ax.bar_label(bars, fmt="$%.2f", padding=3, fontweight="bold")
ax.set_title("Average Total Bill by Day")
ax.set_xlabel("Day"); ax.set_ylabel("Average total bill ($)")
ax.set_ylim(0, avg_bill.max() * 1.2)
save(fig, "02_bar_avg_bill_by_day.png")

# 3. Histogram + KDE (Seaborn) - distribution of total bill
fig, ax = plt.subplots(figsize=(8.5, 4.6))
sns.histplot(tips["total_bill"], bins=20, kde=True, color=COLORS[0], ax=ax)
ax.axvline(tips["total_bill"].mean(), color=COLORS[3], linestyle="--",
           label=f"Mean = ${tips['total_bill'].mean():.2f}")
ax.axvline(tips["total_bill"].median(), color=COLORS[2], linestyle=":",
           label=f"Median = ${tips['total_bill'].median():.2f}")
ax.set_title("Distribution of Total Bill")
ax.set_xlabel("Total bill ($)"); ax.set_ylabel("Number of tables")
ax.legend()
save(fig, "03_histogram_total_bill.png")

# 4. Box plot (Seaborn) - tip by day
fig, ax = plt.subplots(figsize=(8.5, 4.6))
sns.boxplot(data=tips, x="day", y="tip", order=day_order, hue="day",
            palette="Set2", legend=False, ax=ax)
ax.set_title("Tip Amount by Day (Box Plot)")
ax.set_xlabel("Day"); ax.set_ylabel("Tip ($)")
save(fig, "04_boxplot_tip_by_day.png")

# 5. Violin plot (Seaborn) - bill by time and sex
fig, ax = plt.subplots(figsize=(8.5, 4.8))
sns.violinplot(data=tips, x="time", y="total_bill", hue="sex", split=True,
               palette="pastel", inner="quartile", ax=ax)
ax.set_title("Total Bill by Time of Day and Sex (Violin Plot)")
ax.set_xlabel("Time"); ax.set_ylabel("Total bill ($)")
save(fig, "05_violin_bill_by_time_sex.png")

# 6. Scatter plot (Seaborn) - bill vs tip
fig, ax = plt.subplots(figsize=(8.5, 5))
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="day", size="size",
                sizes=(30, 220), alpha=0.75, palette="deep", ax=ax)
# trend line
z = np.polyfit(tips["total_bill"], tips["tip"], 1)
xs = np.linspace(tips["total_bill"].min(), tips["total_bill"].max(), 50)
ax.plot(xs, np.polyval(z, xs), color=COLORS[3], linestyle="--", label="Trend line")
ax.set_title("Total Bill vs Tip (bubble size = party size)")
ax.set_xlabel("Total bill ($)"); ax.set_ylabel("Tip ($)")
ax.legend(title="")
save(fig, "06_scatter_bill_vs_tip.png")

# 7. Heatmap (Seaborn) - flights month x year
pivot = flights.pivot(index="month", columns="year", values="passengers")
month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
pivot = pivot.reindex(month_order)
fig, ax = plt.subplots(figsize=(10, 5.2))
sns.heatmap(pivot, annot=True, fmt="d", cmap="YlGnBu", linewidths=0.5, ax=ax)
ax.set_title("Air Passengers by Month and Year (Heatmap)")
ax.set_xlabel("Year"); ax.set_ylabel("Month")
save(fig, "07_heatmap_flights.png")

# 8. Correlation heatmap (Seaborn) - iris numeric features
fig, ax = plt.subplots(figsize=(7.5, 6))
corr = iris.drop(columns=["species"]).corr(numeric_only=True)
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1,
            square=True, linewidths=0.5, ax=ax)
ax.set_title("Iris Feature Correlation Heatmap")
save(fig, "08_correlation_heatmap_iris.png")

# 9. Count plot (Seaborn) - penguins by species and island
fig, ax = plt.subplots(figsize=(8.5, 4.8))
sns.countplot(data=penguins, x="species", hue="island", palette="Set2", ax=ax)
for c in ax.containers:
    ax.bar_label(c, padding=2)
ax.set_title("Penguins by Species and Island (Count Plot)")
ax.set_xlabel("Species"); ax.set_ylabel("Count")
save(fig, "09_countplot_penguins.png")

# 10. Pie / donut chart (Matplotlib) - share of tips by day
share = tips.groupby("day")["tip"].sum().reindex(day_order)
fig, ax = plt.subplots(figsize=(7, 5))
ax.pie(share.values, labels=[f"{d}\n${v:.0f}" for d, v in share.items()],
       autopct="%1.1f%%", startangle=90, colors=COLORS[:4],
       wedgeprops=dict(width=0.45, edgecolor="white"))
ax.set_title("Share of Total Tips by Day (Donut Chart)")
save(fig, "10_donut_tip_share_by_day.png")

# 11. KDE plot (Seaborn) - petal length by species
fig, ax = plt.subplots(figsize=(8.5, 4.6))
for i, sp in enumerate(sorted(iris["species"].unique())):
    sns.kdeplot(iris.loc[iris["species"] == sp, "petal_length"],
                fill=True, alpha=0.35, label=sp, color=COLORS[i], ax=ax)
ax.set_title("Petal Length Distribution by Iris Species (KDE)")
ax.set_xlabel("Petal length (cm)"); ax.set_ylabel("Density")
ax.legend(title="Species")
save(fig, "11_kde_petal_length.png")

# 12. Pair plot (Seaborn) - iris
g = sns.pairplot(iris, hue="species", palette="deep", corner=True,
                 plot_kws=dict(alpha=0.7, s=28))
g.figure.suptitle("Iris Pair Plot - All Feature Pairs by Species", y=1.02,
                  fontsize=14, fontweight="bold")
g.figure.savefig(os.path.join(CHARTS, "12_pairplot_iris.png"),
                 dpi=150, bbox_inches="tight")
plt.close(g.figure)
print("saved 12_pairplot_iris.png")

# 13. Strip + box combo (Seaborn) - penguin body mass by species
fig, ax = plt.subplots(figsize=(8.5, 4.8))
sns.boxplot(data=penguins, x="species", y="body_mass_g", hue="species",
            palette="pastel", legend=False, ax=ax)
sns.stripplot(data=penguins, x="species", y="body_mass_g", color="black",
              alpha=0.35, size=3.5, jitter=True, ax=ax)
ax.set_title("Penguin Body Mass by Species (Box + Strip Plot)")
ax.set_xlabel("Species"); ax.set_ylabel("Body mass (g)")
save(fig, "13_box_strip_penguin_mass.png")

# 14. Multi-panel dashboard figure (Matplotlib subplots)
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Restaurant Tips - 4-Panel Summary Dashboard",
             fontsize=16, fontweight="bold")
sns.barplot(data=tips, x="day", y="total_bill", order=day_order, hue="day",
            palette="viridis", legend=False, ax=axes[0, 0], errorbar=None)
axes[0, 0].set_title("Avg bill by day"); axes[0, 0].set_ylabel("Avg bill ($)")
sns.histplot(tips["tip_pct"], bins=18, kde=True, color=COLORS[4], ax=axes[0, 1])
axes[0, 1].set_title("Tip % distribution"); axes[0, 1].set_xlabel("Tip (% of bill)")
sns.boxplot(data=tips, x="smoker", y="total_bill", hue="smoker",
            palette="Set3", legend=False, ax=axes[1, 0])
axes[1, 0].set_title("Bill: smokers vs non-smokers"); axes[1, 0].set_ylabel("Bill ($)")
size_tip = tips.groupby("size")["tip"].mean()
axes[1, 1].plot(size_tip.index, size_tip.values, marker="s",
                color=COLORS[1], linewidth=2.5)
axes[1, 1].set_title("Avg tip by party size")
axes[1, 1].set_xlabel("Party size"); axes[1, 1].set_ylabel("Avg tip ($)")
save(fig, "14_dashboard_4panel_tips.png")


# 15. Bar chart (Seaborn) - average tip by day (required chart)
fig, ax = plt.subplots(figsize=(8, 4.6))
avg_tip = tips.groupby("day")["tip"].mean().reindex(day_order)
bars = ax.bar(avg_tip.index, avg_tip.values, color=COLORS[:4], edgecolor="white")
ax.bar_label(bars, fmt="$%.2f", padding=3, fontweight="bold")
ax.set_title("Average Tip by Day")
ax.set_xlabel("Day"); ax.set_ylabel("Average tip ($)")
ax.set_ylim(0, avg_tip.max() * 1.2)
save(fig, "15_bar_avg_tip_by_day.png")

# 16. Correlation heatmap (Seaborn) - Tips numeric columns (required chart)
fig, ax = plt.subplots(figsize=(7.5, 6))
corr_tips = tips[["total_bill", "tip", "size", "tip_pct"]].corr(numeric_only=True)
sns.heatmap(corr_tips, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1,
            square=True, linewidths=0.5, ax=ax)
ax.set_title("Tips Dataset - Correlation Heatmap")
save(fig, "16_correlation_heatmap_tips.png")

# ---------- key insights (printed + reused in README/dashboard) ----------
print("\n--- KEY INSIGHTS ---")
print(f"Tips rows={len(tips)}  avg bill=${tips['total_bill'].mean():.2f}  "
      f"avg tip=${tips['tip'].mean():.2f}  avg tip%={tips['tip_pct'].mean():.1f}%")
print("Avg bill by day:\n", avg_bill.round(2).to_string())
print(f"Bill-tip correlation = {tips['total_bill'].corr(tips['tip']):.3f}")
print(f"Flights {yearly.index[0]}={yearly.values[0]:,} -> {yearly.index[-1]}={yearly.values[-1]:,} "
      f"({(yearly.values[-1]/yearly.values[0]-1)*100:.0f}% growth)")
print("Iris petal length/width correlation =",
      round(iris['petal_length'].corr(iris['petal_width']), 3))
print(penguins.groupby('species')['body_mass_g'].mean().round(0).to_string())
print("All charts done:", len(os.listdir(CHARTS)))

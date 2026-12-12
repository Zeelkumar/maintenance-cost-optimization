from pathlib import Path
import matplotlib.pyplot as plt
from simulation import run_monte_carlo

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "images"
IMAGES.mkdir(exist_ok=True)

results = run_monte_carlo(iterations=1000)
summary = results.groupby("Policy").mean(numeric_only=True)

plt.style.use("ggplot")

COLORS = ["#2563eb", "#059669"]


def save_chart(metric, title, ylabel, filename):

    fig, ax = plt.subplots(figsize=(10, 6))

    bars = ax.bar(
        summary.index,
        summary[metric],
        color=COLORS,
        width=0.5
    )

    ax.bar_label(bars, fmt="%.2f", padding=5)
    ax.set_title(title, fontsize=16, fontweight="bold")
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, summary[metric].max() * 1.2)

    plt.tight_layout()
    plt.savefig(IMAGES / filename, dpi=200)
    plt.close()


# 1. Total cost comparison
save_chart(
    "Total Cost",
    "Maintenance Policy Cost Comparison",
    "Average Cost ($)",
    "total-cost-comparison.png"
)

# 2. Downtime comparison
save_chart(
    "Downtime Minutes",
    "Maintenance Downtime Comparison",
    "Average Downtime (Minutes)",
    "downtime-comparison.png"
)

# 3. Technician visits
save_chart(
    "Technician Visits",
    "Technician Visit Comparison",
    "Average Number of Visits",
    "technician-visits.png"
)

# 4. Cost per operating hour
save_chart(
    "Cost per Operating Hour",
    "Maintenance Cost per Operating Hour",
    "Cost per Hour ($)",
    "cost-per-hour.png"
)

# 5. Cost breakdown
summary[
    ["Hardware Cost", "Labour Cost", "Downtime Cost"]
].plot(
    kind="bar",
    stacked=True,
    figsize=(10, 6),
    color=["#2563eb", "#f59e0b", "#059669"]
)

plt.title("Maintenance Cost Breakdown")
plt.ylabel("Average Cost ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(IMAGES / "cost-breakdown.png", dpi=200)
plt.close()

# 6. Monte Carlo cost distribution
plt.figure(figsize=(12, 6))

for policy, color in zip(["Current", "Proposed"], COLORS):
    plt.hist(
        results.loc[results["Policy"] == policy, "Total Cost"],
        bins=30,
        alpha=0.65,
        label=policy,
        color=color
    )

plt.title("Monte Carlo Maintenance Cost Distribution")
plt.xlabel("Total Maintenance Cost ($)")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig(IMAGES / "cost-distribution.png", dpi=200)
plt.close()

print("All six visualizations generated successfully.")

import numpy as np
import pandas as pd

# Original academic report assumptions
FAN_LIFE = np.arange(1000, 2000, 100)

FAN_PROB = [
    0.10, 0.15, 0.20, 0.20, 0.15,
    0.10, 0.04, 0.03, 0.02, 0.01
]

ARRIVAL_TIME = [20, 30, 45]
ARRIVAL_PROB = [0.15, 0.50, 0.35]

FAN_COST = 32
LABOUR_RATE = 30
DOWNTIME_RATE = 10

REPAIR_TIME = {1: 20, 2: 30, 3: 40}


def simulate_policy(
    policy,
    target_replacements=45,
    seed=42,
    fan_cost=FAN_COST,
    labour_rate=LABOUR_RATE,
    downtime_rate=DOWNTIME_RATE
):
    if policy not in ["Current", "Proposed"]:
        raise ValueError("Invalid maintenance policy")

    rng = np.random.default_rng(seed)

    lives = rng.choice(
        FAN_LIFE, size=3, p=FAN_PROB
    )

    replaced = 0
    operating_hours = 0
    events = []

    while replaced < target_replacements:

        failure_time = lives.min()
        operating_hours += failure_time
        lives = lives - failure_time

        failed = np.where(lives == 0)[0]

        if policy == "Proposed":
            indexes = np.arange(3)
        else:
            indexes = failed

        units = len(indexes)

        arrival = rng.choice(
            ARRIVAL_TIME, p=ARRIVAL_PROB
        )

        repair = REPAIR_TIME[units]
        downtime = arrival + repair

        hardware = units * fan_cost
        labour = repair / 60 * labour_rate
        downtime_cost = downtime * downtime_rate

        replaced += units

        events.append({
            "Policy": policy,
            "Visit": len(events) + 1,
            "Fans Replaced": units,
            "Operating Hours": operating_hours,
            "Arrival Time": arrival,
            "Repair Time": repair,
            "Downtime Minutes": downtime,
            "Hardware Cost": hardware,
            "Labour Cost": labour,
            "Downtime Cost": downtime_cost,
            "Total Cost": hardware + labour + downtime_cost
        })

        lives[indexes] = rng.choice(
            FAN_LIFE, size=units, p=FAN_PROB
        )

    return pd.DataFrame(events)


def summarize(df):

    hours = df["Operating Hours"].max()
    total_cost = df["Total Cost"].sum()

    return {
        "Total Cost": total_cost,
        "Hardware Cost": df["Hardware Cost"].sum(),
        "Labour Cost": df["Labour Cost"].sum(),
        "Downtime Cost": df["Downtime Cost"].sum(),
        "Technician Visits": len(df),
        "Fans Replaced": df["Fans Replaced"].sum(),
        "Downtime Minutes": df["Downtime Minutes"].sum(),
        "Operating Hours": hours,
        "Cost per Operating Hour": total_cost / hours
    }


def run_monte_carlo(
    iterations=1000,
    target_replacements=45,
    fan_cost=FAN_COST,
    labour_rate=LABOUR_RATE,
    downtime_rate=DOWNTIME_RATE
):

    results = []

    for i in range(iterations):

        for policy in ["Current", "Proposed"]:

            df = simulate_policy(
                policy,
                target_replacements,
                seed=i,
                fan_cost=fan_cost,
                labour_rate=labour_rate,
                downtime_rate=downtime_rate
            )

            summary = summarize(df)
            summary["Policy"] = policy
            summary["Iteration"] = i + 1

            results.append(summary)

    return pd.DataFrame(results)


if __name__ == "__main__":

    results = run_monte_carlo(1000)

    comparison = results.groupby(
        "Policy"
    ).mean(numeric_only=True)

    print("\nMONTE CARLO SIMULATION RESULTS")
    print("=" * 50)
    print(comparison.round(2).T)

    current = comparison.loc["Current", "Total Cost"]
    proposed = comparison.loc["Proposed", "Total Cost"]

    savings = current - proposed

    print(f"\nAverage cost savings: ${savings:,.2f}")
    print(f"Cost reduction: {savings/current*100:.2f}%")

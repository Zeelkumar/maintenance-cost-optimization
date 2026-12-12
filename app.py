import streamlit as st
import plotly.express as px
from src.simulation import run_monte_carlo

st.set_page_config(
    page_title="Maintenance Cost Optimization",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Maintenance Cost Optimization")
st.caption(
    "Monte Carlo Simulation | Prescriptive Analytics | "
    "Developed by Zeelkumar Patel"
)

st.markdown("""
Compare two maintenance strategies for a data center
server rack containing three cooling fans.

- **Current Policy:** Replace only failed fans.
- **Proposed Policy:** Replace all three fans when one fails.
""")

# Sidebar controls
st.sidebar.header("Simulation Parameters")

iterations = st.sidebar.slider(
    "Monte Carlo Iterations", 100, 2000, 1000, 100
)

replacements = st.sidebar.slider(
    "Target Fan Replacements", 15, 150, 45, 15
)

fan_cost = st.sidebar.number_input(
    "Cost per Fan ($)", min_value=1.0, value=32.0
)

labour_rate = st.sidebar.number_input(
    "Labour Cost per Hour ($)", min_value=0.0, value=30.0
)

downtime_rate = st.sidebar.number_input(
    "Downtime Cost per Minute ($)", min_value=0.0, value=10.0
)


@st.cache_data
def simulate(n, target, fan, labour, downtime):
    return run_monte_carlo(
        iterations=n,
        target_replacements=target,
        fan_cost=fan,
        labour_rate=labour,
        downtime_rate=downtime
    )


with st.spinner("Running Monte Carlo simulation..."):
    results = simulate(
        iterations,
        replacements,
        fan_cost,
        labour_rate,
        downtime_rate
    )

summary = results.groupby("Policy").mean(
    numeric_only=True
).reset_index()

current = summary.loc[
    summary["Policy"] == "Current"
].iloc[0]

proposed = summary.loc[
    summary["Policy"] == "Proposed"
].iloc[0]

savings = current["Total Cost"] - proposed["Total Cost"]
reduction = savings / current["Total Cost"] * 100

# KPI cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Current Policy Cost",
          f"${current['Total Cost']:,.2f}")

c2.metric("Proposed Policy Cost",
          f"${proposed['Total Cost']:,.2f}")

c3.metric("Average Cost Savings",
          f"${savings:,.2f}")

c4.metric("Cost Reduction", f"{reduction:.2f}%")

st.divider()

colors = {
    "Current": "#2563eb",
    "Proposed": "#059669"
}

tab1, tab2, tab3, tab4 = st.tabs([
    "Cost Analysis",
    "Operational Performance",
    "Simulation Distribution",
    "Recommendations"
])

with tab1:

    left, right = st.columns(2)

    with left:
        fig = px.bar(
            summary,
            x="Policy",
            y="Total Cost",
            color="Policy",
            color_discrete_map=colors,
            title="Average Maintenance Cost",
            text_auto=".2f"
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        breakdown = summary.melt(
            id_vars="Policy",
            value_vars=[
                "Hardware Cost",
                "Labour Cost",
                "Downtime Cost"
            ],
            var_name="Cost Component",
            value_name="Cost"
        )

        fig = px.bar(
            breakdown,
            x="Policy",
            y="Cost",
            color="Cost Component",
            title="Maintenance Cost Breakdown"
        )
        st.plotly_chart(fig, use_container_width=True)

with tab2:

    metrics = [
        "Technician Visits",
        "Downtime Minutes",
        "Operating Hours",
        "Cost per Operating Hour"
    ]

    for i in range(0, len(metrics), 2):
        columns = st.columns(2)

        for column, metric in zip(
            columns, metrics[i:i+2]
        ):
            with column:
                fig = px.bar(
                    summary,
                    x="Policy",
                    y=metric,
                    color="Policy",
                    color_discrete_map=colors,
                    title=metric,
                    text_auto=".2f"
                )
                st.plotly_chart(
                    fig, use_container_width=True
                )

with tab3:

    fig = px.histogram(
        results,
        x="Total Cost",
        color="Policy",
        color_discrete_map=colors,
        barmode="overlay",
        opacity=0.65,
        nbins=40,
        title="Monte Carlo Cost Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Simulation Summary")

    st.dataframe(
        summary.drop(columns=["Iteration"]).round(2),
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Simulation Results",
        results.to_csv(index=False),
        file_name="maintenance_simulation_results.csv",
        mime="text/csv"
    )

with tab4:

    current_rate = current["Cost per Operating Hour"]
    proposed_rate = proposed["Cost per Operating Hour"]

    if proposed_rate < current_rate:
        st.success(
            "The proposed policy has a lower simulated "
            "cost per operating hour."
        )
    elif current_rate < proposed_rate:
        st.info(
            "The current policy has a lower simulated "
            "cost per operating hour."
        )
    else:
        st.info("Both policies have equal average hourly costs.")

    st.metric(
        "Current Cost per Operating Hour",
        f"${current_rate:.2f}"
    )

    st.metric(
        "Proposed Cost per Operating Hour",
        f"${proposed_rate:.2f}"
    )

    st.subheader("Model Limitations")

    st.markdown("""
    - Fan failures are assumed to be independent.
    - Cost and probability assumptions are fixed.
    - Policies are compared over approximately equal
      replacement counts, not equal operating lifetimes.
    - Results are simulated, not actual business savings.
    - This Python model reconstructs an academic Excel
      simulation whose original workbook is unavailable.
    """)

st.divider()

st.caption(
    "Academic Portfolio Project | Zeelkumar Patel | "
    "University of Niagara Falls Canada"
)

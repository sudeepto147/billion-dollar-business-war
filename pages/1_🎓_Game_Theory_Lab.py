
import streamlit as st
import pandas as pd
import plotly.express as px

from game_theory.pricing import (
    PRICING_PAYOFFS,
    PRICING_STRATEGIES,
    find_dominant_strategy,
    find_nash_equilibrium
)

from game_theory.innovation import (
    INNOVATION_PAYOFFS,
    INNOVATION_STRATEGIES,
    find_innovation_nash_equilibrium
)

from game_theory.bayesian import (
    TYPE_PROBABILITIES,
    TYPE_COSTS,
    COMPANY_TYPES,
    BAYESIAN_STRATEGIES,
    calculate_expected_cost,
    calculate_expected_profit,
    calculate_type_specific_profit,
    find_bayesian_nash_equilibrium
)

from game_theory.cooperative import (
    COALITION_VALUES,
    get_coalition_value,
    calculate_shapley_value,
    check_core
)

from game_theory.sequential import (
    ENTRY_PAYOFFS,
    incumbent_best_response,
    solve_sequential_game
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Game Theory Lab",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 GAME THEORY LAB")
st.subheader("Strategic Decision Making in the EV Industry")

st.markdown(
    "Explore five fundamental game theory models through "
    "interactive payoff matrices, equilibrium analysis, "
    "and strategic business applications."
)

st.divider()


# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

tabs = st.tabs([
    "Pricing Game",
    "Innovation Game",
    "Bayesian Game",
    "Cooperative Game",
    "Sequential Game"
])


# ==================================================
# 1. PRICING GAME
# ==================================================

with tabs[0]:

    st.header("1. Pricing Competition")
    st.caption("Concept: Prisoner's Dilemma and Nash Equilibrium")

    st.markdown("""
    Two competing EV companies independently choose whether to
    maintain their prices or offer discounts.

    The payoff represents the strategic benefit to each company.
    """)

    pricing_matrix = pd.DataFrame(
        [
            [
                PRICING_PAYOFFS[("Maintain", "Maintain")],
                PRICING_PAYOFFS[("Maintain", "Discount")]
            ],
            [
                PRICING_PAYOFFS[("Discount", "Maintain")],
                PRICING_PAYOFFS[("Discount", "Discount")]
            ]
        ],
        index=["Maintain", "Discount"],
        columns=["Maintain", "Discount"]
    )

    st.subheader("Payoff Matrix")

    st.caption("Rows: Company A | Columns: Company B | Cell: (A, B)")

    display_matrix = pd.DataFrame(
        [
            [
                f"{PRICING_PAYOFFS[(a, b)][0]}, "
                f"{PRICING_PAYOFFS[(a, b)][1]}"
                for b in PRICING_STRATEGIES
            ]
            for a in PRICING_STRATEGIES
        ],
        index=PRICING_STRATEGIES,
        columns=PRICING_STRATEGIES
    )

    st.dataframe(display_matrix, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Company A Dominant Strategy",
            find_dominant_strategy("A")
        )

    with col2:
        st.metric(
            "Company B Dominant Strategy",
            find_dominant_strategy("B")
        )

    st.subheader("Nash Equilibrium")

    equilibria = find_nash_equilibrium()

    for eq in equilibria:
        st.success(
            f"Company A: {eq['strategy_A']} | "
            f"Company B: {eq['strategy_B']} | "
            f"Payoffs: ({eq['payoff_A']}, {eq['payoff_B']})"
        )

    st.info(
        "Business interpretation: Both companies have an incentive "
        "to discount regardless of their competitor's decision. "
        "This creates a Nash equilibrium in which both discount, "
        "even though mutual price maintenance produces higher "
        "combined payoffs."
    )

    st.subheader("Try Your Own Pricing Decisions")

    col1, col2 = st.columns(2)

    with col1:
        strategy_a = st.selectbox(
            "Company A Strategy",
            PRICING_STRATEGIES,
            key="pricing_a"
        )

    with col2:
        strategy_b = st.selectbox(
            "Company B Strategy",
            PRICING_STRATEGIES,
            key="pricing_b"
        )

    payoff = PRICING_PAYOFFS[(strategy_a, strategy_b)]

    c1, c2 = st.columns(2)

    c1.metric("Company A Payoff", payoff[0])
    c2.metric("Company B Payoff", payoff[1])


# ==================================================
# 2. INNOVATION GAME
# ==================================================

with tabs[1]:

    st.header("2. Innovation Assurance Game")

    st.caption("Concept: Strategic Investment and Nash Equilibrium")

    st.markdown("""
    Two EV manufacturers decide whether to invest in innovation.
    Each company's payoff depends on both investment decisions.
    """)

    innovation_matrix = pd.DataFrame(
        [
            [
                f"{INNOVATION_PAYOFFS[(a, b)][0]}, "
                f"{INNOVATION_PAYOFFS[(a, b)][1]}"
                for b in INNOVATION_STRATEGIES
            ]
            for a in INNOVATION_STRATEGIES
        ],
        index=INNOVATION_STRATEGIES,
        columns=INNOVATION_STRATEGIES
    )

    st.subheader("Innovation Payoff Matrix")
    st.caption("Rows: Company A | Columns: Company B")

    st.dataframe(
        innovation_matrix,
        use_container_width=True
    )

    equilibria = find_innovation_nash_equilibrium()

    st.subheader("Nash Equilibrium")

    for eq in equilibria:

        st.success(
            f"Company A: {eq['strategy_A']} | "
            f"Company B: {eq['strategy_B']} | "
            f"Payoffs: ({eq['payoff_A']}, {eq['payoff_B']})"
        )

    st.subheader("Test Investment Decisions")

    col1, col2 = st.columns(2)

    with col1:
        innovation_a = st.selectbox(
            "Company A Decision",
            INNOVATION_STRATEGIES,
            key="innovation_a"
        )

    with col2:
        innovation_b = st.selectbox(
            "Company B Decision",
            INNOVATION_STRATEGIES,
            key="innovation_b"
        )

    payoff = INNOVATION_PAYOFFS[
        (innovation_a, innovation_b)
    ]

    c1, c2 = st.columns(2)

    c1.metric("Company A Payoff", payoff[0])
    c2.metric("Company B Payoff", payoff[1])

    st.info(
        "Business interpretation: The game has two pure-strategy "
        "Nash equilibria. Both companies investing creates the "
        "higher joint payoff, while both choosing not to invest "
        "is also an equilibrium."
    )


# ==================================================
# 3. BAYESIAN GAME
# ==================================================

with tabs[2]:

    st.header("3. Bayesian Game")
    st.caption("Concept: Incomplete Information and Bayesian Nash Equilibrium")

    st.markdown("""
    EV companies may not know their competitors' production costs.
    They must make pricing decisions while accounting for uncertainty
    about whether a competitor is a low-cost or high-cost producer.
    """)

    st.subheader("Nature's Type Probabilities")

    probability_df = pd.DataFrame({
        "Company Type": list(TYPE_PROBABILITIES.keys()),
        "Probability": list(TYPE_PROBABILITIES.values()),
        "Production Cost (₹ Lakh)": [
            TYPE_COSTS[t] for t in TYPE_PROBABILITIES
        ]
    })

    st.dataframe(
        probability_df,
        use_container_width=True,
        hide_index=True
    )

    col1, col2 = st.columns(2)

    expected_cost = calculate_expected_cost()

    with col1:
        st.metric(
            "Expected Production Cost",
            f"₹{expected_cost:.2f} Lakh"
        )

    with col2:
        st.metric(
            "Expected Profit at ₹11 Lakh Price",
            f"₹{calculate_expected_profit(11):.2f} Cr"
        )

    st.subheader("Profit Under Different Company Types")

    price = st.slider(
        "Select Selling Price (₹ Lakh)",
        min_value=9.0,
        max_value=14.0,
        value=11.0,
        step=0.1,
        key="bayesian_price"
    )

    profit_data = []

    for company_type in COMPANY_TYPES:

        profit_data.append({
            "Company Type": company_type,
            "Production Cost": TYPE_COSTS[company_type],
            "Profit (₹ Cr)": calculate_type_specific_profit(
                price,
                company_type
            )
        })

    profit_df = pd.DataFrame(profit_data)

    st.dataframe(
        profit_df,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        profit_df,
        x="Company Type",
        y="Profit (₹ Cr)",
        color="Company Type",
        text_auto=".2f",
        title="Profit by Private Cost Type",
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Bayesian Nash Equilibrium")

    bayesian_equilibria = find_bayesian_nash_equilibrium()

    for index, eq in enumerate(bayesian_equilibria, 1):

        strategy_a = eq["Company A Strategy"]
        strategy_b = eq["Company B Strategy"]

        with st.expander(
            f"Equilibrium {index}",
            expanded=(index == 1)
        ):

            st.write(
                "**Company A strategy:** "
                f"Low Cost → {strategy_a[0]}, "
                f"High Cost → {strategy_a[1]}"
            )

            st.write(
                "**Company B strategy:** "
                f"Low Cost → {strategy_b[0]}, "
                f"High Cost → {strategy_b[1]}"
            )

            c1, c2 = st.columns(2)

            c1.metric(
                "Expected Payoff A",
                eq["Expected Payoff A"]
            )

            c2.metric(
                "Expected Payoff B",
                eq["Expected Payoff B"]
            )

    st.info(
        "Business interpretation: A firm's optimal pricing decision "
        "depends on its private cost type and beliefs about its rival. "
        "The Bayesian model captures strategic decisions under "
        "incomplete information."
    )


# ==================================================
# 4. COOPERATIVE GAME
# ==================================================

with tabs[3]:

    st.header("4. Cooperative Game Theory")

    st.caption("Concept: Coalitions, Shapley Value and Core")

    st.markdown("""
    Two EV companies consider forming a strategic alliance.
    Cooperation can generate additional value that neither company
    can achieve independently.
    """)

    players = ["A", "B"]

    st.subheader("Coalition Values")

    coalition_data = []

    for coalition, value in COALITION_VALUES.items():

        name = (
            "No Coalition"
            if not coalition
            else " + ".join(sorted(coalition))
        )

        coalition_data.append({
            "Coalition": name,
            "Value (₹ Cr)": value
        })

    coalition_df = pd.DataFrame(coalition_data)

    st.dataframe(
        coalition_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Shapley Value Allocation")

    shapley_values = calculate_shapley_value(players)

    c1, c2 = st.columns(2)

    c1.metric(
        "Company A Allocation",
        f"₹{shapley_values['A']:.2f} Cr"
    )

    c2.metric(
        "Company B Allocation",
        f"₹{shapley_values['B']:.2f} Cr"
    )

    shapley_df = pd.DataFrame({
        "Company": list(shapley_values.keys()),
        "Shapley Allocation": list(shapley_values.values())
    })

    fig = px.pie(
        shapley_df,
        names="Company",
        values="Shapley Allocation",
        title="Distribution of Cooperative Value",
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Check the Core")

    allocation_a = st.number_input(
        "Company A Allocation (₹ Cr)",
        min_value=0.0,
        max_value=30.0,
        value=float(shapley_values["A"]),
        step=1.0
    )

    allocation_b = st.number_input(
        "Company B Allocation (₹ Cr)",
        min_value=0.0,
        max_value=30.0,
        value=float(shapley_values["B"]),
        step=1.0
    )

    allocation = {
        "A": allocation_a,
        "B": allocation_b
    }

    if st.button("Check Allocation Stability"):

        is_core = check_core(allocation, players)

        if is_core:
            st.success(
                "The allocation satisfies the core conditions "
                "in the implemented model."
            )
        else:
            st.warning(
                "The allocation does not satisfy the core "
                "conditions in the implemented model."
            )

    st.info(
        "Business interpretation: The Shapley value distributes "
        "the total coalition value according to each company's "
        "average marginal contribution across possible joining orders."
    )


# ==================================================
# 5. SEQUENTIAL GAME
# ==================================================

with tabs[4]:

    st.header("5. Sequential Market Entry Game")

    st.caption("Concept: Sequential Decisions and Backward Induction")

    st.markdown("""
    An EV challenger considers entering a market dominated by
    an incumbent manufacturer. The incumbent can either accommodate
    the entrant or fight the entry.
    """)

    st.subheader("Entry Game Payoff Structure")

    entry_df = pd.DataFrame([
        {
            "Strategic Outcome": outcome,
            "Challenger Payoff": payoff[0],
            "Incumbent Payoff": payoff[1]
        }
        for outcome, payoff in ENTRY_PAYOFFS.items()
    ])

    st.dataframe(
        entry_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Backward Induction")

    incumbent_decision = incumbent_best_response()

    st.write(
        f"**Step 1:** The incumbent's optimal response is "
        f"**{incumbent_decision}**."
    )

    result = solve_sequential_game()

    st.write(
        f"**Step 2:** The challenger evaluates the payoff from "
        f"entering against the payoff from staying out."
    )

    c1, c2 = st.columns(2)

    c1.metric(
        "Challenger Entry Decision",
        result["Challenger Decision"]
    )

    c2.metric(
        "Incumbent Response",
        result["Incumbent Decision"]
    )

    c1, c2 = st.columns(2)

    c1.metric(
        "Entry Payoff",
        result["Entry Payoff"]
    )

    c2.metric(
        "Stay Out Payoff",
        result["Stay Out Payoff"]
    )

    st.success(
        f"Subgame-perfect outcome: Challenger chooses "
        f"**{result['Challenger Decision']}**, and the incumbent "
        f"chooses **{result['Incumbent Decision']}**."
    )

    st.info(
        "Business interpretation: The incumbent's credible response "
        "determines whether market entry is attractive. Backward "
        "induction solves the game by first identifying the incumbent's "
        "optimal action and then evaluating the challenger's decision."
    )


# --------------------------------------------------
# FINAL SUMMARY
# --------------------------------------------------

st.divider()

st.header("📚 Game Theory Concepts Covered")

summary = pd.DataFrame({
    "Game": [
        "Pricing",
        "Innovation",
        "Bayesian",
        "Cooperative",
        "Sequential"
    ],
    "Core Concept": [
        "Prisoner's Dilemma",
        "Assurance Game",
        "Incomplete Information",
        "Shapley Value and Core",
        "Backward Induction"
    ],
    "Business Application": [
        "Competitive EV pricing",
        "Innovation investment",
        "Uncertain competitor costs",
        "Strategic alliances",
        "Market entry decisions"
    ]
})

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "The Game Theory Lab uses the payoff structures and "
    "calculation functions defined in the project's game_theory modules."
)

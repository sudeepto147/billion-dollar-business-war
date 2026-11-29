
import streamlit as st
import pandas as pd
import plotly.express as px

from config import (
    COMPANIES,
    TOTAL_ROUNDS,
    MIN_PRICE,
    MAX_PRICE,
    MAX_MARKETING_BUDGET,
    MAX_INNOVATION_BUDGET,
    MAX_CAPACITY_INVESTMENT
)

from game_engine.round_simulator import (
    initialize_company_state,
    simulate_round,
    process_recovery
)

from game_engine.events import (
    MARKET_EVENTS,
    ROUND_EVENT_SCHEDULE
)

from game_engine.scoring import generate_leaderboard


from game_theory.pricing import (
    PRICING_PAYOFFS,
    find_nash_equilibrium
)

from game_theory.innovation import (
    INNOVATION_PAYOFFS,
    find_innovation_nash_equilibrium
)

from game_theory.bayesian import (
    calculate_expected_cost,
    calculate_expected_profit
)

from game_theory.cooperative import calculate_shapley_value

from game_theory.sequential import solve_sequential_game



# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="The Billion-Dollar Business War",
    page_icon="🏆",
    layout="wide"
)

st.title("🏆 THE BILLION-DOLLAR BUSINESS WAR")
st.subheader("The EV Industry. Six Companies. Five Rounds. One Winner.")

st.markdown(
    "Compete against five AI-controlled companies. "
    "Make strategic decisions, respond to market events, "
    "and become the market leader."
)


# --------------------------------------------------
# AI COMPETITOR STRATEGIES
# --------------------------------------------------

AI_STRATEGIES = {
    "AutoNova": {
        "price": 10.8,
        "marketing_spend": 10,
        "innovation_spend": 5,
        "capacity_investment": 2
    },
    "TechEdge": {
        "price": 11.8,
        "marketing_spend": 8,
        "innovation_spend": 12,
        "capacity_investment": 3
    },
    "RetailX": {
        "price": 11.5,
        "marketing_spend": 15,
        "innovation_spend": 5,
        "capacity_investment": 2
    },
    "LogiCore": {
        "price": 10.9,
        "marketing_spend": 8,
        "innovation_spend": 6,
        "capacity_investment": 3
    },
    "VoltMax": {
        "price": 12.0,
        "marketing_spend": 6,
        "innovation_spend": 8,
        "capacity_investment": 2
    },
    "GreenMotion": {
        "price": 11.3,
        "marketing_spend": 10,
        "innovation_spend": 9,
        "capacity_investment": 3
    }
}


def generate_ai_decisions(company, company_state):

    strategy = AI_STRATEGIES[company]

    capacity = company_state[company]["capacity"]

    return {
        "price": strategy["price"],
        "marketing_spend": strategy["marketing_spend"],
        "innovation_spend": strategy["innovation_spend"],
        "planned_production": capacity,
        "capacity_investment": strategy["capacity_investment"]
    }


# --------------------------------------------------
# SESSION INITIALIZATION
# --------------------------------------------------

defaults = {
    "game_started": False,
    "company_confirmed": False,
    "game_completed": False,
    "player_company": None,
    "current_round": 1,
    "company_state": None,
    "game_history": [],
    "awaiting_recovery": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# START SCREEN
# --------------------------------------------------

if not st.session_state.game_started:

    st.divider()

    st.header("Game Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Companies", "6")
    col2.metric("Rounds", "5")
    col3.metric("Initial Capital", "₹300 Cr")

    st.divider()

    st.header("Ready to compete?")

    if st.button(
        "🚀 Start Game",
        type="primary",
        use_container_width=True
    ):
        st.session_state.game_started = True
        st.rerun()


# --------------------------------------------------
# COMPANY SELECTION
# --------------------------------------------------

if st.session_state.game_started and not st.session_state.company_confirmed:

    st.divider()
    st.header("🏢 Select Your Company")

    companies = list(COMPANIES.keys())

    company = st.selectbox(
        "Choose your company:",
        companies
    )

    st.info(
        f"**{company}** — "
        f"{COMPANIES[company]['advantage']}"
    )

    if st.button("Confirm Company", type="primary"):

        st.session_state.player_company = company
        st.session_state.company_state = initialize_company_state()
        st.session_state.company_confirmed = True

        st.rerun()


# --------------------------------------------------
# GAME DASHBOARD
# --------------------------------------------------

if st.session_state.company_confirmed:

    player = st.session_state.player_company
    round_number = st.session_state.current_round
    company_state = st.session_state.company_state

    st.divider()

    st.header("📊 Game Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Your Company", player)

    col2.metric(
        "Current Round",
        f"{min(round_number, TOTAL_ROUNDS)} / {TOTAL_ROUNDS}"
    )

    col3.metric(
        "Available Cash",
        f"₹{company_state[player]['cash']:.2f} Cr"
    )

    st.caption(
        f"Company Status: {company_state[player]['status']}"
    )

    # --------------------------------------------------
    # RECOVERY DECISION
    # --------------------------------------------------

    if st.session_state.awaiting_recovery:

        st.divider()
        st.error("⚠️ Your company is financially distressed!")

        st.write(
            "You can accept a one-time recovery injection "
            "of ₹50 Cr or decline and face bankruptcy."
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button(
                "Accept Recovery",
                type="primary",
                use_container_width=True
            ):

                success, message = process_recovery(
                    company_state,
                    player,
                    True
                )

                st.session_state.company_state = company_state
                st.session_state.awaiting_recovery = False

                st.success(message) if success else st.error(message)

                st.rerun()

        with col2:
            if st.button(
                "Decline Recovery",
                use_container_width=True
            ):

                success, message = process_recovery(
                    company_state,
                    player,
                    False
                )

                st.session_state.company_state = company_state
                st.session_state.awaiting_recovery = False

                st.error(message)
                st.rerun()

    # --------------------------------------------------
    # FINAL LEADERBOARD
    # --------------------------------------------------

    elif st.session_state.game_completed:

        st.divider()
        st.header("🏆 FINAL LEADERBOARD")

        leaderboard = generate_leaderboard(
            st.session_state.game_history,
            company_state
        )

        df = pd.DataFrame(leaderboard)

        df = df[
            [
                "rank",
                "company",
                "cumulative_profit",
                "final_cash",
                "average_market_share",
                "innovation_performance",
                "final_score"
            ]
        ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        winner = leaderboard[0]

        st.balloons()

        st.success(
            f"🏆 Winner: {winner['company']} "
            f"with a score of {winner['final_score']}/100!"
        )

        player_result = next(
            item for item in leaderboard
            if item["company"] == player
        )

        st.subheader("Your Final Performance")

        col1, col2, col3 = st.columns(3)

        col1.metric("Final Rank", f"#{player_result['rank']}")
        col2.metric("Final Score", player_result["final_score"])
        col3.metric(
            "Cumulative Profit",
            f"₹{player_result['cumulative_profit']} Cr"
        )

        if st.button("Play Again", type="primary"):

            for key in defaults:
                if key in st.session_state:
                    del st.session_state[key]

            st.rerun()

    # --------------------------------------------------
    # ROUND DECISIONS
    # --------------------------------------------------

    elif company_state[player]["status"] == "BANKRUPT":

        st.error(
            "Your company is bankrupt and cannot continue."
        )

    else:

        event_key = ROUND_EVENT_SCHEDULE[round_number]
        event = MARKET_EVENTS[event_key]

        st.divider()

        st.header(f"⚔️ ROUND {round_number} DECISIONS")

        st.subheader(f"🌍 Market Event: {event['name']}")

        st.info(event["description"])

        st.write(
            f"Your available production capacity: "
            f"**{company_state[player]['capacity']} vehicles**"
        )

        st.write("Make your strategic decisions below.")

        col1, col2 = st.columns(2)

        with col1:

            price = st.slider(
                "Selling Price (₹ Lakh)",
                min_value=float(MIN_PRICE),
                max_value=float(MAX_PRICE),
                value=11.0,
                step=0.1,
                key=f"price_{round_number}"
            )

            marketing = st.slider(
                "Marketing Investment (₹ Cr)",
                min_value=0,
                max_value=MAX_MARKETING_BUDGET,
                value=10,
                key=f"marketing_{round_number}"
            )

        with col2:

            innovation = st.slider(
                "Innovation Investment (₹ Cr)",
                min_value=0,
                max_value=MAX_INNOVATION_BUDGET,
                value=5,
                key=f"innovation_{round_number}"
            )

            production = st.number_input(
                "Planned Production (Vehicles)",
                min_value=0,
                max_value=int(company_state[player]["capacity"]),
                value=int(company_state[player]["capacity"]),
                step=100,
                key=f"production_{round_number}"
            )

        capacity_investment = st.slider(
            "Capacity Investment (₹ Cr)",
            min_value=0,
            max_value=MAX_CAPACITY_INVESTMENT,
            value=2,
            key=f"capacity_{round_number}"
        )
        # --------------------------------------------------
        # GAME THEORY STRATEGIC DECISION ADVISOR
        # --------------------------------------------------

        st.divider()

        with st.expander(
            "🎓 GAME THEORY STRATEGIC DECISION ADVISOR",
            expanded=True
        ):

            rival_options = [
                c for c in COMPANIES if c != player
            ]

            rival = st.selectbox(
                "Select competitor to analyse",
                rival_options,
                key=f"gt_rival_{round_number}"
            )

            st.subheader("1. Pricing Strategy | Nash Equilibrium")

            pricing_equilibria = find_nash_equilibrium()

            for eq in pricing_equilibria:
                st.success(
                    f"Nash Equilibrium: {eq['strategy_A']} / "
                    f"{eq['strategy_B']} | Payoffs: "
                    f"({eq['payoff_A']}, {eq['payoff_B']})"
                )

            rival_price = AI_STRATEGIES[rival]["price"]

            c1, c2 = st.columns(2)

            c1.metric("Your Selected Price", f"₹{price:.1f} Lakh")
            c2.metric("Competitor Price", f"₹{rival_price:.1f} Lakh")

            
            if price < rival_price:
                st.info(
                    "Your price is below the competitor's. "
                    "This may improve price competitiveness but reduce margins."
                )
            elif price > rival_price:
                st.info(
                    "Your premium pricing may support higher margins, "
                    "but could reduce demand if customers are price-sensitive."
                )
            else:
                st.info(
                    "You are matching the competitor's price. "
                    "Differentiate through marketing, innovation and brand value."
                )

            st.subheader("Recommended Pricing Action")

            if price <= 10:
                st.warning("Aggressive pricing: Monitor profitability carefully.")
            elif price <= 12:
                st.success("Balanced pricing: Maintain this position and monitor market share.")
            else:
                st.warning("Premium pricing: Support it with strong differentiation.")


            st.caption(
                "The payoff matrix provides a strategic benchmark; "
                "its Maintain/Discount strategies are not fixed rupee prices."
            )

            st.divider()

            st.subheader("2. Innovation Strategy | Assurance Game")

            player_innovation_action = (
                "Invest" if innovation > 0 else "Don't Invest"
            )

            rival_innovation_action = (
                "Invest"
                if AI_STRATEGIES[rival]["innovation_spend"] > 0
                else "Don't Invest"
            )

            innovation_payoff = INNOVATION_PAYOFFS[
                (player_innovation_action, rival_innovation_action)
            ]

            c1, c2 = st.columns(2)

            c1.metric("Your Innovation Decision", player_innovation_action)
            c2.metric("Competitor Decision", rival_innovation_action)

            c1, c2 = st.columns(2)

            c1.metric("Your Model Payoff", innovation_payoff[0])
            c2.metric("Competitor Model Payoff", innovation_payoff[1])

            innovation_equilibria = find_innovation_nash_equilibrium()

            st.write("**Pure Strategy Nash Equilibria:**")

            for eq in innovation_equilibria:
                st.write(
                    f"- {eq['strategy_A']} / {eq['strategy_B']}"
                    f" — ({eq['payoff_A']}, {eq['payoff_B']})"
                )

            st.caption(
                "Investment decisions are mapped to Invest when spending "
                "is positive, and Don't Invest when spending is zero."
            )

            st.divider()

            st.subheader("Innovation Strategy Recommendation")

            player_investment = innovation
            rival_investment = AI_STRATEGIES[rival]["innovation_spend"]

            if player_investment > rival_investment:
                st.success("You're investing more than your rival. This can build a long-term innovation advantage.")
            elif player_investment < rival_investment:
                st.warning("Your rival is investing more. Consider increasing innovation spend.")
            else:
                st.info("Both companies are investing equally. Focus on execution and differentiation.")

            if innovation >= 10:
                st.success("Strong innovation commitment.")
            elif innovation >= 5:
                st.info("Moderate innovation commitment.")
            else:
                st.warning("Low innovation investment may weaken long-term competitiveness.")
            
            st.subheader("3. Bayesian Pricing | Incomplete Information")

            expected_cost = calculate_expected_cost()
            expected_profit = calculate_expected_profit(price)

            c1, c2 = st.columns(2)

            c1.metric(
                "Expected Unit Cost",
                f"₹{expected_cost:.2f} Lakh"
            )

            c2.metric(
                "Expected Profit",
                f"₹{expected_profit:.2f} Cr",
                help="Simplified model payoff for 1,000 vehicles."
            )

            st.caption(
                "Based on the Bayesian model's 50:50 low-cost/high-cost "
                "probabilities. This is a simplified expected payoff, "
                "not your actual round profit."
            )

            st.divider()

            st.subheader("Bayesian Pricing Recommendation")

            if expected_cost <= 8:
                st.success("Your expected unit cost is relatively competitive.")
            else:
                st.warning("Your expected unit cost is high. Avoid aggressive price cuts.")

            if expected_profit > 0:
                st.success("The selected price generates a positive expected payoff in the Bayesian model.")
            else:
                st.warning("The selected price generates a negative expected payoff. Reconsider pricing.")

            st.subheader("4. Cooperative Game | Strategic Alliance")

            shapley = calculate_shapley_value(["A", "B"])

            c1, c2 = st.columns(2)

            c1.metric("Player A Shapley Value", f"₹{shapley['A']} Cr")
            c2.metric("Player B Shapley Value", f"₹{shapley['B']} Cr")

            st.info(
                f"In the two-player coalition model, the total alliance "
                f"value is ₹{shapley['A'] + shapley['B']:.2f} Cr. "
                "These are illustrative model allocations, not actual "
                "company alliance profits."
            )

            st.divider()

            st.subheader("Cooperative Strategy Recommendation")

            player_shapley = shapley["A"]
            rival_shapley = shapley["B"]

            if player_shapley > rival_shapley:
                st.success("Your modelled coalition contribution is higher. Use this advantage to negotiate favourable alliance terms.")
            elif player_shapley < rival_shapley:
                st.warning("Your modelled coalition contribution is lower. Negotiate stronger value-sharing terms.")
            else:
                st.info("Both players receive equal Shapley values. An equal value-sharing arrangement is justified.")

            st.subheader("5. Sequential Game | Market Entry")

            sequential_result = solve_sequential_game()

            c1, c2 = st.columns(2)

            c1.metric(
                "Challenger Decision",
                sequential_result["Challenger Decision"]
            )

            c2.metric(
                "Incumbent Response",
                sequential_result["Incumbent Decision"]
            )

            st.write(
                f"Entry payoff: {sequential_result['Entry Payoff']} | "
                f"Stay-out payoff: {sequential_result['Stay Out Payoff']}"
            )

            st.caption(
                "This is the standalone entry-game equilibrium, "
                "not an automatic market-entry action in the simulation."
            )

            st.subheader("Sequential Strategy Recommendation")

            if sequential_result["Challenger Decision"] == "Enter":
                st.success("Market entry is favourable under the model's predicted incumbent response.")
            else:
                st.warning("Staying out may be the safer strategic choice.")

            if sequential_result["Incumbent Decision"] == "Accommodate":
                st.info("As an incumbent, consider accommodating entry rather than triggering a costly price war.")
            else:
                st.warning("A confrontational response may reduce profitability for both firms.")

        st.caption(
            "Capacity investment increases production capacity "
            "from the next round."
        )

        # --------------------------------------------------
        # SUBMIT DECISIONS AND SIMULATE ROUND
        # --------------------------------------------------

        if st.button(
            "🚀 Submit Round Decisions",
            type="primary",
            use_container_width=True
        ):

            decisions = {}

            # Player decisions

            decisions[player] = {
                "price": price,
                "marketing_spend": marketing,
                "innovation_spend": innovation,
                "planned_production": production,
                "capacity_investment": capacity_investment
            }

            # AI decisions

            for company in COMPANIES:

                if company != player:

                    decisions[company] = generate_ai_decisions(
                        company,
                        company_state
                    )

            # Simulate market

            round_result = simulate_round(
                decisions,
                company_state,
                event
            )

            updated_state = round_result["updated_state"]

            # Store round history

            st.session_state.game_history.append({
                "round": round_number,
                "decisions": decisions.copy(),
                "market_results": round_result["market_results"],
                "financial_results": round_result["financial_results"],
                "company_state": updated_state.copy(),
                "event": event["name"],
                "event_key": event_key
            })

            st.session_state.company_state = updated_state

            # Resolve AI recovery automatically

            for company in COMPANIES:

                if company != player:

                    if updated_state[company]["status"] == "DISTRESSED":

                        process_recovery(
                            updated_state,
                            company,
                            True
                        )

            st.session_state.company_state = updated_state

            # Check player recovery

            if updated_state[player]["status"] == "DISTRESSED":

                st.session_state.awaiting_recovery = True

            # Advance round

            if round_number == TOTAL_ROUNDS:

                st.session_state.game_completed = True

            else:

                st.session_state.current_round += 1

            st.rerun()

    # --------------------------------------------------
    
# --------------------------------------------------
# PROFESSIONAL ROUND ANALYTICS DASHBOARD
# --------------------------------------------------

if st.session_state.game_history:

    st.divider()
    st.header("📊 Business Intelligence Dashboard")

    player = st.session_state.player_company

    for result in reversed(st.session_state.game_history):

        round_no = result["round"]
        market = result["market_results"]
        finances = result["financial_results"]
        states = result["company_state"]

        with st.expander(
            f"ROUND {round_no} | {result['event']}",
            expanded=(round_no == len(st.session_state.game_history))
        ):

            # Prepare analytics data
            data = []

            for company in COMPANIES:

                data.append({
                    "Company": company,
                    "Market Share": market["market_shares"].get(company, 0) * 100,
                    "Units Sold": market["actual_sales"].get(company, 0),
                    "Revenue": finances[company]["revenue"],
                    "Operating Profit": finances[company]["operating_profit"],
                    "Closing Cash": finances[company]["closing_cash"],
                    "Status": states[company]["status"]
                })

            df = pd.DataFrame(data)

            player_data = df[df["Company"] == player].iloc[0]

            # YOUR COMPANY PERFORMANCE
            st.subheader(f"🏢 {player} | Performance Overview")

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                "Market Share",
                f"{player_data['Market Share']:.2f}%"
            )

            c2.metric(
                "Units Sold",
                f"{player_data['Units Sold']:,.0f}"
            )

            c3.metric(
                "Operating Profit",
                f"₹{player_data['Operating Profit']:.2f} Cr"
            )

            c4.metric(
                "Closing Cash",
                f"₹{player_data['Closing Cash']:.2f} Cr"
            )

            st.divider()

            # MARKET SHARE AND SALES
            st.subheader("📈 Competitive Market Analysis")

            col1, col2 = st.columns(2)

            with col1:

                fig_share = px.bar(
                    df.sort_values("Market Share", ascending=False),
                    x="Company",
                    y="Market Share",
                    color="Company",
                    title="Market Share by Company",
                    text_auto=".2f",
                    template="plotly_white"
                )

                fig_share.update_layout(
                    showlegend=False,
                    yaxis_title="Market Share (%)",
                    xaxis_title=""
                )

                st.plotly_chart(
                    fig_share,
                    use_container_width=True,
                    key=f"share_{round_no}"
                )

            with col2:

                fig_sales = px.bar(
                    df.sort_values("Units Sold", ascending=False),
                    x="Company",
                    y="Units Sold",
                    color="Company",
                    title="Vehicle Sales by Company",
                    text_auto=True,
                    template="plotly_white"
                )

                fig_sales.update_layout(
                    showlegend=False,
                    yaxis_title="Vehicles Sold",
                    xaxis_title=""
                )

                st.plotly_chart(
                    fig_sales,
                    use_container_width=True,
                    key=f"sales_{round_no}"
                )

            st.divider()

            # FINANCIAL PERFORMANCE
            st.subheader("💰 Financial Performance")

            col1, col2 = st.columns(2)

            with col1:

                fig_profit = px.bar(
                    df.sort_values("Operating Profit", ascending=False),
                    x="Company",
                    y="Operating Profit",
                    color="Company",
                    title="Operating Profit Comparison",
                    text_auto=".2f",
                    template="plotly_white"
                )

                fig_profit.update_layout(
                    showlegend=False,
                    yaxis_title="Profit (₹ Crore)",
                    xaxis_title=""
                )

                st.plotly_chart(
                    fig_profit,
                    use_container_width=True,
                    key=f"profit_{round_no}"
                )

            with col2:

                fig_cash = px.bar(
                    df.sort_values("Closing Cash", ascending=False),
                    x="Company",
                    y="Closing Cash",
                    color="Company",
                    title="Cash Position Comparison",
                    text_auto=".2f",
                    template="plotly_white"
                )

                fig_cash.update_layout(
                    showlegend=False,
                    yaxis_title="Cash (₹ Crore)",
                    xaxis_title=""
                )

                st.plotly_chart(
                    fig_cash,
                    use_container_width=True,
                    key=f"cash_{round_no}"
                )

            st.divider()

            # COMPETITOR RANKING
            st.subheader("🏆 Round Performance Ranking")

            ranking = df.sort_values(
                "Market Share",
                ascending=False
            ).reset_index(drop=True)

            ranking.insert(
                0,
                "Rank",
                range(1, len(ranking) + 1)
            )

            st.dataframe(
                ranking[
                    [
                        "Rank",
                        "Company",
                        "Market Share",
                        "Units Sold",
                        "Revenue",
                        "Operating Profit",
                        "Closing Cash",
                        "Status"
                    ]
                ].style.format({
                    "Market Share": "{:.2f}%",
                    "Revenue": "₹{:.2f} Cr",
                    "Operating Profit": "₹{:.2f} Cr",
                    "Closing Cash": "₹{:.2f} Cr"
                }),
                use_container_width=True,
                hide_index=True
            )

            # PLAYER POSITION
            player_rank = (
                ranking.index[
                    ranking["Company"] == player
                ][0] + 1
            )

            st.info(
                f"Your company, **{player}**, ranked "
                f"**#{player_rank}** in market share this round."
            )


# --------------------------------------------------
# FIVE-ROUND STRATEGIC INTELLIGENCE DASHBOARD
# --------------------------------------------------

if st.session_state.game_history:

    st.divider()
    st.header("📈 Five-Round Strategic Intelligence")

    history = st.session_state.game_history
    companies = list(COMPANIES.keys())

    market_data = []
    profit_data = []
    cash_data = []
    innovation_data = []

    cumulative_profit = {c: 0 for c in companies}

    for result in history:

        round_no = result["round"]

        for company in companies:

            market_share = (
                result["market_results"]["market_shares"].get(company, 0) * 100
            )

            profit = result["financial_results"][company]["operating_profit"]

            cumulative_profit[company] += profit

            state = result["company_state"][company]

            market_data.append({
                "Round": f"Round {round_no}",
                "Company": company,
                "Market Share (%)": market_share
            })

            profit_data.append({
                "Round": f"Round {round_no}",
                "Company": company,
                "Cumulative Profit (₹ Cr)": cumulative_profit[company]
            })

            cash_data.append({
                "Round": f"Round {round_no}",
                "Company": company,
                "Cash (₹ Cr)": state["cash"]
            })

            innovation_data.append({
                "Round": f"Round {round_no}",
                "Company": company,
                "Innovation Capability": state.get(
                    "innovation_capability", 0
                )
            })

    market_df = pd.DataFrame(market_data)
    profit_df = pd.DataFrame(profit_data)
    cash_df = pd.DataFrame(cash_data)
    innovation_df = pd.DataFrame(innovation_data)

    # MARKET SHARE TREND

    st.subheader("1. Market Share Evolution")

    fig1 = px.line(
        market_df,
        x="Round",
        y="Market Share (%)",
        color="Company",
        markers=True,
        template="plotly_white"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # CUMULATIVE PROFIT

    st.subheader("2. Cumulative Profit Growth")

    fig2 = px.line(
        profit_df,
        x="Round",
        y="Cumulative Profit (₹ Cr)",
        color="Company",
        markers=True,
        template="plotly_white"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # CASH POSITION

    st.subheader("3. Financial Strength")

    fig3 = px.line(
        cash_df,
        x="Round",
        y="Cash (₹ Cr)",
        color="Company",
        markers=True,
        template="plotly_white"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # INNOVATION

    st.subheader("4. Innovation Capability Growth")

    fig4 = px.line(
        innovation_df,
        x="Round",
        y="Innovation Capability",
        color="Company",
        markers=True,
        template="plotly_white"
    )

    st.plotly_chart(fig4, use_container_width=True)



# --------------------------------------------------
# STRATEGIC INSIGHTS
# --------------------------------------------------

if st.session_state.game_history:

    st.divider()
    st.header("🧠 Strategic Insights & Business Recommendations")

    leaderboard = generate_leaderboard(
        st.session_state.game_history,
        st.session_state.company_state
    )

    winner = leaderboard[0]
    player_result = next(
        x for x in leaderboard
        if x["company"] == st.session_state.player_company
    )

    first_round = st.session_state.game_history[0]
    last_round = st.session_state.game_history[-1]

    winner_share_start = (
        first_round["market_results"]["market_shares"].get(
            winner["company"], 0
        ) * 100
    )

    winner_share_end = (
        last_round["market_results"]["market_shares"].get(
            winner["company"], 0
        ) * 100
    )

    st.subheader("🏆 Overall Market Leader")

    st.success(
        f"{winner['company']} finished first with a score of "
        f"{winner['final_score']}/100 and an average market share "
        f"of {winner['average_market_share']}%."
    )

    st.subheader("📈 Competitive Advantage")

    if winner_share_end > winner_share_start:
        st.write(
            f"**{winner['company']}** strengthened its market position, "
            f"growing market share from {winner_share_start:.2f}% "
            f"to {winner_share_end:.2f}%."
        )
    else:
        st.write(
            f"**{winner['company']}** finished first despite its market "
            f"share moving from {winner_share_start:.2f}% "
            f"to {winner_share_end:.2f}%."
        )

    st.subheader("🏢 Your Company's Performance")

    st.write(
        f"**{player_result['company']}** finished at rank "
        f"#{player_result['rank']} with a final score of "
        f"{player_result['final_score']}/100."
    )

    st.write(
        f"- Cumulative operating profit: ₹"
        f"{player_result['cumulative_profit']:.2f} Cr"
    )

    st.write(
        f"- Final cash position: ₹"
        f"{player_result['final_cash']:.2f} Cr"
    )

    st.write(
        f"- Average market share: "
        f"{player_result['average_market_share']:.2f}%"
    )

    st.write(
        f"- Innovation capability: "
        f"{player_result['innovation_performance']:.2f}"
    )

    st.subheader("💡 Strategic Recommendation")

    if player_result["rank"] == 1:
        st.success(
            "You won the competition. Focus on protecting market share, "
            "maintaining profitability and sustaining innovation."
        )
    else:
        st.info(
            "To improve your competitive position in the next game, "
            "experiment with pricing, marketing allocation, innovation "
            "investment and production capacity."
        )


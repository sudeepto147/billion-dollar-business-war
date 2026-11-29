from game_engine.multi_round import simulate_complete_game

from game_engine.scoring import generate_leaderboard

from config import COMPANIES, TOTAL_ROUNDS

import game_engine.scoring as scoring_module

print("\nSCORING MODULE LOCATION:")
print(scoring_module.__file__)

# Prepare decisions for all rounds

round_decisions = []

company_strategies = {
    "AutoNova":   {"marketing_spend": 8,  "innovation_spend": 3},
    "TechEdge":   {"marketing_spend": 10, "innovation_spend": 10},
    "RetailX":    {"marketing_spend": 15, "innovation_spend": 4},
    "LogiCore":   {"marketing_spend": 7,  "innovation_spend": 5},
    "VoltMax":    {"marketing_spend": 12, "innovation_spend": 8},
    "GreenMotion":{"marketing_spend": 9,  "innovation_spend": 7}
}

prices = {
    "AutoNova": [10.5, 10.5, 10.8, 10.8, 11],
    "TechEdge": [12, 12, 11.8, 11.5, 11.5],
    "RetailX": [11, 10.8, 11, 11, 10.8],
    "LogiCore": [10, 10.2, 10.2, 10.5, 10.5],
    "VoltMax": [12.5, 12.2, 12, 11.8, 11.5],
    "GreenMotion": [11.5, 11.5, 11.2, 11, 11]
}

for round_number in range(TOTAL_ROUNDS):

    decisions = {}

    for company in COMPANIES:

        decisions[company] = {
            "price": prices[company][round_number],
            "marketing_spend": company_strategies[company]["marketing_spend"],
            "innovation_spend": company_strategies[company]["innovation_spend"],
            "capacity_investment": 2,
            "planned_production": 2000
        }

    round_decisions.append(decisions)


# Execute the game
game_results = simulate_complete_game(round_decisions)

from game_engine.scoring import calculate_performance_metrics

metrics = calculate_performance_metrics(
    game_results["game_history"],
    game_results["final_company_state"]
)

print("\n========== RAW SCORING METRICS ==========")

for company in COMPANIES:
    print(company, metrics[company])

print("\n========== SCORING DIAGNOSTICS ==========")

for round_result in game_results["game_history"]:

    print(f"\nROUND {round_result['round']}")

    print("Market Shares:")
    print(round_result["market_results"]["market_shares"])

    print("AutoNova Financial Results:")
    print(round_result["financial_results"]["AutoNova"])

    print("TechEdge Financial Results:")
    print(round_result["financial_results"]["TechEdge"])

    print("\n========== MARKET SHARE CHECK ==========")

for round_result in game_results["game_history"]:

    shares = round_result["market_results"]["market_shares"]

    print(
        f"Round {round_result['round']} total:",
        round(sum(shares.values()), 4)
    )

# Generate leaderboard
leaderboard = generate_leaderboard(
    game_results["game_history"],
    game_results["final_company_state"]
)

print("\n========== FINAL LEADERBOARD ==========")

for company in leaderboard:

    print(
        f"\nRank: {company['rank']}"
        f"\nCompany: {company['company']}"
        f"\nCumulative Profit: ₹{company['cumulative_profit']} Cr"
        f"\nFinal Cash: ₹{company['final_cash']} Cr"
        f"\nAverage Market Share: {company['average_market_share']}%"
        f"\nInnovation Performance: {company['innovation_performance']}"
        f"\nFinal Score: {company['final_score']}"
    )

# ==========================================
# BANKRUPTCY SCORING TEST
# ==========================================

print("\n========== BANKRUPTCY SCORING TEST ==========")

test_final_state = {
    company: state.copy()
    for company, state in game_results["final_company_state"].items()
}

# Declare the highest-performing company bankrupt
test_final_state["AutoNova"]["status"] = "BANKRUPT"

bankruptcy_leaderboard = generate_leaderboard(
    game_results["game_history"],
    test_final_state
)

for company in bankruptcy_leaderboard:
    print(
        company["company"],
        "| Rank:", company["rank"],
        "| Score:", company["final_score"]
    )

autonova_result = next(
    company for company in bankruptcy_leaderboard
    if company["company"] == "AutoNova"
)

assert autonova_result["final_score"] == 0
assert autonova_result["rank"] == len(COMPANIES)

print("\nBankruptcy scoring test passed!")
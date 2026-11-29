from game_engine.multi_round import simulate_complete_game

from config import COMPANIES, TOTAL_ROUNDS

# Prepare decisions for all rounds
round_decisions = []

prices = [11, 10.5, 11.2, 11, 10.8]

for round_number in range(TOTAL_ROUNDS):

    decisions = {}

    for company in COMPANIES:

        decisions[company] = {
            "price": prices[round_number],
            "marketing_spend": 10,
            "innovation_spend": 5,
            "capacity_investment": 2,
            "planned_production": 2000
        }

    round_decisions.append(decisions)


# Run complete game
game_results = simulate_complete_game(round_decisions)


# Display round-wise performance
print("\n========== FIVE ROUND SIMULATION ==========")

for round_result in game_results["game_history"]:

    print(f"\nROUND {round_result['round']}")
    print("Market Event:", round_result["event"])

    for company, financial in round_result["financial_results"].items():

        print(
            company,
            "| Profit:", financial["operating_profit"],
            "| Cash:", financial["closing_cash"]
        )


# Display final company positions
print("\n========== FINAL COMPANY POSITIONS ==========")

for company, state in game_results["final_company_state"].items():

    print(
        company,
        "| Final Cash:", state["cash"],
        "| Final Capacity:", state["capacity"]
    )
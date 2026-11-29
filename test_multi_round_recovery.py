
from game_engine.multi_round import simulate_complete_game
from config import COMPANIES, TOTAL_ROUNDS
from game_engine.round_simulator import initialize_company_state
from config import RECOVERY_INJECTION

# Create standard decisions for all companies
round_decisions = []

for _ in range(TOTAL_ROUNDS):
    decisions = {}

    for company in COMPANIES:
        decisions[company] = {
            "price": 11,
            "marketing_spend": 10,
            "innovation_spend": 5,
            "planned_production": 2000,
            "capacity_investment": 0
        }

    round_decisions.append(decisions)

# Recovery decisions are supplied for Round 2
recovery_decisions = {
    1: {
        "AutoNova": False
    }
}

initial_state = initialize_company_state()

initial_state["AutoNova"]["cash"] = -20
initial_state["AutoNova"]["status"] = "DISTRESSED"

# Run complete game
results = simulate_complete_game(
    round_decisions,
    recovery_decisions,
    initial_company_state=initial_state
)

history = results["game_history"]

print("\n========== MULTI-ROUND RECOVERY TEST ==========")

for round_result in history:
    state = round_result["company_state"]["AutoNova"]

    print(
        f"Round {round_result['round']} | "
        f"Cash: {state['cash']:.2f} | "
        f"Status: {state['status']} | "
        f"Recovery Used: {state['recovery_used']}"
    )

print("\nFinal AutoNova status:",
      results["final_company_state"]["AutoNova"]["status"])

print("\nMulti-round recovery integration test completed!")

# AutoNova should recover before Round 1
round_1_state = history[0]["company_state"]["AutoNova"]

# AutoNova should become bankrupt after declining recovery
round_1_state = history[0]["company_state"]["AutoNova"]

assert round_1_state["status"] == "BANKRUPT"
assert round_1_state["cash"] == -20
assert round_1_state["recovery_used"] is False

# Bankrupt company must not participate in the market
assert "AutoNova" not in history[0]["market_results"]["market_shares"]
assert history[0]["market_results"]["actual_sales"]["AutoNova"] == 0

# Bankruptcy must persist throughout the game
for round_result in history:
    state = round_result["company_state"]["AutoNova"]
    assert state["status"] == "BANKRUPT"
    assert state["cash"] == -20

print("\nComplete-game bankruptcy integration test passed!")

print("\nComplete-game bankruptcy integration test passed!")

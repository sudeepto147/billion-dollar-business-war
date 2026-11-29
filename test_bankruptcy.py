from game_engine.round_simulator import (
    initialize_company_state,
    simulate_round
)

from config import COMPANIES

company_state = initialize_company_state()

# Give AutoNova very little cash
company_state["AutoNova"]["cash"] = 10

decisions = {}

for company in COMPANIES:
    decisions[company] = {
        "price": 11,
        "marketing_spend": 10,
        "innovation_spend": 5,
        "capacity_investment": 0,
        "planned_production": 2000
    }

# Force AutoNova into a loss-making scenario
decisions["AutoNova"]["price"] = 9
decisions["AutoNova"]["marketing_spend"] = 20
decisions["AutoNova"]["innovation_spend"] = 15

from game_engine.events import MARKET_EVENTS

results = simulate_round(
    decisions,
    company_state,
    event=MARKET_EVENTS["supply_chain_disruption"]
)

print("\n========== FINANCIAL DISTRESS TEST ==========")

for company, state in results["updated_state"].items():
    print(
        company,
        "| Cash:", state["cash"],
        "| Status:", state["status"]
    )

assert results["updated_state"]["AutoNova"]["status"] == "DISTRESSED"

print("\nFinancial distress test passed!")

# Test bankrupt company exclusion

print("\n========== BANKRUPTCY EXCLUSION TEST ==========")

company_state["AutoNova"]["status"] = "BANKRUPT"
company_state["AutoNova"]["cash"] = -22.5

results = simulate_round(
    decisions,
    company_state
)

auto_results = results["financial_results"]["AutoNova"]
auto_state = results["updated_state"]["AutoNova"]

print("Revenue:", auto_results["revenue"])
print("Production Cost:", auto_results["production_cost"])
print("Closing Cash:", auto_state["cash"])
print("Status:", auto_state["status"])

assert auto_results["revenue"] == 0
assert auto_results["production_cost"] == 0
assert auto_state["cash"] == -22.5
assert auto_state["status"] == "BANKRUPT"

print("Bankruptcy exclusion test passed!")
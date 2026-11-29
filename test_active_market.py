
from game_engine.round_simulator import (
    initialize_company_state,
    simulate_round
)
from config import COMPANIES, MARKET_DEMAND

company_state = initialize_company_state()

# Declare AutoNova bankrupt
company_state["AutoNova"]["status"] = "BANKRUPT"
company_state["AutoNova"]["cash"] = -22.5

decisions = {}

for company in COMPANIES:
    decisions[company] = {
        "price": 11,
        "marketing_spend": 10,
        "innovation_spend": 5,
        "planned_production": 2000,
        "capacity_investment": 0
    }

results = simulate_round(decisions, company_state)

market = results["market_results"]

print("\n========== ACTIVE MARKET TEST ==========")
print("Market shares:", market["market_shares"])
print("Customer demand:", market["customer_demand"])
print("Actual sales:", market["actual_sales"])

print(
    "Total market demand:",
    sum(market["customer_demand"].values())
)

print(
    "Total vehicles sold:",
    sum(market["actual_sales"].values())
)

# AutoNova must be excluded
assert "AutoNova" not in market["market_shares"]
assert "AutoNova" not in market["customer_demand"]
assert market["actual_sales"]["AutoNova"] == 0

# Remaining five companies should receive the full market demand
assert sum(market["customer_demand"].values()) == MARKET_DEMAND
assert sum(market["actual_sales"].values()) == MARKET_DEMAND

print("\nActive market redistribution test passed!")

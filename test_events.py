from game_engine.round_simulator import (
    initialize_company_state,
    simulate_round
)

from config import COMPANIES
from game_engine.events import MARKET_EVENTS

company_state = initialize_company_state()

decisions = {}

for company in COMPANIES:
    decisions[company] = {
        "price": 11,
        "marketing_spend": 10,
        "innovation_spend": 5,
        "capacity_investment": 0,
        "planned_production": 2000
    }

event = MARKET_EVENTS["ev_adoption_boom"]

results = simulate_round(
    decisions,
    company_state,
    event=event
)

total_customer_demand = sum(
    results["market_results"]["customer_demand"].values()
)

print("\n========== EV ADOPTION BOOM TEST ==========")

print("Expected demand: 10000")
print("Actual demand:", total_customer_demand)

assert total_customer_demand == 10000

print("EV adoption boom test passed!")

# Test normal market production costs
normal_results = simulate_round(
    decisions,
    initialize_company_state(),
    event=MARKET_EVENTS["normal_market"]
)

normal_total_cost = sum(
    financial["production_cost"]
    for financial in normal_results["financial_results"].values()
)

# Test battery shortage production costs
shortage_results = simulate_round(
    decisions,
    initialize_company_state(),
    event=MARKET_EVENTS["battery_shortage"]
)

shortage_total_cost = sum(
    financial["production_cost"]
    for financial in shortage_results["financial_results"].values()
)

expected_shortage_cost = normal_total_cost * 1.10

print("\n========== BATTERY SHORTAGE TEST ==========")

print("Normal production cost:", round(normal_total_cost, 2), "Cr")
print("Shortage production cost:", round(shortage_total_cost, 2), "Cr")
print("Expected shortage cost:", round(expected_shortage_cost, 2), "Cr")

assert abs(shortage_total_cost - expected_shortage_cost) < 0.01

print("Battery shortage test passed!")
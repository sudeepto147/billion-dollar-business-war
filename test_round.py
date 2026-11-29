from game_engine.round_simulator import (
    initialize_company_state,
    simulate_round
)

from config import COMPANIES

# Initialize companies
company_state = initialize_company_state()

# Define company decisions
decisions = {}

for company in COMPANIES:

    decisions[company] = {
        "price": 11,
        "marketing_spend": 10,
        "innovation_spend": 5,
        "capacity_investment": 5,
        "planned_production": 2000
    }

# Simulate Round 1
results = simulate_round(
    decisions,
    company_state
)

print("\n========== ROUND 1 RESULTS ==========")

print("\nCOMPANY FINANCIAL PERFORMANCE")

for company, financial in results["financial_results"].items():

    print(f"\n{company}")

    print("Revenue:", financial["revenue"], "Cr")

    print("Production Cost:", financial["production_cost"], "Cr")

    print("Total Expenses:", financial["total_expenses"], "Cr")

    print("Operating Profit:", financial["operating_profit"], "Cr")

    print("Closing Cash:", financial["closing_cash"], "Cr")

print("\nUPDATED COMPANY CAPACITY")

for company, state in results["updated_state"].items():

    print(company, ":", state["capacity"], "vehicles")



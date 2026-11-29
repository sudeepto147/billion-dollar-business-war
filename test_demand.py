from game_engine.demand import simulate_market
from config import COMPANIES, INITIAL_CAPACITY

decisions = {}

for company in COMPANIES:

    decisions[company] = {
        "price": 11,
        "marketing_spend": 10,
        "innovation_spend": 5,
        "planned_production": 2000
    }

available_capacity = {
    company: INITIAL_CAPACITY
    for company in COMPANIES
}

# Run market simulation
results = simulate_market(
    decisions,
    available_capacity
)

# Display results
print("\nMARKET SIMULATION RESULTS")

print("\nAttractiveness:")
print(results["attractiveness"])

print("\nMarket Shares:")
print(results["market_shares"])

print("\nCustomer Demand:")
print(results["customer_demand"])

print("\nActual Sales:")
print(results["actual_sales"])

print("\nTotal Vehicles Sold:")
print(sum(results["actual_sales"].values()))

# Validation checks
assert sum(results["customer_demand"].values()) == 8000

assert sum(results["actual_sales"].values()) == 8000

print("\nAll market demand checks passed!")
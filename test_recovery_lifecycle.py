
from game_engine.round_simulator import (
    initialize_company_state,
    process_recovery,
    simulate_round
)
from config import COMPANIES, RECOVERY_INJECTION

company_state = initialize_company_state()

# Put two companies into financial distress
company_state["AutoNova"]["cash"] = -20
company_state["AutoNova"]["status"] = "DISTRESSED"

company_state["TechEdge"]["cash"] = -20
company_state["TechEdge"]["status"] = "DISTRESSED"

# AutoNova accepts recovery
success_a, message_a = process_recovery(
    company_state, "AutoNova", True
)

# TechEdge declines recovery
success_t, message_t = process_recovery(
    company_state, "TechEdge", False
)

print("\n========== RECOVERY DECISIONS ==========")
print("AutoNova:", message_a)
print("TechEdge:", message_t)

assert success_a is True
assert company_state["AutoNova"]["status"] == "ACTIVE"
assert company_state["AutoNova"]["cash"] == (
    -20 + RECOVERY_INJECTION
)

assert success_t is False
assert company_state["TechEdge"]["status"] == "BANKRUPT"

# Prepare decisions for all companies
decisions = {}

for company in COMPANIES:
    decisions[company] = {
        "price": 11,
        "marketing_spend": 10,
        "innovation_spend": 5,
        "planned_production": 2000,
        "capacity_investment": 0
    }

# Simulate the next round
results = simulate_round(decisions, company_state)

market = results["market_results"]
financials = results["financial_results"]

print("\n========== POST-RECOVERY MARKET ==========")
print("Market shares:", market["market_shares"])
print("Actual sales:", market["actual_sales"])

# Recovered company must participate
assert "AutoNova" in market["market_shares"]
assert market["actual_sales"]["AutoNova"] > 0

# Bankrupt company must remain excluded
assert "TechEdge" not in market["market_shares"]
assert market["actual_sales"]["TechEdge"] == 0
assert financials["TechEdge"]["revenue"] == 0

# Recovery must be recorded
assert results["updated_state"]["AutoNova"]["recovery_used"] is True

print("\nRecovery lifecycle test passed!")

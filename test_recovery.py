from game_engine.round_simulator import (
    initialize_company_state,
    process_recovery
)

company_state = initialize_company_state()

# Put AutoNova into financial distress
company_state["AutoNova"]["cash"] = -20
company_state["AutoNova"]["status"] = "DISTRESSED"

success, message = process_recovery(
    company_state,
    "AutoNova",
    True
)

print("\n========== SUCCESSFUL RECOVERY TEST ==========")
print(message)
print("Cash:", company_state["AutoNova"]["cash"])
print("Status:", company_state["AutoNova"]["status"])

assert success is True
assert company_state["AutoNova"]["cash"] == 30
assert company_state["AutoNova"]["status"] == "ACTIVE"
assert company_state["AutoNova"]["recovery_used"] is True

print("Successful recovery test passed!")

company_state["TechEdge"]["cash"] = -20
company_state["TechEdge"]["status"] = "DISTRESSED"

success, message = process_recovery(
    company_state,
    "TechEdge",
    False
)

print("\n========== DECLINED RECOVERY TEST ==========")
print(message)

assert success is False
assert company_state["TechEdge"]["status"] == "BANKRUPT"
assert company_state["TechEdge"]["recovery_used"] is False

print("Declined recovery test passed!")

success, message = process_recovery(
    company_state,
    "AutoNova",
    True
)

print("\n========== REPEATED RECOVERY TEST ==========")
print(message)

assert success is False
assert company_state["AutoNova"]["cash"] == 30

print("Repeated recovery test passed!")


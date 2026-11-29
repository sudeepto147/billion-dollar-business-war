from utils.validation import (
    validate_all_decisions,
    validate_company_decision
)

from game_engine.round_simulator import (
    initialize_company_state
)

from config import COMPANIES

# Initialize company positions
company_state = initialize_company_state()

# Create sample decisions
decisions = {}

for company in COMPANIES:

    decisions[company] = {
        "price": 11,
        "marketing_spend": 10,
        "innovation_spend": 5,
        "capacity_investment": 2,
        "planned_production": 2000
    }

# Validate decisions
errors = validate_all_decisions(
    decisions,
    company_state
)

if not errors:

    print("\nAll company decisions are valid!")

else:

    print("\nDECISION VALIDATION ERRORS")

    for company, company_errors in errors.items():

        print(f"\n{company}:")

        for error in company_errors:
            print("-", error)

# Test an invalid decision

decisions["AutoNova"]["price"] = 15

decisions["TechEdge"]["marketing_spend"] = 25

decisions["RetailX"]["planned_production"] = 3000

errors = validate_all_decisions(
    decisions,
    company_state
)

print("\nINVALID DECISION TEST")

for company, company_errors in errors.items():

    print(f"\n{company}:")

    for error in company_errors:
        print("-", error)


# Financial affordability test

print("\nFINANCIAL AFFORDABILITY TEST")

test_state = initialize_company_state()

test_state["AutoNova"]["cash"] = 50

affordability_errors = validate_company_decision(
    "AutoNova",
    decisions["AutoNova"],
    test_state
)

for error in affordability_errors:
    print("-", error)

assert any(
    "Insufficient cash" in error
    for error in affordability_errors
)

print("Financial affordability test passed!")
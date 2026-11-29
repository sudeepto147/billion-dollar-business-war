from game_theory.bayesian import (
    calculate_expected_cost,
    calculate_expected_profit,
    calculate_type_specific_profit
)
from game_theory.bayesian import (
    find_bayesian_nash_equilibrium
)
print("\n========== BAYESIAN GAME ==========")

print(
    "\nExpected Production Cost:",
    calculate_expected_cost(),
    "Lakh"
)

print(
    "\nExpected Profit at ₹10 Lakh:",
    calculate_expected_profit(10),
    "Cr"
)

print("\nType-Specific Profit:")

for company_type in ["Low Cost", "High Cost"]:

    profit = calculate_type_specific_profit(
        10,
        company_type
    )

    print(company_type, ":", profit, "Cr")

print("\n========== BAYESIAN NASH EQUILIBRIUM ==========")

bne = find_bayesian_nash_equilibrium()

for equilibrium in bne:
    print(equilibrium)
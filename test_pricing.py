from game_theory.pricing import (
    calculate_pricing_payoff,
    find_dominant_strategy,
    find_nash_equilibrium
)

print("\n========== PRICING GAME ==========")

# Test payoff
print("\nPayoff (Maintain, Discount):")

print(
    calculate_pricing_payoff(
        "Maintain",
        "Discount"
    )
)

# Dominant strategies
print("\nDominant Strategy:")

print("Company A:", find_dominant_strategy("A"))

print("Company B:", find_dominant_strategy("B"))

# Nash equilibrium
print("\nNash Equilibrium:")

equilibria = find_nash_equilibrium()

for equilibrium in equilibria:
    print(equilibrium)
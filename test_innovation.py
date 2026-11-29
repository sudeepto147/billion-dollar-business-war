from game_theory.innovation import (
    calculate_innovation_payoff,
    find_innovation_nash_equilibrium
)

print("\n========== INNOVATION GAME ==========")

print("\nPayoff (Invest, Invest):")

print(
    calculate_innovation_payoff(
        "Invest",
        "Invest"
    )
)

print("\nNash Equilibria:")

equilibria = find_innovation_nash_equilibrium()

for equilibrium in equilibria:
    print(equilibrium)
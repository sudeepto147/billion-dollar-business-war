from game_theory.cooperative import (
    get_coalition_value,
    calculate_shapley_value,
    check_core
)

players = ["A", "B"]

print("\n========== COOPERATIVE GAME ==========")

print(
    "\nIndividual Value A:",
    get_coalition_value({"A"})
)

print(
    "Individual Value B:",
    get_coalition_value({"B"})
)

print(
    "\nCombined Coalition Value:",
    get_coalition_value(players)
)

shapley = calculate_shapley_value(players)

print("\nShapley Value Allocation:")

for player, value in shapley.items():

    print(f"Company {player}: ₹{value} Cr")

print(
    "\nIs Shapley Allocation in Core?",
    check_core(shapley, players)
)


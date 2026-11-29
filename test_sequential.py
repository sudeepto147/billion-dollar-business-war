from game_theory.sequential import (
    incumbent_best_response,
    solve_sequential_game
)

print("\n========== SEQUENTIAL GAME ==========")

print(
    "\nIncumbent Best Response:",
    incumbent_best_response()
)

print("\nBackward Induction Results:")

results = solve_sequential_game()

for key, value in results.items():

    print(f"{key}: {value}")
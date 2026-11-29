from itertools import permutations

# Coalition values in ₹ Crore

COALITION_VALUES = {
    frozenset(): 0,
    frozenset({"A"}): 10,
    frozenset({"B"}): 10,
    frozenset({"A", "B"}): 30
}

def get_coalition_value(coalition):

    coalition = frozenset(coalition)

    return COALITION_VALUES.get(coalition, 0)

def calculate_shapley_value(players):

    n = len(players)

    shapley_values = {
        player: 0
        for player in players
    }

    all_orders = list(permutations(players))

    for order in all_orders:

        coalition = set()

        for player in order:

            previous_value = get_coalition_value(
                coalition
            )

            coalition.add(player)

            new_value = get_coalition_value(
                coalition
            )

            marginal_contribution = (
                new_value - previous_value
            )

            shapley_values[player] += (
                marginal_contribution / len(all_orders)
            )

    return {
        player: round(value, 2)
        for player, value in shapley_values.items()
    }

def check_core(allocation, players):

    grand_coalition_value = get_coalition_value(
        players
    )

    # Efficiency condition
    if sum(allocation.values()) != grand_coalition_value:
        return False

    # Individual rationality
    for player in players:

        individual_value = get_coalition_value(
            {player}
        )

        if allocation[player] < individual_value:
            return False

    return True
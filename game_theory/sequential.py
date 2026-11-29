# Sequential Market Entry Game

ENTRY_PAYOFFS = {
    "Stay Out": (0, 4),
    "Accommodate": (5, 5),
    "Fight": (-3, 1)
}

CHALLENGER_ACTIONS = [
    "Enter",
    "Stay Out"
]

INCUMBENT_ACTIONS = [
    "Accommodate",
    "Fight"
]

def incumbent_best_response():

    accommodate_payoff = ENTRY_PAYOFFS[
        "Accommodate"
    ][1]

    fight_payoff = ENTRY_PAYOFFS[
        "Fight"
    ][1]

    if accommodate_payoff > fight_payoff:
        return "Accommodate"

    elif fight_payoff > accommodate_payoff:
        return "Fight"

    else:
        return "Both actions are optimal"

def solve_sequential_game():

    # Step 1: Incumbent's optimal response
    incumbent_action = incumbent_best_response()

    # Step 2: Challenger evaluates entering
    if incumbent_action == "Accommodate":
        entry_payoff = ENTRY_PAYOFFS["Accommodate"][0]

    elif incumbent_action == "Fight":
        entry_payoff = ENTRY_PAYOFFS["Fight"][0]

    else:
        raise ValueError(
            "Multiple incumbent best responses require further analysis"
        )

    # Step 3: Compare entry payoff with staying out
    stay_out_payoff = ENTRY_PAYOFFS["Stay Out"][0]

    if entry_payoff > stay_out_payoff:
        challenger_action = "Enter"

    elif stay_out_payoff > entry_payoff:
        challenger_action = "Stay Out"

    else:
        challenger_action = "Both actions are optimal"

    return {
        "Challenger Decision": challenger_action,
        "Incumbent Decision": incumbent_action,
        "Entry Payoff": entry_payoff,
        "Stay Out Payoff": stay_out_payoff
    }


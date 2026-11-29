# Prisoner's Dilemma Payoff Matrix

PRICING_PAYOFFS = {
    ("Maintain", "Maintain"): (8, 8),
    ("Maintain", "Discount"): (3, 11),
    ("Discount", "Maintain"): (11, 3),
    ("Discount", "Discount"): (5, 5)
}

PRICING_STRATEGIES = ["Maintain", "Discount"]

def calculate_pricing_payoff(strategy_a, strategy_b):

    return PRICING_PAYOFFS[
        (strategy_a, strategy_b)
    ]

def find_dominant_strategy(player):

    if player not in ["A", "B"]:
        raise ValueError("Player must be A or B")

    dominant_strategy = None

    for strategy in PRICING_STRATEGIES:

        is_dominant = True

        for opponent_strategy in PRICING_STRATEGIES:

            for alternative in PRICING_STRATEGIES:

                if player == "A":

                    current_payoff = PRICING_PAYOFFS[
                        (strategy, opponent_strategy)
                    ][0]

                    alternative_payoff = PRICING_PAYOFFS[
                        (alternative, opponent_strategy)
                    ][0]

                else:

                    current_payoff = PRICING_PAYOFFS[
                        (opponent_strategy, strategy)
                    ][1]

                    alternative_payoff = PRICING_PAYOFFS[
                        (opponent_strategy, alternative)
                    ][1]

                if current_payoff < alternative_payoff:
                    is_dominant = False
                    break

            if not is_dominant:
                break

        if is_dominant:
            dominant_strategy = strategy
            break

    return dominant_strategy

def find_nash_equilibrium():

    equilibria = []

    for strategy_a in PRICING_STRATEGIES:

        for strategy_b in PRICING_STRATEGIES:

            payoff_a, payoff_b = calculate_pricing_payoff(
                strategy_a,
                strategy_b
            )

            # Check whether A can improve
            best_response_a = max(
                calculate_pricing_payoff(
                    alternative,
                    strategy_b
                )[0]
                for alternative in PRICING_STRATEGIES
            )

            # Check whether B can improve
            best_response_b = max(
                calculate_pricing_payoff(
                    strategy_a,
                    alternative
                )[1]
                for alternative in PRICING_STRATEGIES
            )

            if (
                payoff_a == best_response_a
                and payoff_b == best_response_b
            ):

                equilibria.append({
                    "strategy_A": strategy_a,
                    "strategy_B": strategy_b,
                    "payoff_A": payoff_a,
                    "payoff_B": payoff_b
                })

    return equilibria


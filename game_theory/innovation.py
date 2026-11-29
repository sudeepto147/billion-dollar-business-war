# Innovation Assurance Game

INNOVATION_PAYOFFS = {
    ("Invest", "Invest"): (12, 12),
    ("Invest", "Don't Invest"): (2, 8),
    ("Don't Invest", "Invest"): (8, 2),
    ("Don't Invest", "Don't Invest"): (7, 7)
}

INNOVATION_STRATEGIES = [
    "Invest",
    "Don't Invest"
]

def calculate_innovation_payoff(strategy_a, strategy_b):

    return INNOVATION_PAYOFFS[
        (strategy_a, strategy_b)
    ]

def find_innovation_nash_equilibrium():

    equilibria = []

    for strategy_a in INNOVATION_STRATEGIES:

        for strategy_b in INNOVATION_STRATEGIES:

            payoff_a, payoff_b = calculate_innovation_payoff(
                strategy_a,
                strategy_b
            )

            best_response_a = max(
                calculate_innovation_payoff(
                    alternative,
                    strategy_b
                )[0]
                for alternative in INNOVATION_STRATEGIES
            )

            best_response_b = max(
                calculate_innovation_payoff(
                    strategy_a,
                    alternative
                )[1]
                for alternative in INNOVATION_STRATEGIES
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

def calculate_innovation_capability(
    previous_capability,
    innovation_spend,
    innovation_efficiency
):
    """
    Calculates accumulated innovation capability.

    Higher investment and company-specific efficiency
    increase capability, with diminishing returns.
    """

    import math

    innovation_gain = (
        innovation_efficiency
        * math.sqrt(max(innovation_spend, 0))
    )

    return round(previous_capability + innovation_gain, 2)
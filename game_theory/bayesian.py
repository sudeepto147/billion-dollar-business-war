# Bayesian Game Configuration

TYPE_PROBABILITIES = {
    "Low Cost": 0.5,
    "High Cost": 0.5
}

TYPE_COSTS = {
    "Low Cost": 7.5,
    "High Cost": 8.5
}

PRICING_STRATEGIES = [
    "Maintain",
    "Discount"
]

def calculate_expected_cost():

    expected_cost = sum(
        TYPE_PROBABILITIES[company_type]
        * TYPE_COSTS[company_type]
        for company_type in TYPE_PROBABILITIES
    )

    return round(expected_cost, 2)

def calculate_expected_profit(price_lakh):

    expected_cost = calculate_expected_cost()

    revenue = (price_lakh * 1000) / 100

    production_cost = (expected_cost * 1000) / 100

    expected_profit = revenue - production_cost

    return round(expected_profit, 2)

def calculate_type_specific_profit(price_lakh, company_type):

    unit_cost = TYPE_COSTS[company_type]

    revenue = (price_lakh * 1000) / 100

    production_cost = (unit_cost * 1000) / 100

    return round(revenue - production_cost, 2)

# Base pricing payoffs
BASE_PRICING_PAYOFFS = {
    ("Maintain", "Maintain"): (8, 8),
    ("Maintain", "Discount"): (3, 11),
    ("Discount", "Maintain"): (11, 3),
    ("Discount", "Discount"): (5, 5)
}

# Cost advantage / disadvantage when discounting
TYPE_ADJUSTMENTS = {
    "Low Cost": 2,
    "High Cost": -2
}

from itertools import product

BAYESIAN_STRATEGIES = list(
    product(
        PRICING_STRATEGIES,
        repeat=2
    )
)

COMPANY_TYPES = ["Low Cost", "High Cost"]

def calculate_bayesian_payoff(
    own_type,
    own_action,
    opponent_action,
    player="A"
):

    if player == "A":
        payoff_pair = BASE_PRICING_PAYOFFS[
            (own_action, opponent_action)
        ]

        base_payoff = payoff_pair[0]

    elif player == "B":
        payoff_pair = BASE_PRICING_PAYOFFS[
            (opponent_action, own_action)
        ]

        base_payoff = payoff_pair[1]

    else:
        raise ValueError("Player must be A or B")

    adjustment = 0

    if own_action == "Discount":
        adjustment = TYPE_ADJUSTMENTS[own_type]

    return base_payoff + adjustment


def calculate_bayesian_expected_utility(
    own_strategy,
    opponent_strategy,
    player="A"
):

    expected_utility = 0

    for own_type in COMPANY_TYPES:

        own_type_index = COMPANY_TYPES.index(own_type)

        own_action = own_strategy[own_type_index]

        own_probability = TYPE_PROBABILITIES[own_type]

        for opponent_type in COMPANY_TYPES:

            opponent_type_index = COMPANY_TYPES.index(
                opponent_type
            )

            opponent_action = opponent_strategy[
                opponent_type_index
            ]

            opponent_probability = TYPE_PROBABILITIES[
                opponent_type
            ]

            payoff = calculate_bayesian_payoff(
                own_type,
                own_action,
                opponent_action,
                player
            )

            expected_utility += (
                own_probability
                * opponent_probability
                * payoff
            )

    return round(expected_utility, 4)

def find_bayesian_nash_equilibrium():

    equilibria = []

    for strategy_a in BAYESIAN_STRATEGIES:

        for strategy_b in BAYESIAN_STRATEGIES:

            payoff_a = calculate_bayesian_expected_utility(
                strategy_a,
                strategy_b,
                player="A"
            )

            payoff_b = calculate_bayesian_expected_utility(
                strategy_b,
                strategy_a,
                player="B"
            )

            # Check whether A can improve by changing strategy
            best_a = max(
                calculate_bayesian_expected_utility(
                    alternative,
                    strategy_b,
                    player="A"
                )
                for alternative in BAYESIAN_STRATEGIES
            )

            # Check whether B can improve by changing strategy
            best_b = max(
                calculate_bayesian_expected_utility(
                    alternative,
                    strategy_a,
                    player="B"
                )
                for alternative in BAYESIAN_STRATEGIES
            )

            if payoff_a == best_a and payoff_b == best_b:

                equilibria.append({
                    "Company A Strategy": strategy_a,
                    "Company B Strategy": strategy_b,
                    "Expected Payoff A": payoff_a,
                    "Expected Payoff B": payoff_b
                })

    return equilibria



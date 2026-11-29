
import numpy as np

from config import (
    COMPANIES,
    MARKET_DEMAND,
    MIN_PRICE,
    MAX_PRICE,
    MAX_MARKETING_BUDGET,
    MAX_INNOVATION_BUDGET
)


def calculate_attractiveness(
    company_name,
    price,
    marketing_spend,
    innovation_spend,
    innovation_capability=0
):

    profile = COMPANIES[company_name]

    attractiveness = (
        100
        - 8 * (price - 11)
        + 0.5 * marketing_spend
        + 0.8 * innovation_spend
        * profile["innovation_efficiency"]
        + 0.3 * innovation_capability
        + profile["brand_strength"]
        + profile["distribution_strength"]
    )

    return round(attractiveness, 2)


def calculate_market_shares(attractiveness_scores):

    companies = list(attractiveness_scores.keys())

    scores = np.array(
        [attractiveness_scores[c] for c in companies]
    )

    # Numerical stability
    scores = scores / 10
    scores = scores - np.max(scores)

    probabilities = np.exp(scores)

    shares = probabilities / np.sum(probabilities)

    return {
        company: round(float(share), 4)
        for company, share in zip(companies, shares)
    }


def calculate_customer_demand(
    market_shares,
    market_demand=MARKET_DEMAND
):

    companies = list(market_shares.keys())

    exact_demands = {
        company: market_demand * market_shares[company]
        for company in companies
    }

    customer_demand = {
        company: int(exact_demands[company])
        for company in companies
    }

    remaining = market_demand - sum(customer_demand.values())

    ranked_companies = sorted(
        companies,
        key=lambda c: exact_demands[c] - customer_demand[c],
        reverse=True
    )

    for company in ranked_companies[:remaining]:
        customer_demand[company] += 1

    return customer_demand


def allocate_demand(
    customer_demand,
    planned_production,
    available_capacity
):

    companies = list(customer_demand.keys())

    sales = {company: 0 for company in companies}

    capacity_limits = {
        company: min(
            planned_production[company],
            available_capacity[company]
        )
        for company in companies
    }

    remaining_demand = sum(customer_demand.values())

    remaining_capacity = capacity_limits.copy()

    while remaining_demand > 0:

        active_companies = [
            c for c in companies
            if remaining_capacity[c] > 0
        ]

        if not active_companies:
            break

        total_weight = sum(
            customer_demand[c]
            for c in active_companies
        )

        if total_weight == 0:
            break

        allocations = {}

        for company in active_companies:

            share = (
                customer_demand[company] / total_weight
            )

            allocations[company] = share * remaining_demand

        allocated_this_round = 0

        for company in active_companies:

            allocation = min(
                allocations[company],
                remaining_capacity[company]
            )

            allocation = int(allocation)

            sales[company] += allocation

            remaining_capacity[company] -= allocation

            allocated_this_round += allocation

        if allocated_this_round == 0:
            break

        remaining_demand -= allocated_this_round

    return sales


def simulate_market(
    decisions,
    available_capacity,
    demand_multiplier=1.0,
    active_companies=None,
    innovation_capabilities=None
):

    if active_companies is None:
        active_companies = list(decisions.keys())

    if innovation_capabilities is None:
        innovation_capabilities = {}

    attractiveness = {}

    for company in active_companies:

        decision = decisions[company]

        attractiveness[company] = calculate_attractiveness(
            company,
            decision["price"],
            decision["marketing_spend"],
            decision["innovation_spend"],
            innovation_capability=innovation_capabilities.get(
                company, 0.0
            )
        )

    # Only active companies compete for market share
    market_shares = calculate_market_shares(attractiveness)

    adjusted_market_demand = round(
        MARKET_DEMAND * demand_multiplier
    )

    customer_demand = calculate_customer_demand(
        market_shares,
        market_demand=adjusted_market_demand
    )

    planned_production = {
        company: decisions[company]["planned_production"]
        for company in active_companies
    }

    active_capacity = {
        company: available_capacity[company]
        for company in active_companies
    }

    active_sales = allocate_demand(
        customer_demand,
        planned_production,
        active_capacity
    )

    # Preserve zero-sales entries for inactive companies
    actual_sales = {
        company: 0 for company in decisions
    }

    actual_sales.update(active_sales)

    return {
        "attractiveness": attractiveness,
        "market_shares": market_shares,
        "customer_demand": customer_demand,
        "actual_sales": actual_sales
    }

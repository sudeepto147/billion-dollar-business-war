from config import (
    COMPANIES,
    OTHER_OPEX
)

def calculate_revenue(price_lakh, units_sold):
    """
    Calculate revenue in ₹ Crore.
    """

    revenue = (price_lakh * units_sold) / 100

    return round(revenue, 2)

def calculate_production_cost(company_name, units_sold, cost_multiplier=1.0):
    """
    Calculate total production cost in ₹ Crore.
    """

    unit_cost = COMPANIES[company_name]["unit_cost"]

    production_cost = (
    COMPANIES[company_name]["unit_cost"]
    * units_sold
    * cost_multiplier
    / 100
)

    return round(production_cost, 2)

def calculate_total_expenses(
    production_cost,
    marketing_spend,
    innovation_spend,
    capacity_investment
):
    """
    Calculate total expenses in ₹ Crore.
    """

    total_expenses = (
        production_cost
        + marketing_spend
        + innovation_spend
        + OTHER_OPEX
    )

    return round(total_expenses, 2)

def calculate_operating_profit(revenue, total_expenses):

    operating_profit = revenue - total_expenses

    return round(operating_profit, 2)

def calculate_closing_cash(
    previous_cash,
    operating_profit,
    capacity_investment
):
    closing_cash = (
        previous_cash
        + operating_profit
        - capacity_investment
    )

    return round(closing_cash, 2)

def calculate_company_financials(
    company_name,
    price_lakh,
    units_sold,
    marketing_spend,
    innovation_spend,
    capacity_investment,
    previous_cash,
    cost_multiplier=1.0
):

    revenue = calculate_revenue(
        price_lakh,
        units_sold
    )

    production_cost = calculate_production_cost(
    company_name,
    units_sold,
    cost_multiplier
)

    total_expenses = calculate_total_expenses(
        production_cost,
        marketing_spend,
        innovation_spend,
        capacity_investment
    )

    operating_profit = calculate_operating_profit(
        revenue,
        total_expenses
    )

    closing_cash = calculate_closing_cash(
    previous_cash,
    operating_profit,
    capacity_investment
    )

    return {
        "company": company_name,
        "revenue": revenue,
        "production_cost": production_cost,
        "total_expenses": total_expenses,
        "operating_profit": operating_profit,
        "closing_cash": closing_cash
    }


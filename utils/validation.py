from config import (
    MIN_PRICE,
    MAX_PRICE,
    MAX_MARKETING_BUDGET,
    MAX_INNOVATION_BUDGET,
    MAX_CAPACITY_INVESTMENT,
    COMPANIES,
    OTHER_OPEX
)


def validate_company_decision(
    company_name,
    decision,
    company_state
):

    errors = []

    required_fields = [
        "price",
        "marketing_spend",
        "innovation_spend",
        "capacity_investment",
        "planned_production"
    ]

    # Check mandatory fields
    for field in required_fields:

        if field not in decision:
            errors.append(f"Missing decision field: {field}")

    if errors:
        return errors

    # Check numeric values
    for field in required_fields:

        value = decision[field]

        if isinstance(value, bool) or not isinstance(
            value, (int, float)
        ):
            errors.append(f"{field} must be numeric")
            continue

        if value < 0:
            errors.append(f"{field} cannot be negative")

    if errors:
        return errors

    # Price validation
    price = decision["price"]

    if not MIN_PRICE <= price <= MAX_PRICE:
        errors.append(
            f"Price must be between ₹{MIN_PRICE}L and ₹{MAX_PRICE}L"
        )

    # Budget validation
    if decision["marketing_spend"] > MAX_MARKETING_BUDGET:
        errors.append("Marketing budget exceeded")

    if decision["innovation_spend"] > MAX_INNOVATION_BUDGET:
        errors.append("Innovation budget exceeded")

    if decision["capacity_investment"] > MAX_CAPACITY_INVESTMENT:
        errors.append("Capacity investment limit exceeded")

    # Production validation
    available_capacity = company_state[company_name]["capacity"]

    planned_production = decision["planned_production"]

    if not isinstance(planned_production, int):
        errors.append("Planned production must be a whole number")

    elif planned_production > available_capacity:
        errors.append("Planned production exceeds available capacity")

    # Complete financial affordability validation

    planned_production = decision["planned_production"]

    production_cost = (
        COMPANIES[company_name]["unit_cost"]
        * planned_production
        / 100
    )

    total_committed_cost = (
        production_cost
        + decision["marketing_spend"]
        + decision["innovation_spend"]
        + decision["capacity_investment"]
        + OTHER_OPEX
    )

    available_cash = company_state[company_name]["cash"]

    if total_committed_cost > available_cash:
        errors.append(
            "Insufficient cash to cover production and planned expenditure"
        )

    return errors

def validate_all_decisions(decisions, company_state):

    all_errors = {}

    for company_name in company_state:

        if company_name not in decisions:

            all_errors[company_name] = [
                "Company decision not submitted"
            ]

            continue

        errors = validate_company_decision(
            company_name,
            decisions[company_name],
            company_state
        )

        if errors:
            all_errors[company_name] = errors

    return all_errors


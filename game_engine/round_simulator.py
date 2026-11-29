
from game_engine.demand import simulate_market
from game_engine.events import MARKET_EVENTS
from game_theory.innovation import calculate_innovation_capability

from game_engine.financial import (
    calculate_company_financials
)

from config import (
    COMPANIES,
    INITIAL_CASH,
    INITIAL_CAPACITY,
    CAPACITY_PER_CRORE,
    RECOVERY_INJECTION
)


def initialize_company_state():

    company_state = {}

    for company in COMPANIES:

        company_state[company] = {
            "cash": INITIAL_CASH,
            "capacity": INITIAL_CAPACITY,
            "status": "ACTIVE",
            "innovation_capability": 0.0,
            "recovery_used": False
        }

    return company_state


def process_recovery(company_state, company_name, accept_recovery):

    company = company_state[company_name]

    if company["status"] != "DISTRESSED":
        return False, "Company is not financially distressed."

    if company.get("recovery_used", False):
        company["status"] = "BANKRUPT"
        return False, "Recovery already used. Company bankrupt."

    if not accept_recovery:
        company["status"] = "BANKRUPT"
        return False, "Recovery declined. Company bankrupt."

    company["cash"] += RECOVERY_INJECTION
    company["recovery_used"] = True

    if company["cash"] > 0:
        company["status"] = "ACTIVE"
        return True, "Company successfully recovered."

    company["status"] = "BANKRUPT"

    return False, "Recovery insufficient. Company bankrupt."


def simulate_round(decisions, company_state, event=None):

    if event is None:
        event = MARKET_EVENTS["normal_market"]

    # 1. Extract available production capacity
    available_capacity = {
        company: (
            company_state[company]["capacity"]
            if company_state[company]["status"] == "ACTIVE"
            else 0
        )
        for company in COMPANIES
    }

    # 2. Run market simulation
    market_results = simulate_market(
    decisions,
    available_capacity,
    demand_multiplier=event["demand_multiplier"],
    active_companies=[
        company for company in COMPANIES
        if company_state[company]["status"] == "ACTIVE"
    ],
    innovation_capabilities={
        company: company_state[company].get(
            "innovation_capability", 0.0
        )
        for company in COMPANIES
    }
)

    # 3. Calculate financial performance
    financial_results = {}

    # 4. Prepare updated company positions
    updated_state = {}

    for company in COMPANIES:

        # Skip companies that are not ACTIVE
        if company_state[company]["status"] != "ACTIVE":

            financial_results[company] = {
                "company": company,
                "revenue": 0,
                "production_cost": 0,
                "total_expenses": 0,
                "operating_profit": 0,
                "closing_cash": company_state[company]["cash"]
            }

            updated_state[company] = company_state[company].copy()

            continue

        decision = decisions[company]

        units_sold = market_results["actual_sales"][company]

        previous_cash = company_state[company]["cash"]

        capacity_investment = decision["capacity_investment"]

        # 5. Calculate company financials
        financial = calculate_company_financials(
            company_name=company,
            price_lakh=decision["price"],
            units_sold=units_sold,
            marketing_spend=decision["marketing_spend"],
            innovation_spend=decision["innovation_spend"],
            capacity_investment=capacity_investment,
            previous_cash=previous_cash,
            cost_multiplier=event["cost_multiplier"]
        )

        financial_results[company] = financial

        # 6. Calculate accumulated innovation capability
        innovation_capability = calculate_innovation_capability(
            previous_capability=company_state[company].get(
                "innovation_capability", 0.0
            ),
            innovation_spend=decision["innovation_spend"],
            innovation_efficiency=COMPANIES[company]["innovation_efficiency"]
        )

        # 7. Capacity investment becomes available NEXT round
        new_capacity = (
            company_state[company]["capacity"]
            + int(capacity_investment * CAPACITY_PER_CRORE)
        )

        # 8. Determine company financial status
        closing_cash = financial["closing_cash"]

        if closing_cash <= 0:
            company_status = "DISTRESSED"
        else:
            company_status = "ACTIVE"

        # 9. Update company position
        updated_state[company] = {
            "cash": closing_cash,
            "capacity": new_capacity,
            "status": company_status,
            "innovation_capability": innovation_capability,
            "recovery_used": company_state[company].get(
                "recovery_used", False
            )
        }

    return {
        "market_results": market_results,
        "financial_results": financial_results,
        "updated_state": updated_state
    }

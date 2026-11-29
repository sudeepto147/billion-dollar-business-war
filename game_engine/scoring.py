from config import COMPANIES

SCORING_WEIGHTS = {
    "profit": 0.30,
    "cash": 0.25,
    "market_share": 0.25,
    "innovation": 0.20
}

def normalize_scores(values):

    minimum = min(values.values())
    maximum = max(values.values())

    if maximum == minimum:
        return {
            company: 50.0
            for company in values
        }

    normalized = {}

    for company, value in values.items():

        score = (
            (value - minimum)
            / (maximum - minimum)
        ) * 100

        normalized[company] = round(score, 2)

    return normalized

def calculate_performance_metrics(game_history, final_company_state):

    metrics = {
        company: {
            "cumulative_profit": 0,
            "final_cash": final_company_state[company]["cash"],
            "cumulative_market_share": 0,
            "innovation_performance": 0
        }
        for company in COMPANIES
    }

    total_rounds = len(game_history)

    # Process every round
    for round_result in game_history:

        market_results = round_result["market_results"]
        financial_results = round_result["financial_results"]
        decisions = round_result["decisions"]

        # Process every company within each round
        for company in COMPANIES:

            # Accumulate operating profit
            metrics[company]["cumulative_profit"] += (
                financial_results[company]["operating_profit"]
            )

            # Accumulate market share
            metrics[company]["cumulative_market_share"] += (
                market_results["market_shares"].get(company, 0)
            )

            # Accumulate innovation performance
            metrics[company]["innovation_performance"] = (
            round_result["company_state"][company]["innovation_capability"]
            )

    # Calculate average market share AFTER processing all rounds
    for company in COMPANIES:

        metrics[company]["average_market_share"] = (
            metrics[company]["cumulative_market_share"]
            / total_rounds
        )

        metrics[company]["cumulative_profit"] = round(
            metrics[company]["cumulative_profit"], 2
        )

        metrics[company]["innovation_performance"] = round(
            metrics[company]["innovation_performance"], 2
        )

    return metrics

def generate_leaderboard(game_history, final_company_state):

    metrics = calculate_performance_metrics(
        game_history,
        final_company_state
    )

    # Extract individual performance metrics
    profit_values = {
        c: metrics[c]["cumulative_profit"]
        for c in COMPANIES
    }

    cash_values = {
        c: metrics[c]["final_cash"]
        for c in COMPANIES
    }

    market_values = {
        c: metrics[c]["average_market_share"]
        for c in COMPANIES
    }

    innovation_values = {
        c: metrics[c]["innovation_performance"]
        for c in COMPANIES
    }

    # Normalize each metric
    profit_scores = normalize_scores(profit_values)

    cash_scores = normalize_scores(cash_values)

    market_scores = normalize_scores(market_values)

    innovation_scores = normalize_scores(innovation_values)

    leaderboard = []

    for company in COMPANIES:

        final_score = (
            profit_scores[company] * SCORING_WEIGHTS["profit"]
            + cash_scores[company] * SCORING_WEIGHTS["cash"]
            + market_scores[company] * SCORING_WEIGHTS["market_share"]
            + innovation_scores[company] * SCORING_WEIGHTS["innovation"]
        )
        # Bankruptcy penalty
        if final_company_state[company]["status"] == "BANKRUPT":
            final_score = 0
            
        leaderboard.append({
            "company": company,
            "cumulative_profit": round(profit_values[company], 2),
            "final_cash": round(cash_values[company], 2),
            "average_market_share": round(
                market_values[company] * 100, 2
            ),
            "innovation_performance": round(
                innovation_values[company], 2
            ),
            "final_score": round(final_score, 2)
        })

    leaderboard.sort(
        key=lambda x: x["final_score"],
        reverse=True
    )

    for rank, company_data in enumerate(leaderboard, start=1):

        company_data["rank"] = rank

    return leaderboard




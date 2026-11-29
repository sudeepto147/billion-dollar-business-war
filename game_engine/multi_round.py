from game_engine.round_simulator import (
    initialize_company_state,
    simulate_round,
    process_recovery
)

from game_engine.events import MARKET_EVENTS, ROUND_EVENT_SCHEDULE

from config import TOTAL_ROUNDS, COMPANIES

def simulate_complete_game(
    round_decisions,
    recovery_decisions=None,
    initial_company_state=None
):
    if recovery_decisions is None:
        recovery_decisions = {}
    if len(round_decisions) != TOTAL_ROUNDS:
        raise ValueError(
            f"Exactly {TOTAL_ROUNDS} rounds of decisions are required."
        )

    # Initialize company positions
    company_state = (
    initial_company_state.copy()
    if initial_company_state is not None
    else initialize_company_state()
)

    game_history = []

    # Execute each round
    for round_number in range(1, TOTAL_ROUNDS + 1):

        print(f"\nProcessing Round {round_number}...")

        # Process recovery decisions before the round begins
        round_recovery = recovery_decisions.get(round_number, {})

        for company in COMPANIES:

            if company_state[company]["status"] == "DISTRESSED":

                accept_recovery = round_recovery.get(company, False)

                success, message = process_recovery(
                    company_state,
                    company,
                    accept_recovery
                )

                print(company, "| Recovery:", message)

        decisions = round_decisions[round_number - 1]

        event_key = ROUND_EVENT_SCHEDULE[round_number]
        current_event = MARKET_EVENTS[event_key]

        round_results = simulate_round(
            decisions,
            company_state,
            event=current_event
)
        

        # Carry forward company positions
        company_state = round_results["updated_state"]

        # Store results
        game_history.append({
    "round": round_number,
    "decisions": decisions.copy(),
    "market_results": round_results["market_results"],
    "financial_results": round_results["financial_results"],
    "company_state": company_state.copy(),
    "event": current_event["name"],
    "event_key": event_key,
})

    return {
        "game_history": game_history,
        "final_company_state": company_state
    }


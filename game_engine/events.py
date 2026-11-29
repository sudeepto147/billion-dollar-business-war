# Market Events Configuration

MARKET_EVENTS = {

    "battery_shortage": {
        "name": "Battery Supply Shortage",
        "description": "Battery prices increase due to supply constraints.",
        "cost_multiplier": 1.10,
        "demand_multiplier": 1.0
    },

    "government_subsidy": {
        "name": "Government EV Subsidy",
        "description": "Government incentives increase EV demand.",
        "cost_multiplier": 1.0,
        "demand_multiplier": 1.20
    },

    "ev_adoption_boom": {
        "name": "EV Adoption Boom",
        "description": "Consumer interest in electric vehicles surges.",
        "cost_multiplier": 1.0,
        "demand_multiplier": 1.25
    },

    "supply_chain_disruption": {
        "name": "Supply Chain Disruption",
        "description": "Logistics and input costs rise, increasing unit production costs.",
        "cost_multiplier": 1.15,
        "demand_multiplier": 1.0
    },

    "normal_market": {
        "name": "Normal Market Conditions",
        "description": "No major external market shock.",
        "cost_multiplier": 1.0,
        "demand_multiplier": 1.0
    }
}

# Market Event Schedule

ROUND_EVENT_SCHEDULE = {
    1: "normal_market",
    2: "battery_shortage",
    3: "government_subsidy",
    4: "supply_chain_disruption",
    5: "ev_adoption_boom"
}
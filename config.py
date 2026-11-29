# ==========================================
# THE BILLION-DOLLAR BUSINESS WAR
# Central Game Configuration
# ==========================================

# Game Settings

TOTAL_COMPANIES = 6
TOTAL_ROUNDS = 5

INITIAL_CASH = 300  # ₹ Crore

INITIAL_CAPACITY = 2000  # Vehicles per round

MARKET_DEMAND = 8000  # Vehicles per round

MIN_PRICE = 9  # ₹ Lakh per vehicle
MAX_PRICE = 14  # ₹ Lakh per vehicle

MAX_MARKETING_BUDGET = 20  # ₹ Crore
MAX_INNOVATION_BUDGET = 15  # ₹ Crore
MAX_CAPACITY_INVESTMENT = 20  # ₹ Crore

OTHER_OPEX = 5  # ₹ Crore per round

CAPACITY_PER_CRORE = 25  # Additional vehicles per ₹ Crore invested
RECOVERY_INJECTION = 50
# Company Profiles

COMPANIES = {

    "AutoNova": {
        "unit_cost": 7.5,
        "brand_strength": 2,
        "innovation_efficiency": 1.0,
        "distribution_strength": 1,
        "advantage": "Low Production Cost"
    },

    "TechEdge": {
        "unit_cost": 8.2,
        "brand_strength": 1,
        "innovation_efficiency": 1.5,
        "distribution_strength": 1,
        "advantage": "Technology and Innovation"
    },

    "RetailX": {
        "unit_cost": 8.3,
        "brand_strength": 2,
        "innovation_efficiency": 1.0,
        "distribution_strength": 2,
        "advantage": "Brand and Distribution"
    },

    "LogiCore": {
        "unit_cost": 7.8,
        "brand_strength": 1,
        "innovation_efficiency": 1.0,
        "distribution_strength": 2,
        "advantage": "Supply Chain Efficiency"
    },

    "VoltMax": {
        "unit_cost": 8.5,
        "brand_strength": 1,
        "innovation_efficiency": 1.2,
        "distribution_strength": 1,
        "advantage": "Financial Strength"
    },

    "GreenMotion": {
        "unit_cost": 8.0,
        "brand_strength": 2,
        "innovation_efficiency": 1.2,
        "distribution_strength": 1,
        "advantage": "Sustainable Manufacturing"
    }

}



if __name__ == "__main__":

    print("GAME CONFIGURATION LOADED")
    print("-------------------------")

    print("Total Companies:", TOTAL_COMPANIES)
    print("Total Rounds:", TOTAL_ROUNDS)

    print("\nCOMPETING COMPANIES:")

    for company, details in COMPANIES.items():
        print(company, "-", details["advantage"])
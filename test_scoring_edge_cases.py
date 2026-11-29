
from game_engine.scoring import normalize_scores

print("\n========== SCORING EDGE CASE TESTS ==========")

# Test 1: Identical performance
identical_values = {
    "AutoNova": 50,
    "TechEdge": 50,
    "RetailX": 50
}

identical_scores = normalize_scores(identical_values)

print("Identical performance:", identical_scores)

assert all(score == 50 for score in identical_scores.values())


# Test 2: Different performance
different_values = {
    "AutoNova": 10,
    "TechEdge": 50,
    "RetailX": 90
}

different_scores = normalize_scores(different_values)

print("Different performance:", different_scores)

assert different_scores["AutoNova"] == 0
assert different_scores["TechEdge"] == 50
assert different_scores["RetailX"] == 100


# Test 3: Zero innovation investment
zero_innovation = {
    "AutoNova": 0,
    "TechEdge": 0,
    "RetailX": 0
}

zero_scores = normalize_scores(zero_innovation)

print("Zero innovation:", zero_scores)

assert all(score == 50 for score in zero_scores.values())

print("\nAll scoring edge-case tests passed!")

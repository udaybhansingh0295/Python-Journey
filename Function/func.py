def score_calculate(coins, diamonds):
    score = coins * 10 + diamonds * 50
    return score

print(score_calculate(5,10))
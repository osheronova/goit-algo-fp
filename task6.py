def greedy_algorithm(items: dict, budget: int):
    ranked = sorted(items.items(), key=lambda kv: kv[1]["calories"] / kv[1]["cost"], reverse=True)
    chosen, spent, calories = [], 0, 0
    for name, it in ranked:
        if spent + it["cost"] <= budget:
            chosen.append(name)
            spent += it["cost"]
            calories += it["calories"]
    return chosen, spent, calories


def dynamic_programming(items: dict, budget: int):
    names = list(items)
    dp = [0] * (budget + 1)
    pick = [[False] * (budget + 1) for _ in range(len(names))]

    for i, name in enumerate(names):
        c = items[name]["cost"]
        cal = items[name]["calories"]
        for b in range(budget, c - 1, -1):
            cand = dp[b - c] + cal
            if cand > dp[b]:
                dp[b] = cand
                pick[i][b] = True

    b = budget
    chosen = []
    for i in range(len(names) - 1, -1, -1):
        if pick[i][b]:
            name = names[i]
            chosen.append(name)
            b -= items[name]["cost"]
    chosen.reverse()
    spent = sum(items[x]["cost"] for x in chosen)
    return chosen, spent, dp[budget]


if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350},
    }
    budget = 100
    print("Greedy:", greedy_algorithm(items, budget))
    print("DP:", dynamic_programming(items, budget))

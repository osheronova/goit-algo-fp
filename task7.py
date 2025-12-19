import random
import matplotlib.pyplot as plt


def monte_carlo_dice(n: int = 200_000):
    counts = {s: 0 for s in range(2, 13)}
    rr = random.randrange
    for _ in range(n):
        s = rr(1, 7) + rr(1, 7)
        counts[s] += 1
    probs = {s: counts[s] / n for s in counts}
    return counts, probs


def analytical_probs():
    return {
        2: 1/36, 3: 2/36, 4: 3/36, 5: 4/36, 6: 5/36, 7: 6/36,
        8: 5/36, 9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36
    }


def plot_probs(mc: dict, an: dict):
    xs = list(range(2, 13))
    mc_y = [mc[x] for x in xs]
    an_y = [an[x] for x in xs]

    plt.figure(figsize=(9, 5))
    plt.plot(xs, mc_y, marker="o", label="Monte Carlo")
    plt.plot(xs, an_y, marker="o", label="Analytical")
    plt.xticks(xs)
    plt.xlabel("Sum")
    plt.ylabel("Probability")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()


if __name__ == "__main__":
    counts, mc = monte_carlo_dice()
    an = analytical_probs()

    print("Sum | MC_prob | An_prob | diff")
    for s in range(2, 13):
        print(f"{s:>3} | {mc[s]:.6f} | {an[s]:.6f} | {abs(mc[s]-an[s]):.6f}")

    plot_probs(mc, an)

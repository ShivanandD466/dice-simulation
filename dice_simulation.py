# dice_simulation.py
# Requirements:
#   pip install numpy scipy matplotlib

import numpy as np
from scipy.stats import randint
import matplotlib.pyplot as plt

def simulate_dice(n_rolls=10000, seed=None):
    """
    Simulate rolling two fair dice n_rolls times using scipy.
    Returns counts and percentages for sums 2..12.
    """
    # randint.rvs(low, high) draws integers in [low, high)
    rolls = randint.rvs(1, 7, size=(n_rolls, 2), random_state=seed)
    sums = rolls.sum(axis=1)
    counts = np.bincount(sums, minlength=13)[2:13]  # indices 2..12
    percentages = counts / n_rolls * 100.0
    return counts, percentages

def theoretical_distribution():
    # Number of combinations (for two dice) that make sums 2..12
    counts = np.array([1,2,3,4,5,6,5,4,3,2,1])
    percentages = counts / 36.0 * 100.0
    return counts, percentages

def print_results(counts, percentages):
    print("Sum\tCount\tPercentage (sim)")
    for s, c, p in zip(range(2,13), counts, percentages):
        print(f"{s:2d}\t{c:5d}\t{p:6.2f}%")

def compare_with_theory(sim_percent):
    t_counts, t_percent = theoretical_distribution()
    print("\nSum\tTheory%\tSim%\tDiff% (Sim-Theory)")
    for s, tp, sp in zip(range(2,13), t_percent, sim_percent):
        print(f"{s:2d}\t{tp:6.2f}%\t{sp:6.2f}%\t{(sp-tp):7.2f}%")

def plot_results(percentages, filename="dice_distribution.png"):
    sums = list(range(2,13))
    plt.figure(figsize=(9,5))
    plt.bar(sums, percentages)
    plt.xticks(sums)
    plt.xlabel("Sum of two dice")
    plt.ylabel("Percentage (%)")
    plt.title("Distribution of sums from rolling two dice (simulated)")
    plt.grid(axis='y', linestyle=':', alpha=0.5)
    plt.tight_layout()
    plt.savefig(filename)
    print(f"Plot saved to {filename}")
    plt.show()

if __name__ == "__main__":
    N = 10000
    SEED = 42  # use None for different randomness each run
    counts, percentages = simulate_dice(n_rolls=N, seed=SEED)
    print_results(counts, percentages)
    compare_with_theory(percentages)
    plot_results(percentages)

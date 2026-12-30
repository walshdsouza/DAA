def find_subsets(weights, target, index=0, current_sum=0, chosen=None, binary=None):
    if chosen is None:
        chosen = []
    if binary is None:
        binary = []

    # 1. Base Case: Found a valid subset
    if current_sum == target:
        print("Subset found:", chosen, "| x =", binary)
        return

    # 2. Stopping / Pruning Case: Out of elements or sum exceeded target
    if index == len(weights) or current_sum > target:
        return

    # 3. Choice A: INCLUDE weights[index] (1)
    chosen.append(weights[index])
    binary.append(1)
    find_subsets(weights, target, index + 1, current_sum + weights[index], chosen, binary)
    chosen.pop()   # Backtrack
    binary.pop()   # Backtrack

    # 4. Choice B: EXCLUDE weights[index] (0)
    binary.append(0)
    find_subsets(weights, target, index + 1, current_sum, chosen, binary)
    binary.pop()   # Backtrack


def main():
    n = int(input("Enter number of elements: "))
    weights = list(map(int, input(f"Enter {n} weights (space separated): ").split()))
    target = int(input("Enter target sum: "))

    if len(weights) != n:
        print("Error: number of weights does not match n.")
        return

    weights.sort()
    print("\nSorted weights:", weights)
    print("Target sum:", target, "\n")

    if not weights or weights[0] > target or sum(weights) < target:
        print("No solution possible.")
        return

    find_subsets(weights, target)


if __name__ == "__main__":
    main()
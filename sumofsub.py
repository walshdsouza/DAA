def find_subsets(weights, target, index=0, current_sum=0, chosen=None):
    if chosen is None:
        chosen = []

    # 1. Base Case: Found a valid subset
    if current_sum == target:
        print("Subset found:", chosen)
        return

    # 2. Pruning / Stopping Case: Out of elements or sum exceeded target
    if index == len(weights) or current_sum > target:
        return

    # 3. Choice A: INCLUDE weights[index]
    chosen.append(weights[index])
    find_subsets(weights, target, index + 1, current_sum + weights[index], chosen)
    chosen.pop()  # Backtrack (remove it before trying the next choice)

    # 4. Choice B: EXCLUDE weights[index]
    find_subsets(weights, target, index + 1, current_sum, chosen)


def main():
    n = int(input("Enter number of elements: "))
    weights = list(map(int, input(f"Enter {n} weights (space separated): ").split()))
    target = int(input("Enter target sum: "))

    if len(weights) != n:
        print("Error: number of weights does not match n.")
        return

    weights.sort()  # Sorting helps stop early when numbers get too big
    print("\nSorted weights:", weights)
    print("Target sum:", target, "\n")

    find_subsets(weights, target)


if __name__ == "__main__":
    main()
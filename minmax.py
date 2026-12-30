a = []


def MaxMin(i, j):
    if i == j:
        mx = a[i]
        mn = a[i]
        print(f"{i} {j} {mx} {mn}")
        return mx, mn

    elif i == j - 1:
        if a[i] < a[j]:
            mx = a[j]
            mn = a[i]
        else:
            mx = a[i]
            mn = a[j]
        print(f"{i} {j} {mx} {mn}")
        return mx, mn

    else:
        mid = (i + j) // 2

        max1, min1 = MaxMin(i, mid)
        max2, min2 = MaxMin(mid + 1, j)

        mx = max1 if max1 > max2 else max2
        mn = min1 if min1 < min2 else min2

        print(f"{i} {j} {mx} {mn}")
        return mx, mn


print("Enter Size:")
n = int(input().strip())

print("Enter Elements:")
a = [0] + list(map(int, input().strip().split()))

print("i j max min")
maximum, minimum = MaxMin(1, n)
print("Maximum:", maximum)
print("Minimum:", minimum)
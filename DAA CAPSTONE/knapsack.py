
# Mini Courier Planner
# 0/1 Knapsack using Dynamic Programming

from parcel import parcels

def knapsack(parcels, capacity):

    n = len(parcels)

    # Create DP table
    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    # Fill the DP table
    for i in range(1, n + 1):

        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for w in range(capacity + 1):

            if weight <= w:

                dp[i][w] = max(
                    value + dp[i - 1][w - weight],
                    dp[i - 1][w]
                )

            else:
                dp[i][w] = dp[i - 1][w]

    # Find selected parcels
    selected = []
    w = capacity

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:

            selected.append(parcels[i - 1])
            w -= parcels[i - 1]["weight"]

    selected.reverse()

    return selected, dp[n][capacity], dp


def display_result(selected, max_value, capacity, dp):

    print("\n========== KNAPSACK OPTIMIZATION ==========")

    total_weight = sum(p["weight"] for p in selected)

    print("Vehicle Capacity:", capacity, "kg")

    print("\nSelected Parcels:")

    for parcel in selected:
        print(
            parcel["id"],
            "| Weight:", parcel["weight"], "kg",
            "| Value:", parcel["value"]
        )

    print("\nTotal Weight:", total_weight, "kg")
    print("Maximum Total Value:", max_value)

    print("\nDP Table:")

    for row in dp:
        print(row)


if __name__ == "__main__":

    capacity = 10

    selected, max_value, dp = knapsack(parcels, capacity)

    display_result(selected, max_value, capacity, dp)

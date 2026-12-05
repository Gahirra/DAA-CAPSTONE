
# Mini Courier Planner
# Parcel Prioritization using Merge Sort

parcels = [
    {"id": "P1", "weight": 5, "priority": "High",
     "value": 100, "destination": "A"},

    {"id": "P2", "weight": 3, "priority": "Medium",
     "value": 60, "destination": "B"},

    {"id": "P3", "weight": 4, "priority": "High",
     "value": 80, "destination": "C"},

    {"id": "P4", "weight": 2, "priority": "Low",
     "value": 30, "destination": "D"},

    {"id": "P5", "weight": 6, "priority": "Medium",
     "value": 90, "destination": "C"}
]

# Convert priority into numerical values
priority_order = {
    "High": 3,
    "Medium": 2,
    "Low": 1
}


def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if priority_order[left[i]["priority"]] >= priority_order[right[j]["priority"]]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def display_parcels(arr):

    print("\n========== PARCEL PRIORITIZATION ==========")

    print("Parcel ID | Weight | Priority | Value")

    for parcel in arr:
        print(
            parcel["id"], "|",
            parcel["weight"], "|",
            parcel["priority"], "|",
            parcel["value"]
        )


if __name__ == "__main__":

    sorted_parcels = merge_sort(parcels)

    display_parcels(sorted_parcels)

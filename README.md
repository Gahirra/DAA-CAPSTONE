# DAA-CAPSTONE
# Mini-Courier Planner

## 1. Project Overview

Mini-Courier Planner is a Python-based project that helps plan parcel deliveries efficiently.

It prioritizes parcels, selects the best combination of parcels according to vehicle capacity, calculates shortest paths between locations, and generates a delivery route.

## 2. Objectives

- Prioritize parcels based on their priority.
- Select parcels within the vehicle weight capacity.
- Find shortest paths between delivery locations.
- Generate an efficient delivery route.
- Measure the performance of different algorithms.

## 3. Algorithms Used

### Merge Sort
Used to sort parcels according to priority.

Time Complexity: O(n log n)

### 0/1 Knapsack
Used to select parcels that provide maximum total value without exceeding vehicle capacity.

Time Complexity: O(nW)

### Dijkstra's Algorithm
Used to calculate shortest distances between delivery locations.

Time Complexity: O((V + E) log V) using a priority queue.

### Nearest Neighbour TSP
Used to generate a delivery route by repeatedly choosing the nearest unvisited destination.

This is an approximation algorithm.

### Performance Analysis
Python's time module measures execution time, and Matplotlib generates runtime comparison graphs.

## 4. Technologies Used

- Python
- VS Code
- Matplotlib
- Heapq
- Time

## 5. Project Files

- main.py: Runs the complete project.
- parcels.py: Stores parcel information and implements Merge Sort.
- knapsack.py: Implements the Knapsack algorithm.
- graph.py: Stores the delivery graph and implements Dijkstra's algorithm.
- tsp.py: Implements the Nearest Neighbour TSP algorithm.
- performance.py: Measures algorithm execution time.
- dataset.py: Stores additional project data.
- runtime_comparison.png: Shows performance comparison graphs.

## 6. How to Run

Install Matplotlib:

python3 -m pip install matplotlib

Run the main project:

python3 main.py

Run performance testing:

python3 performance.py

## 7. Sample Results

- Vehicle capacity: 10 kg
- Selected parcels: P1, P2 and P4
- Total selected weight: 10 kg
- Maximum parcel value: 190
- Delivery route: W -> B -> A -> D -> W
- Total delivery distance: 20 km

## 8. Conclusion

The Mini-Courier Planner demonstrates the practical use of Design and Analysis of Algorithms.

It combines sorting, dynamic programming, shortest-path algorithms and route approximation to create a courier delivery plan.

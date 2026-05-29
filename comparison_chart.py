#!/usr/bin/env python3
"""CloudFlow - Scheduling Algorithm Performance Analysis"""

import matplotlib.pyplot as plt

# CloudFlow Results

algorithms = ["FCFS", "SJF", "Round Robin"]

avg_waiting_time = [12.2, 7.0, 12.6]
avg_turnaround_time = [17.8, 12.6, 18.2]

print("=" * 75)
print("CloudFlow - Cloud Server Task Management System")
print("Scheduling Algorithm Performance Analysis")
print("=" * 75)

# ---------------- WAITING TIME CHART ----------------

plt.figure(figsize=(8, 5))

plt.bar(algorithms, avg_waiting_time)

plt.title("CloudFlow: Average Waiting Time Comparison")
plt.xlabel("Scheduling Algorithms")
plt.ylabel("Average Waiting Time")

plt.grid(axis="y")

for i, value in enumerate(avg_waiting_time):
    plt.text(i, value + 0.2, f"{value:.2f}", ha="center")

plt.savefig("waiting_time_comparison.png")

# ---------------- TURNAROUND TIME CHART ----------------

plt.figure(figsize=(8, 5))

plt.bar(algorithms, avg_turnaround_time)

plt.title("CloudFlow: Average Turnaround Time Comparison")
plt.xlabel("Scheduling Algorithms")
plt.ylabel("Average Turnaround Time")

plt.grid(axis="y")

for i, value in enumerate(avg_turnaround_time):
    plt.text(i, value + 0.2, f"{value:.2f}", ha="center")

plt.savefig("turnaround_time_comparison.png")

# ---------------- SHOW CHARTS ----------------

plt.show()

# ---------------- ANALYSIS ----------------

best_wait = algorithms[
    avg_waiting_time.index(
        min(avg_waiting_time)
    )
]

best_tat = algorithms[
    avg_turnaround_time.index(
        min(avg_turnaround_time)
    )
]

print("\nPerformance Summary")
print("-" * 75)

print(f"FCFS Average Waiting Time        : {avg_waiting_time[0]}")
print(f"SJF Average Waiting Time         : {avg_waiting_time[1]}")
print(f"Round Robin Average Waiting Time : {avg_waiting_time[2]}")

print()

print(f"FCFS Average Turnaround Time        : {avg_turnaround_time[0]}")
print(f"SJF Average Turnaround Time         : {avg_turnaround_time[1]}")
print(f"Round Robin Average Turnaround Time : {avg_turnaround_time[2]}")

print("\nCloudFlow Analysis")
print("-" * 75)

print(f"Best Waiting Time Algorithm     : {best_wait}")
print(f"Best Turnaround Time Algorithm  : {best_tat}")
print("Best Fairness Algorithm         : Round Robin")

print("\nFinal Recommendation")
print("-" * 75)

print("SJF achieved the lowest waiting time")
print("and turnaround time, making it the")
print("most efficient algorithm for this")
print("CloudFlow workload.")

print("\nRound Robin provided the best fairness")
print("by ensuring all cloud tasks received")
print("CPU time in regular intervals.")

print("\nFCFS was the simplest algorithm")
print("but resulted in higher waiting times.")

print("\nChart files generated:")
print("1. waiting_time_comparison.png")
print("2. turnaround_time_comparison.png")
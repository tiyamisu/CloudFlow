#!/usr/bin/env python3
"""CloudFlow - Scheduling Algorithm Comparison."""

print("CloudFlow - Cloud Server Task Management System")
print("Comparative Analysis of CPU Scheduling Algorithms")
print("=" * 75)

# Results obtained from execution

fcfs_wait = 12.20
fcfs_tat = 17.80

sjf_wait = 7.00
sjf_tat = 12.60

rr_wait = 12.60
rr_tat = 18.20

# Display comparison table

print("\nPerformance Comparison")
print("-" * 75)

print(
    f"{'Algorithm':<20}"
    f"{'Avg Waiting Time':<20}"
    f"{'Avg Turnaround Time':<20}"
)

print("-" * 75)

print(
    f"{'FCFS':<20}"
    f"{fcfs_wait:<20.2f}"
    f"{fcfs_tat:<20.2f}"
)

print(
    f"{'SJF':<20}"
    f"{sjf_wait:<20.2f}"
    f"{sjf_tat:<20.2f}"
)

print(
    f"{'Round Robin':<20}"
    f"{rr_wait:<20.2f}"
    f"{rr_tat:<20.2f}"
)

print("-" * 75)

# Determine best algorithms

algorithms = {
    "FCFS": (fcfs_wait, fcfs_tat),
    "SJF": (sjf_wait, sjf_tat),
    "Round Robin": (rr_wait, rr_tat)
}

best_wait = min(algorithms, key=lambda x: algorithms[x][0])
best_tat = min(algorithms, key=lambda x: algorithms[x][1])

# Analysis Section

print("\nCloudFlow Analysis")
print("=" * 75)

print(f"Best Average Waiting Time     : {best_wait}")
print(f"Best Average Turnaround Time  : {best_tat}")
print("Best Fairness                : Round Robin")

print("\nAlgorithm Evaluation")
print("-" * 75)

print("FCFS (First Come First Serve)")
print("• Executes cloud tasks in arrival order.")
print("• Easy to implement and understand.")
print("• Can result in higher waiting times.")

print("\nSJF (Shortest Job First)")
print("• Prioritizes shorter cloud tasks.")
print("• Produces the lowest waiting time.")
print("• Improves overall server efficiency.")

print("\nRound Robin")
print("• Gives every cloud task equal CPU access.")
print("• Prevents any task from monopolizing resources.")
print("• Provides better fairness and responsiveness.")

# Final Conclusion

print("\nFinal Recommendation")
print("=" * 75)

print("For the CloudFlow Cloud Server Task Management System:")

print("\n1. SJF achieved the lowest Average Waiting Time (7.00)")
print("   and Average Turnaround Time (12.60).")

print("\n2. Round Robin provided the highest fairness")
print("   by ensuring all cloud tasks received CPU time.")

print("\n3. FCFS was the simplest scheduling algorithm")
print("   but was less efficient than SJF.")

print("\nProject Conclusion:")
print("SJF is the most efficient scheduling algorithm")
print("for this CloudFlow workload, while Round Robin")
print("is the preferred choice for shared cloud")
print("environments where fairness is important.")
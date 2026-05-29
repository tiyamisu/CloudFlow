#!/usr/bin/env python3
"""CloudFlow - FCFS Scheduling Implementation."""

TASKS = [
    {"id": "T1", "description": "Video Processing", "burst": 10},
    {"id": "T2", "description": "Database Query", "burst": 3},
    {"id": "T3", "description": "File Upload", "burst": 5},
    {"id": "T4", "description": "Image Compression", "burst": 2},
    {"id": "T5", "description": "Data Analytics", "burst": 8},
]


def print_header():
    print("=" * 75)
    print("CloudFlow - Cloud Server Task Management System")
    print("CPU Scheduling Algorithm: First Come First Serve (FCFS)")
    print("=" * 75)

    print("\nIncoming Cloud Tasks:")
    for task in TASKS:
        print(f"{task['id']} -> {task['description']} (Burst Time: {task['burst']})")

    print("\nScheduling Policy:")
    print("Tasks are executed in the order they arrive at the cloud server.")
    print("-" * 75)


def calculate_fcfs(tasks):
    waiting_times = []
    turnaround_times = []
    current_time = 0

    for task in tasks:
        waiting_time = current_time
        turnaround_time = waiting_time + task["burst"]

        waiting_times.append(waiting_time)
        turnaround_times.append(turnaround_time)

        current_time += task["burst"]

    return waiting_times, turnaround_times


def display_results(tasks, waiting_times, turnaround_times):
    print("\nExecution Results")
    print("-" * 75)

    print(
        f"{'Task ID':<8}"
        f"{'Description':<22}"
        f"{'Burst':<8}"
        f"{'Waiting':<10}"
        f"{'Turnaround':<12}"
    )

    print("-" * 75)

    for task, wait, turnaround in zip(tasks, waiting_times, turnaround_times):
        print(
            f"{task['id']:<8}"
            f"{task['description']:<22}"
            f"{task['burst']:<8}"
            f"{wait:<10}"
            f"{turnaround:<12}"
        )

    avg_wait = sum(waiting_times) / len(waiting_times)
    avg_turnaround = sum(turnaround_times) / len(turnaround_times)

    print("-" * 75)
    print(f"Average Waiting Time    : {avg_wait:.2f}")
    print(f"Average Turnaround Time : {avg_turnaround:.2f}")

    return avg_wait, avg_turnaround


def display_gantt_chart(tasks):
    print("\nGantt Chart")
    print("-" * 75)

    timeline = 0

    print("0", end="")

    for task in tasks:
        print(f" ---- {task['id']} ---- ", end="")
        timeline += task["burst"]
        print(timeline, end="")

    print("\n")


def display_cloud_analysis(avg_wait, avg_turnaround):
    print("=" * 75)
    print("CloudFlow Analysis")
    print("=" * 75)

    print(f"Average Waiting Time    : {avg_wait:.2f}")
    print(f"Average Turnaround Time : {avg_turnaround:.2f}")

    print("\nInterpretation:")
    print("- FCFS serves cloud requests in arrival order.")
    print("- Large tasks can delay smaller requests.")
    print("- Execution order is predictable and simple.")
    print("- Suitable for basic queue-based cloud systems.")

    print("\nConclusion:")
    print("FCFS is easy to implement and understand.")
    print("However, it does not minimize waiting time.")
    print("More advanced scheduling algorithms such as SJF")
    print("can improve cloud server efficiency.")


def main():
    print_header()

    waiting_times, turnaround_times = calculate_fcfs(TASKS)

    avg_wait, avg_turnaround = display_results(
        TASKS,
        waiting_times,
        turnaround_times
    )

    display_gantt_chart(TASKS)

    display_cloud_analysis(
        avg_wait,
        avg_turnaround
    )

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""CloudFlow - Round Robin Scheduling Implementation."""

TIME_QUANTUM = 3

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
    print("CPU Scheduling Algorithm: Round Robin (RR)")
    print("=" * 75)

    print(f"\nTime Quantum = {TIME_QUANTUM}")

    print("\nIncoming Cloud Tasks:")
    for task in TASKS:
        print(f"{task['id']} -> {task['description']} (Burst Time: {task['burst']})")

    print("\nScheduling Policy:")
    print("Each cloud task receives a fixed CPU time slice.")
    print("No task can monopolize the cloud server.")
    print("-" * 75)


def calculate_round_robin(tasks, quantum):
    n = len(tasks)

    burst_times = [task["burst"] for task in tasks]
    remaining = burst_times[:]

    waiting_times = [0] * n
    turnaround_times = [0] * n

    gantt = []

    current_time = 0

    while True:
        done = True

        for i in range(n):

            if remaining[i] > 0:

                done = False

                if remaining[i] > quantum:

                    gantt.append(
                        (tasks[i]["id"], current_time, current_time + quantum)
                    )

                    current_time += quantum
                    remaining[i] -= quantum

                else:

                    gantt.append(
                        (tasks[i]["id"], current_time, current_time + remaining[i])
                    )

                    current_time += remaining[i]

                    waiting_times[i] = current_time - burst_times[i]

                    remaining[i] = 0

        if done:
            break

    for i in range(n):
        turnaround_times[i] = burst_times[i] + waiting_times[i]

    return waiting_times, turnaround_times, gantt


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

    for task, wait, turnaround in zip(
        tasks,
        waiting_times,
        turnaround_times
    ):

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


def display_gantt_chart(gantt):

    print("\nGantt Chart")
    print("-" * 75)

    for task_id, start, end in gantt:
        print(f"| {task_id} ", end="")

    print("|")

    print("0", end="")

    for _, _, end in gantt:
        print(f"{end:>6}", end="")

    print("\n")


def display_cloud_analysis(avg_wait, avg_turnaround):

    print("=" * 75)
    print("CloudFlow Analysis")
    print("=" * 75)

    print(f"Average Waiting Time    : {avg_wait:.2f}")
    print(f"Average Turnaround Time : {avg_turnaround:.2f}")

    print("\nInterpretation:")
    print("- Every cloud task receives CPU access.")
    print("- No user request is permanently blocked.")
    print("- Improves responsiveness in shared systems.")
    print("- Ideal for multi-user cloud environments.")

    print("\nConclusion:")
    print("Round Robin provides the highest fairness.")
    print("It ensures all cloud users receive service.")
    print("Although waiting time is higher than SJF,")
    print("it is widely used in modern time-sharing systems.")


def main():

    print_header()

    waiting_times, turnaround_times, gantt = calculate_round_robin(
        TASKS,
        TIME_QUANTUM
    )

    avg_wait, avg_turnaround = display_results(
        TASKS,
        waiting_times,
        turnaround_times
    )

    display_gantt_chart(gantt)

    display_cloud_analysis(
        avg_wait,
        avg_turnaround
    )

if __name__ == "__main__":
    main()
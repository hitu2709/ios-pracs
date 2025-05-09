def sjf(prs):
    total_waiting = 0
    total_turnaround = 0
    waiting = 0
    
    # Sort processes based on burst time (second element of tuple)
    prs.sort(key = lambda x: x[1])
    
    # Print the header for the output
    print("Process ID\tBurst Time\tWaiting Time\tTurnaround Time")
    
    # Loop through each process to calculate waiting times, turnaround times and print them
    for p in prs:
        tat = waiting + p[1]  # Turnaround Time = Waiting Time + Burst Time
        print(f"{p[0]}\t\t{p[1]}\t\t{waiting}\t\t{tat}")  # Process ID, Burst Time, Waiting Time, Turnaround Time
        total_waiting += waiting
        total_turnaround += tat
        waiting += p[1]
    
    # Calculate average waiting time and average turnaround time
    avg_waiting = total_waiting / len(prs)
    avg_turnaround = total_turnaround / len(prs)
    
    print('\nAvg Waiting Time:', avg_waiting)
    print('Avg Turnaround Time:', avg_turnaround)

# Example usage:
sjf([(1, 6), (2, 8), (3, 7), (4, 3)])

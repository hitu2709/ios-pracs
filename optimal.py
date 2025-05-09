def optimal(pages, capacity):
    frame = []
    faults = 0
    hits = 0

    for i in range(len(pages)):
        page = pages[i]

        if page in frame:
            hits += 1
            print(f"Page {page}: Hit")
        else:
            faults += 1
            if len(frame) < capacity:
                frame.append(page)
                print(f"Page {page}: Fault")
            else:
                future = []
                for p in frame:
                    if p in pages[i+1:]:
                        future.append(pages[i+1:].index(p))
                    else:
                        future.append(float('inf'))

                index = future.index(max(future))
                frame[index] = page
                print(f"Page {page}: Fault")

    print("\nTotal Page Faults:", faults)
    print("Total Page Hits:", hits)

# Example usage:
pages = [7, 0, 1, 2, 3, 0, 4]
optimal(pages, 3)

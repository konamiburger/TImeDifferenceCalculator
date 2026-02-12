def get_total_seconds(prompt):
    while True:
        time = input(prompt)
        
        try:
            minutes, seconds = time.split(":")
            total_sec = (int(minutes) * 60) + int(seconds)

            return total_sec
        
        except ValueError:
            print("Invalid entry. Please enter a time in MM:SS format.\n")

print("--- Time Difference Calculator ---")
start_total_sec = get_total_seconds("Input start time (MM:SS): ")
end_total_sec = get_total_seconds("Input end time (MM:SS): ")

time_diff = end_total_sec - start_total_sec

print("----------------------------------")
print(f"Total seconds from start to end: {time_diff}")

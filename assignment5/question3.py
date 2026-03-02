"""
Program: Server Activity Summary
Author: Jaylen Neely

This script uses a tuple to get an unmodifiable list of server log entries from a file.
The items from the tuple are read and processed into a dictionary, counting the actions performed by each user.
Before adding to the dictionary, each log entry (tuple item) is split by its "," delimiter, creating an array. The delimeter separates each part of the entry.
"""

def get_user_logs(filename):
    with open(filename, 'r') as f:
        lines = tuple(line.strip() for line in f)
        print(f"Processed {len(lines)} entries.")
        return lines

def get_log_statistics(logs):
    dict = {}
    has_admin_failure = False
    for log in logs:
        split = log.split(',')
        user = split[1]
        if split[3].strip() == 'failed':
            has_admin_failure = True
        actions = dict.get(user, 0)
        dict[user] = actions + 1
    return dict, has_admin_failure

def save_summary(statistics, filename):
    with open(filename, 'w') as f:
        f.write("SERVER ACTIVITY SUMMARY\n")
        f.write(("="*23) + "\n")
        for (user, actions) in statistics.items():
            f.write(f"User: {user:<10} | Actions: {actions}\n")
    print(f"Summary successfully saved to {filename}")

def main():
    server_log_filename = input("Enter the server log filename: ")
    logs = get_user_logs(server_log_filename)
    statistics, has_admin_failure = get_log_statistics(logs)
    if has_admin_failure:
        print("Warning: admin failure(s) detected!")
    save_filename = input("Enter the filename to save the summary: ")
    save_summary(statistics, save_filename)

if __name__ == "__main__":
    main()
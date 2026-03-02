import random

STATUS_NORMAL = "Normal"
STATUS_HIGH = "HIGH USAGE!"

hours = int(input("Enter monitoring duration (in hours): "))

print(f"\nMonitoring duration (hours): {hours}")
print("=== NETWORK BANDWIDTH MONITOR ===\n")
print(f"Starting monitoring for {hours} hours\n")

print("{:^6}{:^20}{:^16}".format("Hour", "Bandwidth Usage %", "Status"))
print("-" * 40)

highest_bandwidth = 0
high_statuses = 0
total_bandwidth = 0

for hour in range(1, hours + 1):
    usage = round(random.uniform(1, 100), 1)
    total_bandwidth += usage

    if usage > highest_bandwidth:
        highest_bandwidth = usage

    if usage > 80:
        status = STATUS_HIGH
        high_statuses += 1
    else:
        status = STATUS_NORMAL

    print("{:^6}{:^20.1f}{:^16}".format(hour, usage, status))

average_bandwidth = round(total_bandwidth / hours, 1)

print("\n")
print("=" * 40)
print("MONITORING SUMMARY")
print("=" * 40)
print(f"Monitoring period: {hours} hours")
print("Highest bandwidth: {:.1f}%".format(highest_bandwidth))
print(f"Hours above 80%: {high_statuses} hours")
print("Average bandwidth: {:.1f}%".format(average_bandwidth))
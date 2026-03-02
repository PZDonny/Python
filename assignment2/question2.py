"""
Program: Disk Usage Report
Author: Jaylen Neely

This program calculates and reports disk usage based on user input in Kilobytes (KB).
It converts the input to Megabytes (MB) and Gigabytes (GB), then compares it.
"""

QUOTA_GB = 50
CONVERSION_FACTOR = 1024

kb_input = float(input("Enter disk usage in Kilobytes (KB): "))

mb_usage = kb_input / CONVERSION_FACTOR
gb_usage = mb_usage / CONVERSION_FACTOR

gb_remaining = QUOTA_GB - gb_usage
percentage_used = (gb_usage / QUOTA_GB) * 100

print("Disk Usage Report for User:")
print("=" * 30)
print(f"Usage in Kilobytes (KB): {int(kb_input)}")
print(f"Usage in Megabytes (MB): {round(mb_usage, 2)}")
print(f"Usage in Gigabytes (GB): {round(gb_usage, 2)}")

print()

print("Quota Analysis:")
print("-" * 20)
print(f"Quota: {QUOTA_GB} GB")
print(f"Used: {round(gb_usage, 2)} GB")
print(f"Remaining: {round(gb_remaining, 2)} GB")
print(f"Percentage used: {round(percentage_used, 1)}%")
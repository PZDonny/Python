import random

STATUS_HEALTHY = "Healthy"
STATUS_WARNING = "WARNING (75%+)"
STATUS_CRITICAL = "CRITICAL (90%+)"

current_storage = float(input("Enter current storage used (TB): "))
capacity_limit = float(input("Enter server capacity limit (TB): "))
expected_growth = float(input("Enter expected monthly growth (%): "))

print("{:^10}{:^13}{:^25}".format("Month", "Storage (TB)", "Status"))
print("-" * 45)

month = 1

while current_storage < capacity_limit:
    market_volatility = random.uniform(-2, 5)
    total_growth = (expected_growth + market_volatility) / 100
    current_storage += current_storage * total_growth
    usage_percent = (current_storage / capacity_limit) * 100

    if usage_percent >= 90:
        status = STATUS_CRITICAL
    elif usage_percent >= 75:
        status = STATUS_WARNING
    else:
        status = STATUS_HEALTHY

    print("{:^10}{:^13.2f}{:^25}".format(month, current_storage, status))

    month += 1

print("\nCRITICAL: Server will reach capacity in", month - 1, "months.")
total_items = 50
number_of_groups = 6

items_per_group = total_items // number_of_groups
leftover_items = total_items % number_of_groups

print("ITEM DISTRIBUTION REPORT")
print("=" * 30)
print(f"Total items: {total_items}")
print(f"Number of groups: {number_of_groups}")
print(f"Items per group: {items_per_group}")
print(f"Leftover items: {leftover_items}")

print("=" * 30)

number = 25

if number % 2 == 0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")


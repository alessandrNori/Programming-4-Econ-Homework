

# Net salary calculator with tax brackets + child tax cuts
# Uses try/except for safe input reading

def read_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number (e.g., 2500 or 2500.50).")

def read_int(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Please enter a non-negative integer.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter an integer (e.g., 0, 1, 2).")

gross = read_float("Enter gross salary: ")
children = read_int("Enter number of children: ")

# 1) Base income tax rate (as a fraction)
if gross < 1000:
    tax_rate = 0.10
elif gross < 2000:
    tax_rate = 0.12
elif gross < 4000:
    tax_rate = 0.14
else:  # gross >= 4000 (covers "more than 4000" and also exactly 4000)
    tax_rate = 0.18

# 2) Child tax cut (percentage points)
# Rules say:
# - if gross < 2000: each child cuts 1% (0.01)
# - if gross > 2000: each child cuts 0.5% (0.005)
# We'll treat gross == 2000 as "more than 2000" doesn't apply; so use the 0.5% rule for >= 2000.
if gross < 2000:
    cut_per_child = 0.01
else:
    cut_per_child = 0.005

tax_rate -= children * cut_per_child

# Don’t allow negative tax rate (you can’t get paid extra by taxes)
if tax_rate < 0:
    tax_rate = 0.0

net = gross * (1 - tax_rate)

print(f"Gross: {gross:.2f}")
print(f"Children: {children}")
print(f"Final tax rate: {tax_rate * 100:.2f}%")
print(f"Net salary: {net:.2f}")

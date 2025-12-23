brackets = [
    # Single
    [(8350, 0.10), (33950, 0.15), (82250, 0.25), (171550, 0.28), (372950, 0.33), (float('inf'), 0.35)],
    # Married filing jointly
    [(16700, 0.10), (67900, 0.15), (137050, 0.25), (208850, 0.28), (372950, 0.33), (float('inf'), 0.35)],
    # Married filing separately
    [(8350, 0.10), (33950, 0.15), (68525, 0.25), (104425, 0.28), (186475, 0.33), (float('inf'), 0.35)],
    # Head of household
    [(11950, 0.10), (45500, 0.15), (117450, 0.25), (190200, 0.28), (372950, 0.33), (float('inf'), 0.35)]
]

# Get user input
status = int(input("Enter filing status (0-3): "))
income = float(input("Enter taxable income: "))

# Compute tax
tax = 0
previous_limit = 0

for limit, rate in brackets[status]:
    if income > limit:
        tax += (limit - previous_limit) * rate
        previous_limit = limit
    else:
        tax += (income - previous_limit) * rate
        break

print(f"Tax is: ${tax:,.2f}")
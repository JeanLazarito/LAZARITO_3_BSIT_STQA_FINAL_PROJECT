# Convert displayed price into a number
def format_price(price):
    return float(price.replace("$", "").strip())

# Calculate subtotal
def calculate_subtotal(prices):
    return sum(prices)

# Calculate final total
def calculate_total(subtotal, tax):
    return round(subtotal + tax, 2)
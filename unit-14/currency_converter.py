
# Nigerian Naira currency converter

# Collect amount from user
naira = float(input("Enter amount in Nigerian Naira (NGN): "))

# Practice exchange rates
usd_rate = 0.00065
gbp_rate = 0.00050

# Convert Naira to other currencies
dollars = naira * usd_rate
pounds = naira * gbp_rate

# Display conversion results
print("\n----- CURRENCY CONVERSION -----")
print(f"Nigerian Naira: NGN {naira:,.2f}")
print(f"US Dollars:     USD {dollars:,.2f}")
print(f"British Pounds: GBP {pounds:,.2f}")


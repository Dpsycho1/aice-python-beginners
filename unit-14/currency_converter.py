# Interactive Nigerian Naira Currency Converter

amount_naira = float(input("Enter amount in Nigerian Naira (NGN): "))

# Illustrative exchange rates
usd_rate = 1450
gbp_rate = 1850

amount_usd = amount_naira / usd_rate
amount_gbp = amount_naira / gbp_rate

print("\nCURRENCY CONVERSION REPORT")
print("=" * 35)
print(f"Amount in Naira:       ₦{amount_naira:,.2f}")
print(f"Equivalent in Dollars: ${amount_usd:,.2f}")
print(f"Equivalent in Pounds:  £{amount_gbp:,.2f}")
print("=" * 35)
print("Note: Exchange rates are illustrative.")


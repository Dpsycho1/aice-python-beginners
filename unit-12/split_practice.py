countries="Nigeria,Ghana,Kenya,Rwanda,Togo"

date="26/12/2026"

country_list=countries.split(",")
date_parts=date.split("/")

print("African Countries:")
print(country_list)

print("First country:", country_list[0])
print("Second country:", country_list[1])
print("Third country:", country_list[2])
print("Fourth country:", country_list[3])
print("Fifth country:", country_list[4])

print("-----------------")

print("Original date:", date)
print("Day:", date_parts[0])
print("Month:", date_parts[1])
print("Year:", date_parts[2])


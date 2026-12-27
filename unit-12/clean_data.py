messy_name="  kEFAS aYUBA   "
messy_country= "  nIGERIA  "
print("Orignal name:", repr(messy_name))
print("Original country:", repr(messy_country))

clean_name=messy_name.strip().title()
clean_country=messy_country.strip().title().lower()

print("Cleaned name:", clean_name)
print("Cleaned country:", clean country)

phone="0903-648-2952"
clean_phone=phone.replace("-","")

print("Original phone:", phone)
print("Cleaned phone:", clean_phone)

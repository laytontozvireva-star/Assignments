currency = input("enter currency (RAND,USD,POUND): ").upper()
amount=float(input("enter the amount : "))


usd_rate=20
rand_rate=0.80
pound_rate=19

if currency == "USD":
    zwg = amount * usd_rate
    print(f'ZWG = {zwg}')

elif currency == "RAND":
    zwg = amount * rand_rate
    print(f"ZWG = {zwg}")

elif currency == "POUND":
    zwg = amount * pound_rate
    print(f"ZWG = {zwg}")

else:
    print("Please Enter the right currency")


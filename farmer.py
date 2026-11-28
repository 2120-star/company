def calculate_farmer_payment(litres, price_per_litres,type):
    if litres <= 0 or price_per_litres < 0 or type != "cow":
        return None

    total_payment = litres * price_per_litres
    return total_payment    

def main():

    name =input("Enter Farmer's name : ")
    type = input("Enter types of milk : ")
    litres = float(input("Enter the quantity of milk supplied in litres : " ))
    price_per_litres = float(input("Enter the price per litre : " ))

    total_payment = calculate_farmer_payment(litres, price_per_litres,type)

    if __name__ == "__main__":
        main()
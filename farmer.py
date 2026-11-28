def calculate_farmer_payment(litres, price_per_litres):
    if litres <= 0 or price_per_litres < 0:
        return None

    total_payment = litres * price_per_litres
    return total_payment

def main():

    name =input("Enter Farmer's name : ")
    quntitiy = float(input("Enter the quantity of milk supplied in litres : " ,litres, "litres"))
    price = float(input("Enter the price per litre ", price_per_litres ))

    if __name__ == "__main__":
        main()
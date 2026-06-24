def main():
    amount = 0

    while amount < 50:
        
        print (f"Amount Due: {50 - amount}")
        coin = int(input("Insert Coin: "))
        
        if coin in (5,10,25):
            amount = amount + coin
        
        # Resetting coin
        coin = 0
    
    change = amount - 50
    print(f"Change Owed: {change}")

main()
def main():
    n = int(input())
    coins = list(map(int, input().split(" ")))
    coins.sort(reverse=True)
    total_coins = sum(coins)
    
    counts = 0
    current_coin = 0
    for coin in coins:
        if current_coin <= total_coins - current_coin:
            current_coin += coin
            counts += 1
        else:
            break
    print(counts)

if __name__ == "__main__":
    main()





def main():
    k, n, w = map(int, input().split(" "))

    summation = w * (w + 1) // 2
    required = k * summation

    borrow = required - n if required - n > 0 else 0

    print(borrow)

if __name__== "__main__":
    main()

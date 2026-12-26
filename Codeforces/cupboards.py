def main():
    n = int(input())
    seconds = 0

    open_l, open_r = 0, 0
    for _ in range(n):
        l, r = map(int, input().split(" "))
        open_l += l
        open_r += r
    second = min(n - open_l, open_l) + min(n - open_r, open_r)
    print(second)

if __name__ == "__main__":
    main()

def main():
    n = int(input())
    scores = list(map(int, input().split(" ")))

    counts = 0
    lowest = highest = scores[0]

    for i in range(1, len(scores)):
        current = scores[i]

        if current > highest:
            counts += 1
            highest = current

        if current < lowest:
            counts += 1
            lowest = current
    print(counts)

if __name__ == "__main__":
    main()


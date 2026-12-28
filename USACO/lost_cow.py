import math

def found_cow(direction, pos, cow, current_distance):
    return (direction == 1 and pos <= cow and pos + current_distance >= cow) or \
            (direction == -1 and cow <= pos and pos - current_distance <= cow)

def main():
    read = open("lostcow.in")
    x, y = list(map(int, read.readline().split(" ")))
    
    distance = 0
    direction = 1
    current_distance = 1
    position, cow = x, y
    while True:
        if found_cow(direction, position, cow, current_distance):
            distance += abs(cow - position)
            with open("lostcow.out","w") as f:
                print(int(distance), file=f)
            break
        else:
            distance += current_distance * 2
            current_distance *= 2
            direction *= -1

if __name__ == "__main__":
    main()


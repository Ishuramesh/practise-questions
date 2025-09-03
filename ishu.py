from collections import Counter

if __name__ == "__main__":
    X = int(input())                          # number of shoes
    shoe_sizes = list(map(int, input().split()))
    N = int(input())                          # number of customers

    inventory = Counter(shoe_sizes)           # count of each shoe size
    earnings = 0

    for _ in range(N):
        size, price = map(int, input().split())
        if inventory[size] > 0:               # if shoe is available
            earnings += price
            inventory[size] -= 1              # sell 1 shoe of that size

    print(earnings)

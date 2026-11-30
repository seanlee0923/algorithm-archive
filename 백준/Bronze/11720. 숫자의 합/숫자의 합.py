import sys

input = sys.stdin.readline

def main():
    n = int(input().strip())
    nList = list(input().strip())
    total = 0
    for val in nList:
        total += int(val)
    print(total)

if __name__ == "__main__":
    main()
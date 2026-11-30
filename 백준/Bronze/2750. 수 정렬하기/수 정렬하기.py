import sys

input = sys.stdin.readline
# 버블
def main():
    count = int(input())
    nList = [0]*count
    for i in range(count):
        nList[i] = int(input())

    for i in range(count-1):
        for j in range(count-1-i):
            if nList[j] > nList[j+1]: 
                tmp = nList[j+1]
                nList[j+1] = nList[j]
                nList[j] = tmp

    for val in nList:
        print(val)

if __name__ == "__main__":
    main()
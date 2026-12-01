import sys

input = sys.stdin.readline
# 삽입 
def main():
    n = int(input())
    arr = list(map(int,input().split()))
    # 0번 인덱스는 정렬되어있음 
    for i in  range(1, n):
        insert_idx = i
        insert_val = arr[i]

        for j in range(i-1, -1, -1):
            if arr[j]<=arr[i]:
                insert_idx = j+1
                break
        else:
            insert_idx = 0

        # 넣기 전에 주소 오른쪽에 있는 애들은 하나씩 오른쪽으로 쉬프트
        for j in range(i, insert_idx, -1):
            arr[j] = arr[j-1]

        # 이제 인덱스 비었으니까 거기다가 넣기
        arr[insert_idx] = insert_val
    total = 0
    total_sum = 0
    # 정렬된거 순서대로 더하기
    for val in (arr):
        total = total + val
        total_sum += total
    print( total_sum)


if __name__ == "__main__":
    main()
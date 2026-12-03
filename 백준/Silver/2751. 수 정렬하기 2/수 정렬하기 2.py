import sys
input = sys.stdin.readline

n = int(input())

arr = [int(input()) for _ in range(n)]

# 병합 정렬
def merge_sort(arr, st, ed):
    if ed - st <= 0 :
        return
    m = int((st + ed) // 2)
    merge_sort(arr, st, m)
    merge_sort(arr, m+1, ed)
    # 임시 배열 만들어서
    tmp = []
    # 왼쪽에서 쓸 포인터
    idx1 = st
    # 오른쪽에ㅓㅅ 쓸 포인터
    idx2 = m+1
    for _ in range (st, ed + 1):
        # 왼쪽이 중간 넘어가면
        if idx1 > m:
            # 오른쪽꺼를 넣고
            tmp.append(arr[idx2])
            # 오른쪽 인덱스도 올림
            idx2 += 1
        elif idx2 > ed:
            tmp.append(arr[idx1])
            idx1 +=1
        elif arr[idx1] <= arr[idx2]:
            tmp.append(arr[idx1])
            idx1 +=1
        elif arr[idx2] <= arr[idx1]:
            tmp.append(arr[idx2])
            idx2+=1
    for i in range(len(tmp)):
        arr[st+i] = tmp[i]

merge_sort(arr, 0, len(arr)-1)

for v in (arr):
    print(v)
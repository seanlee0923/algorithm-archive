import sys
input = sys.stdin.readline


def main() :
    
    l = input().split()
    n = int(l[0])
    k = int(l[1])

    # 이거가 체 역할 
    del_arr=[False]*(n+1)
    # k랑 비교할 숫자
    del_cnt = 0
    # 2부터 i 증가
    for i in range(2, n+1):
        # 만약 이미 지워져있으면 다음 루프
        if del_arr[i]:
            continue
        j = i 
        # i 의 배수들을 지우기
        while j < n+1:
            if not del_arr[j] :
                del_arr[j] = True
                del_cnt +=1

            if del_cnt == k:
                print(j)
                return
            j += i

main()
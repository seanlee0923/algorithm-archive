import sys

input = sys.stdin.readline
# 선택 
def main():
    input_list = list(input().strip()) 

    for i in range(len(input_list)):
        max = i

        for j in range(i+1,len(input_list)):
            if input_list[max] < input_list[j]: 
                max = j
        
        tmp = input_list[i]
        input_list[i] = input_list[max]
        input_list[max] = tmp

    print(*input_list,sep="")
            
if __name__ == "__main__":
    main()
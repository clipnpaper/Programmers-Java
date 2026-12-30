def solution(n):
    answer = 0

    k = 1
    while (2*n >= (k + 1) * k):
        result = (n / k) - (k -1) / 2
        if (int)(result) == result:
            answer += 1
        k += 1

    return answer

if __name__ == "__main__":
    print(solution(15))


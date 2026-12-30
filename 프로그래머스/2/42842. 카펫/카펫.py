def solution(brown, yellow):
    answer = []
    n = 1
    while n <= 2500:
        m = brown // 2 + 2 - n
        rect = (n - 2) * (m - 2)
        if rect == yellow:
            answer = [m, n]
            return answer
        n += 1
    

if __name__ == "__main__":
    print(solution(24, 24))
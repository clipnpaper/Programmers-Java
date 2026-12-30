from collections import deque

def solution(n: str):
    answer = -1
    top = -1
    stack = deque()
    for char in n:
        if len(stack) != 0:
            poll = stack[-1]
            if char == poll:
                stack.pop()
                continue
        stack.append(char)
    return 1 if len(stack) == 0 else 0

if __name__ == "__main__":
    print(solution("cdcd"))
def solution(s):
    min_num = 1001
    if len(s) == 1:
        return 1
    for i in range(1, len(s) // 2 + 1):
    # 길이가 1일때 1 길이로 배열 만들기
        start = 0
        arr = []
        while start < len(s):
            window_str = s[start : start+i]
            arr.append(window_str)
            start += i

        # 압축해보자.
        # part1 은 앞에 있는 문자, part2 은 뒤에 온 문자. 이 둘을 비교한다.
        # part1 == part2처럼, 비교연산자를 통해 연속인지 아닌지 판별한다.
        part1 = arr[0]
        count = 1
        result = ""
        for index in range(1, len(arr)):
            part2 = arr[index]
            # 연속으로 나와서, 압축이 가능하다면
            if part1 == part2:
                # 카운트로 넘어가서, 압축했다고 넘어가기.
                count += 1
            # 연속이 아니라서, 압축이 불가능하다면
            else:
                # 그동안의 저장한 압축 붙이기
                # 한개 연속이라면, 그냥 나열
                if count == 1:
                    result += part1
                # 그 이상 개수 연속이라면, 개수를 결과값에 추가하며 나열
                else:
                    result += str(count)
                    result += part1
                # 카운트 다시 세기 (초기화 1)
                count = 1
            part1 = part2

        if count == 1:
            result += part1
        # 그 이상 개수 연속이라면, 개수를 결과값에 추가하며 나열
        else:
            result += str(count)
            result += part1
        # 카운트 다시 세기 (초기화 1)
        min_num = min(len(result), min_num)

    return min_num

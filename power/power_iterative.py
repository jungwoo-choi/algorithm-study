def power_iterative(base, exp): #base는 밑, exp는 지수
    result = 1 #1은 특정 수랑 곱하면 그 특정 수를 출력하기 때문에 result를 1로 초기화 

    while exp > 0: #지수는 0보다 커야한다.
        if exp % 2 == 1: #지수가 홀수이면 밑 하나가 남는다.  
            result *= base #남는 밑 하나를 결과에 곱해둔다.
        base *= base # 지수가 짝수라면 밑을 제곱한다.
        exp //= 2 #제곱을 했다->지수의 절반을 사용했다->지수를 절반으로 줄인다.
    return result #누적한 결과를 반환한다.
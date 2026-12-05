def knapsack(weights, benefits, W):
    n = len(weights) - 1 #예를 들어 weights=[0,3,4,1,2]에서 0은 실제 물건이 아니라 번호를 맞추기 위한거다. 0번쨰 칸은 사용하지 않으므로 1을 빼면 실제 물건 개수가 나온다.

    B = [[0] * (W + 1) for _ in range(n + 1)] #물건본호 0부터 n까지, 용량을 0부터 W까지 표를 만든다.

    for i in range(1, n + 1):
        for w in range(W + 1):
            if weights[i] <= w: #i번쨰 물건이 현재 용량 w에 들어갈 수 있다면
                if benefits[i] + B[i - 1][w - weights[i]] > B[i - 1][w]: #i번쨰 물건을 넣었을때의 benefit이 i번쨰 물건을 넣지 않았을떄 보다 크다면
                    B[i][w] = benefits[i] + B[i - 1][w - weights[i]] #i번째 물건을 넣는다.
                else:
                    B[i][w] = B[i - 1][w] #i번쨰 물건의 용량이 현재 용량 w에 들어갈 수 있지만, i번쨰 물건을 넣지 않았을때의 benefit이 더 크다면 i번쨰 물건을 넣지 않는다.
            else:
                B[i][w] = B[i - 1][w] #i번쨰 물건이 현재 용량 w에 들어갈 수 없다면 i번쨰 물건을 넣지 않는다.

    return B[n][W] #배낭에 담을 수 있는 최대 가치는 B[n][W]에 저장되어 있다. n번쨰 물건까지 고려했을때, 용량 W에 담을 수 있는 최대 가치이다.

# 0번 칸은 사용하지 않음
weights = [0, 2, 3, 4, 5]   # 각 물건의 무게
benefits = [0, 3, 4, 5, 6]  # 각 물건의 가치
W = 5                       # 배낭의 최대 허용 무게

result = knapsack(weights, benefits, W)

print("배낭에 담을 수 있는 최대 가치:", result)
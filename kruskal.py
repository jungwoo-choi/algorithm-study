class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)] #처음에는 모든 정점이 자기자신을 부모로 한다.

    def find(self, x):
        while x != self.parent[x]:
            x = self.parent[x] #루트에 도달할떄까지 부모를 따라간다.
        return x

    def union(self, x, y):
        root_x = self.find(x) #x 정점의 부모를 찾는다.
        root_y = self.find(y) #y 정점의 부모를 찾는다.

        if root_x != root_y: #만약 x와 y의 부모가 다르다는 것은 같은 집합이 아니라는 뜻이다.
            self.parent[root_y] = root_x #같은 집합으로 만들기 위해 y의 부모를 x의 부모로 바꾼다.


def kruskal(n, edges):
    ds = DisjointSet(n)
    mst = [] #선택한 간선들을 저장할 리스트를 만든다.
    total_cost = 0 #초기 cost는 0으로 초기화

    sorted_edges = sorted(edges, key=lambda edge: edge[2]) #각 간선들을 (u, v, weight)형태로 저장하고 edge[2]를 기준으로 오름차순으로 정렬한다.u랑 v는 간선 끝에 있는 정점이다.

    for u, v, weight in sorted_edges: #오름차순으로 정렬된 간선들을 하나씩 확인한다.
        if ds.find(u) != ds.find(v): #만약 u와 v의 부모가 다르다면 같은 집합이 아니라는 뜻이니까
            mst.append((u, v, weight)) #mst에 추가한다.
            total_cost += weight #mst에 추가한 간선의 weight를 total_cost에 더한다.
            ds.union(u, v) #u와 v를 같은 집합으로 만들기 위해 union을 한다.

    return mst, total_cost

# 정점 번호: A=0, B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8
names = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]

n = len(names)  # 정점 개수: 9개

# 각 간선: (한쪽 정점, 다른 쪽 정점, 비용)
edges = [
    (0, 1, 35),    # A-B
    (0, 4, 247),   # A-E
    (1, 2, 126),   # B-C
    (1, 5, 150),   # B-F
    (2, 3, 117),   # C-D
    (2, 5, 162),   # C-F
    (2, 6, 220),   # C-G
    (4, 5, 82),    # E-F
    (4, 7, 98),    # E-H
    (5, 7, 120),   # F-H
    (5, 6, 154),   # F-G
    (6, 8, 106)    # G-I
]

# Kruskal 실행
mst, total_cost = kruskal(n, edges)

# 결과 출력
print("선택한 간선:")
for u, v, weight in mst:
    print(f"{names[u]} - {names[v]}: {weight}")

print("선택한 간선 개수:", len(mst))
print("최소 총비용:", total_cost)
# 또는 1로 구성된 두 이진 수열 a1 , a2 , ···, an 과   b1, b2, ···, bm에 대해, 
# 이 수열의 XOR 2차원배열 Fa,b 는 n X m 크기의 배열로, Fa,b  [i][j] =ai ⊕bj 로 정의된다. 
# 여기서 ⊕는 bitwise XOR 연산자로, 0 ⊕ 0 = 0, 0 ⊕ 1 = 1, 1 ⊕ 0 = 1, 1 ⊕ 1 = 0이다.

# 0 또는 1로 구성된 n X m 크기의 2차원 배열 T가 주어질 때, 이 배열이 어떤 이진 수열의 XOR 2차원 배열인지를 판단하는 프로그램을 작성하라.


# [입력]
# 첫 번째 줄에 테스트 케이스의 수 T가 주어진다.
# 각 테스트 케이스의 첫 번째 줄에는 배열의 크기를 나타내는 두 자연수 n과 m (1≤n, m≤5)이 공백 하나를 사이로 두고 주어진다. 
# 다음 n개 줄에는 길이가 m인 0 또는 1로만 구성된 문자열이 주어지는데, 이 중 i번째 줄의 j번째 글자는  T[i][j]이다.


# [출력]
# 각 테스트 케이스마다, T가 어떤 이진 수열의 XOR 2차원 배열이라면 
# (즉, 어떤 이진 수열 a1 , a2 , ···, an과   b1, b2, ···, bm에 대해 T=Fa,b  라면) ‘yes’를, 그렇지 않다면 ‘no’를 출력한다.

import sys
sys.stdin = open('/Users/tjddbsj/Desktop/github/algorithm/algorithm/SWEA/D3/15868/1_sample_input.txt', 'r')

input = sys.stdin.readline

test_case_count = int(input())
answers = []

for case_number in range(1, test_case_count + 1):
	n, m = map(int, input().split())
	grid = [input().strip() for _ in range(n)]

	possible = True
	for row in range(1, n):
		row_difference = int(grid[row][0]) ^ int(grid[0][0])
		for column in range(1, m):
			difference = int(grid[row][column]) ^ int(grid[0][column])
			if difference != row_difference:
				possible = False
				break
		if not possible:
			break

	answers.append(f"#{case_number} {'yes' if possible else 'no'}")

print("\n".join(answers))


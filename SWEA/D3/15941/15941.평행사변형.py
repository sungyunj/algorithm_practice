# 정수 N이 주어질 때, 모든 변의 길이가 N인 가장 넓은 평행사변형의 넓이를 출력하라. 
# 이 넓이는 정수임이 보장된다.
 

# [입력]
# 첫 번째 줄에 테스트 케이스의 수 TC가 주어진다. 
# 이후 TC개의 테스트 케이스가 새 줄로 구분되어 주어진다. 
# 각 테스트 케이스는 다음과 같이 구성되었다.

# 첫 번째 줄에 정수 N이 주어진다. (1<=N<=100)
 

# [출력]
# 각 테스트 케이스 마다 한 줄씩 문제의 정답을 출력하라.


import sys
sys.stdin = open("/Users/tjddbsj/Desktop/github/algorithm/algorithm/SWEA/D3/15941/1_input_sample.txt","r")  

input = sys.stdin.readline

TC = int(input())

for case in range(1, TC + 1):
	N = int(input())
	print(f"#{case} {N * N}")
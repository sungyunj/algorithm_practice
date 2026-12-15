# 문자열 S에 대해, f(S)를 S를 무한히 반복해서 얻은 문자열이라고 정의하자. 
# 예를 들어 f(“abcd”) = “abcdabcdabcdabcd…” 이다.


# S≠T이라도 f(S)=f(T) 일 수 있다. 예를 들어 S = “ababab”, T = “abab”라면 f(S)와 f(T) 모두 “ababababababab…”이다.
# 두 개의 문자열 S와 T가 주어질 때, f(S)=f(T)인지의 여부를 구하는 프로그램을 작성하라.


# [입력]
# 첫 번째 줄에 테스트 케이스의 수 T가 주어진다.
# 각 테스트 케이스는 한 개의 줄로 이루어지며, 각 줄에는 두 개의 문자열 S와 T가 공백 하나를 사이로 두고 주어진다. S와 T는 알파벳 소문자(a-z)로만 구성되어 있으며, 1글자 이상 50글자 이하이다.
 

# [출력]
# 각 테스트 케이스마다, f(S)=f(T)라면 ‘yes’를, f(S)≠f(T)라면 ‘no’를 출력한다.

import sys
import math
sys.stdin = open('/Users/tjddbsj/Desktop/github/algorithm/algorithm/SWEA/D3/15758/1_sample_input.txt', 'r')

input = sys.stdin.readline

T = int(input())

for tc in range(1, T + 1):
    S, T = input().split()

    L = math.lcm(len(S), len(T))
    repeated_S = S * (L // len(S))
    repeated_T = T * (L // len(T))

    result = "yes" if repeated_S == repeated_T else "no"
    print(f"#{tc} {result}")
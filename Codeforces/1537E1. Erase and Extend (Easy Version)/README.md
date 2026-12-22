# [Codeforces 1600] Erase and Extend (Easy Version) - 1537E1

[문제 링크](https://codeforces.com/problemset/problem/1537/E1)

## 성능 요약

메모리: - KB, 시간: - ms

## 분류

`binary search`, `brute force`, `dp`, `greedy`, `hashing`, `implementation`, `string suffix structures`, `strings`, `two pointers`

## 제출 일자

2026년 8월 28일 10:29:29

## 문제 설명

This is the easy version of the problem. The only difference is the constraints on $n$ and $k$. You can make hacks only if all versions of the problem are solved. You have a string $s$, and you can do two types of operations on it:     Delete the last character of the string.   Duplicate the string: $s:=s+s$, where $+$ denotes concatenation.  You can use each operation any number of times (possibly none). Your task is to find the lexicographically smallest string of length exactly $k$ that can be obtained by doing these operations on string $s$. A string $a$ is lexicographically smaller than a string $b$ if and only if one of the following holds:    $a$ is a prefix of $b$, but $a\ne b$;   In the first position where $a$ and $b$ differ, the string $a$ has a letter that appears earlier in the alphabet than the corresponding letter in $b$.

## 입력

The first line contains two integers $n$, $k$ ($1 \leq n, k \leq 5000$) — the length of the original string $s$ and the length of the desired string. The second line contains the string $s$, consisting of $n$ lowercase English letters.

## 출력

Print the lexicographically smallest string of length $k$ that can be obtained by doing the operations on string $s$.

## 코드 리뷰

- 효율성: 보통
- 시간복잡도: O(N * K)
- 공간복잡도: O(N + K)
- 더 나은 알고리즘: 접두사 길이를 하나씩 모두 만들어 비교할 필요 없이 O(N) 그리디로 최적 접두사 길이 p를 구할 수 있습니다. p = 1로 시작해 i = 1..n-1을 보면서 s[i]와 s[i % p]를 비교합니다. s[i]가 더 크면 반복을 멈추고, 더 작으면 p = i + 1로 갱신하며, 같으면 계속 진행합니다. 마지막에 s[:p]를 반복해 길이 k로 자르면 됩니다. 이 방법은 O(N + K)이고 E2(n, k 최대 5*10^5)도 통과합니다. Z-함수나 해싱으로 두 후보를 O(1)에 비교하는 방법도 있습니다.

### 잘한 점

- 결과 문자열이 s의 어떤 접두사를 반복해 k글자로 자른 것이라는 핵심 관찰을 정확히 활용했습니다.
- 초기값을 전체 문자열의 반복으로 두고 루프를 1..n-1로 돌려 접두사 길이 n까지 중복이나 누락 없이 처리했습니다.
- 파이썬 내장 문자열 곱셈, 슬라이싱, min 비교를 써서 구현이 간결하고 E1 제한에서 충분히 빠릅니다.
- sys.stdin.readline과 rstrip으로 입력을 안전하게 처리했습니다.

### 개선할 점

- O(N*K) 브루트포스라서 n, k가 5*10^5인 E2 버전에는 쓸 수 없습니다. O(N) 그리디나 Z-함수로 개선하는 것이 좋습니다.
- 모든 접두사마다 길이 약 k의 문자열을 새로 만들어 불필요한 메모리 할당과 비교 비용이 큽니다. 인덱스 비교(s[i] 대 s[i % p])만으로 최적 접두사 길이를 정할 수 있습니다.
- length 변수를 루프 안팎에서 다른 의미로 재사용하고, 반복 생성 코드가 초기화와 루프에 중복되어 있습니다. 헬퍼 함수로 묶으면 가독성이 좋아집니다.

### 상세 피드백

접두사를 하나 고정하고 길이 k가 될 때까지 반복한 문자열을 모든 접두사 길이에 대해 만들어 사전순 최솟값을 고르는 브루트포스입니다. 이 문제에서 만들 수 있는 결과는 s의 어떤 접두사를 반복해 k글자로 자른 문자열뿐입니다(삭제 후 복제만 가능하기 때문). 따라서 접근 자체가 올바릅니다. 초기 answer를 길이 n 전체 접두사의 반복으로 두고 루프는 1부터 n-1까지만 돌기 때문에, 모든 접두사가 빠짐없이 검사됩니다. 예제 2(abcd, k=5)에서는 접두사 'a'가 'aaaaa'를 만들어 최솟값이 되고, 예제 1에서는 전체 문자열 반복이 'dbcadbca...' 같은 후보보다 작아 기대 출력과 일치합니다. 시간은 접두사마다 길이 약 k의 문자열 생성과 비교가 O(K)이므로 전체 O(N*K)입니다. 파이썬의 문자열 곱셈과 비교는 C 레벨에서 수행되어 N, K ≤ 5000인 E1에서는 충분히 빠릅니다. 다만 같은 알고리즘은 E2 제한에서는 시간 초과가 납니다. 변수명 length, front, mul 등은 직관적이지만, length를 재사용하며 의미가 바뀌는 점과 반복 생성 로직이 중복된 점은 아쉽습니다. 이를 함수로 분리하면 가독성이 좋아집니다.

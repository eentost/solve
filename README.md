# Erdős 723 R2.H1: 작은 차수의 소수 거듭제곱 분류

[Left to Solve의 R2.H1](https://lefttosolve.com/p/Erdos723.erdos_723.variants.leq_11.R2.H1)에 대한 풀이 기록입니다. **에르되시 723번 전체의 해결이 아닙니다.** 차수가 11 이하인 경우를 다루는 감축 R2의 산술 보조정리입니다. 6차·10차 사영평면의 부존재는 각각 별개의 보조정리에 해당하며 이 저장소에서 증명하지 않습니다. 이 자료는 신규 발견이나 Left to Solve의 공식 채택을 주장하지 않습니다.

## 정확한 명제

자연수 n에 대해 1 < n ≤ 11이면, n은 소수의 양의 정수 거듭제곱이거나 n = 6이거나 n = 10이다.

## 풀이

1. n이 자연수이므로 가능한 값은 2, 3, 4, 5, 6, 7, 8, 9, 10, 11뿐이다.
2. 2, 3, 5, 7, 11은 소수이고 지수 1을 취할 수 있다.
3. 4 = 2², 8 = 2³, 9 = 3²는 소수의 거듭제곱이다.
4. 남은 두 수 6과 10은 명제의 두 예외다. 실제로 6 = 2 × 3, 10 = 2 × 5로 각각 서로 다른 소인수를 가지므로 어느 쪽도 소수의 거듭제곱이 아니다.
5. 모든 가능한 값을 덮었으므로 명제가 성립한다. □

| n | 근거 |
|---:|:---|
| 2 | 2¹ |
| 3 | 3¹ |
| 4 | 2² |
| 5 | 5¹ |
| 6 | 예외: 2 × 3 |
| 7 | 7¹ |
| 8 | 2³ |
| 9 | 3² |
| 10 | 예외: 2 × 5 |
| 11 | 11¹ |

## 검증과 재현

| 확인 항목 | 상태 |
|---|---|
| 정수 범위 2–11의 완전성 | PASS |
| 소수 밑과 양의 지수로 제시한 8개 표현 | PASS |
| 예외 2개의 소인수분해 | PASS |
| 누락·잘못된 밑·잘못된 예외의 음성 대조 | 3건 모두 올바르게 거부 |
| Lean 커널 검사 및 공리 감사 | 미실행 별도 단계 |
| Left to Solve 공식 제출 | 하지 않음 |

`python3 verify.py`로 유한 산술 검사를 재현할 수 있습니다(Python 3.9 이상, 외부 라이브러리 없음). [실행 결과](verification.txt)는 Lean 컴파일 결과가 아닙니다.

[Lean 초안](Erdos723.erdos_723.variants.leq_11.R2.H1.lean)은 플랫폼의 정확한 R2.H1 선언을 목표로 삼습니다. `interval_cases`로 범위를 분기하고, `isPrimePow_nat_iff`의 소수·지수 증인을 각 분기에 제공합니다. 6과 10에서는 해당 논리합 분기를 선택합니다.

정식 검증은 호환되는 [공식 프로젝트](https://github.com/lefttosolve2/open-math-agents)의 Lean/Mathlib 환경과 해당 감축 모듈이 필요합니다. 파일을 그 프로젝트의 `proofs/` 아래에 배치한 뒤 다음 명령으로 검사할 수 있습니다. 이 명령은 여기서 실행하지 않았습니다.

```sh
lake env lean proofs/Erdos723.erdos_723.variants.leq_11.R2.H1.lean
```

단순 컴파일과 사이트의 공리 감사·채택 판정은 별개입니다. 보호 가능한 개인정보나 토큰은 이 자료의 일부가 아닙니다.

## 참고

- [R2.H1 원문, 제출 형식 및 상위 감축](https://lefttosolve.com/p/Erdos723.erdos_723.variants.leq_11.R2.H1)
- [에르되시 문제 723 원문](https://www.erdosproblems.com/723)
- [Mathlib: IsPrimePow](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/IsPrimePow.html)

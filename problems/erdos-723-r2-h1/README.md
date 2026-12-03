[← 풀이 모아보기](../../README.md) · [다음 단계 R2.H2](../erdos-723-r2-h2/)

# Erdős 723 R2.H1: 작은 차수의 소수 거듭제곱 분류

![2부터 11까지에서 소수 거듭제곱 8개는 파란색, 예외 6과 10은 주황색](powers.svg)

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
| R2.H1과 동일한 명제의 Lean 커널·공리 검사 | **PASS, Lean 4.33.1** |
| Left to Solve 공식 제출 | 하지 않음 |

`python3 verify.py`로 유한 산술 검사를 재현할 수 있습니다(Python 3.9 이상, 외부 라이브러리 없음). 이 문제 폴더에서 실행합니다. [실행 결과](verification.txt)는 Lean 컴파일 결과가 아닙니다.

[상위 감축용 Lean 파일](Erdos723.erdos_723.variants.leq_11.R2.H1.lean)은 플랫폼의 정확한 R2.H1 선언을 목표로 삼습니다. `interval_cases`로 범위를 분기하고, `isPrimePow_nat_iff`의 소수·지수 증인을 각 분기에 제공합니다. 6과 10에서는 해당 논리합 분기를 선택합니다.

## Lean 검증 재현

[커널 검사 파일](kernel-check.lean)은 원본 감축에서 R2.H1 명제를 그대로 독립 파일에 옮기고, 같은 증명 본문을 적용한 것입니다. Formal Conjectures가 고정한 **Lean 4.33.1 / Mathlib v4.33.1** 환경에서 실행했습니다. [실제 출력](kernel-output.txt)을 보면 `#print axioms`는 `propext`, `Classical.choice`, `Quot.sound`만 보고합니다. `sorryAx`는 없습니다. 11의 증인을 잘못된 2¹로 바꾼 대조 파일은 Lean이 [타입 불일치로 거부했습니다](kernel-negative-control.txt). 이 결과는 독립 파일의 커널 검사이며, 원본 감축 전체를 직접 불러오는 제출형 검증 및 사이트 공식 채택과 다릅니다.

재현 환경: [Formal Conjectures 9097e2f](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53), Mathlib 커밋 `0df444a360eaa60ab8c11dca51a86af692955474`. 해당 프로젝트 폴더에서 의존성 캐시와 커널을 사용할 수 있도록 설정한 뒤 실행합니다.

```sh
lake exe cache get
lake env lean --threads=2 /path/to/solve/problems/erdos-723-r2-h1/kernel-check.lean
```

## 참고

- [R2.H1 원문, 제출 형식 및 상위 감축](https://lefttosolve.com/p/Erdos723.erdos_723.variants.leq_11.R2.H1)
- [에르되시 문제 723 원문](https://www.erdosproblems.com/723)
- [Mathlib: IsPrimePow](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/IsPrimePow.html)

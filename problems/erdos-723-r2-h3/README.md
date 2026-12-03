[← 풀이 모아보기](../../README.md) · [앞 단계 R2.H2](../erdos-723-r2-h2/)

# 에르되시 723번 R2.H3: 10차 사영평면과 계산 증명

**알려진 결론:** 10차 사영평면은 존재하지 않습니다. Lam·Thiel·Swiercz의 [1989년 계산 증명](https://doi.org/10.4153/CJM-1989-049-4)과 Bright 등의 [후속 SAT 검증](https://arxiv.org/abs/2012.04715)에 근거합니다. 이번에 직접 실행한 범위는 **무게 15의 공개 CNF·증명 파일 한 쌍과 무게 19의 첫 단계 A1**입니다. 10차 부존재를 독자적으로 완전히 재검증한 것은 아닙니다.

![가상 10차 평면에서 나오는 세 경우 중 무게 15의 공개 인증서는 통과, 무게 16은 미실행, 원시 19는 A1만 통과했다](certificates.svg)

## 문헌의 증명은 어떻게 닫히나

1. **가정:** 10차 사영평면이 있다면 111개의 점과 111개의 직선이 있고, 한 직선에는 11개의 점이 있습니다. 입사행렬에서 각 행은 직선 하나에 속하는 점을 나타내는 0/1 벡터입니다.
2. **세 경우로 좁힌다:** 입사행렬의 행을 2를 법으로 더해 이진 선형 코드를 만듭니다. 벡터에서 1의 개수를 무게라 합니다. [Bright 등의 논문](https://arxiv.org/pdf/2012.04715)에서 사용하는 Carter의 정리에 따르면, 가상 평면의 코드에는 무게 15, 무게 16, 또는 **원시 무게 19** 코드워드 중 하나가 있어야 합니다. 마지막 것은 논문의 별도 구조 조건을 만족하는 경우이며, 단순히 1이 19개인 모든 벡터와 같지 않습니다.
3. **세 가지를 모두 배제한다:** 문헌은 각 조건을 만족하는 입사행렬이 완성될 수 있는지를 계산으로 검사합니다. 무게 19의 경우 A1(6×19 초기 블록) → A2(이를 확장한 블록) → 완전한 입사행렬 완성 가능성의 순서입니다. 중간 A1 유형을 전부 찾는 것만으로는 10차 부존재가 나오지 않습니다. 마지막까지 세 갈래가 전부 배제되면 처음의 존재 가정과 모순입니다. □

**11차 이하가 어떻게 결론으로 이어지는가:** [R2.H1](../erdos-723-r2-h1/)은 2부터 11까지 소수 거듭제곱이 아닌 후보를 6과 10으로 좁힙니다. [R2.H2](../erdos-723-r2-h2/)는 6차를 배제합니다. 이미 출판된 10차 부존재를 사용하면 11차 이하의 사영평면은 모두 소수 거듭제곱 차수를 갖습니다. 이 결론은 **기존 문헌을 사용한 수학적 결론**이며, 723번 원문 전체의 새 증명은 아닙니다.

## 실제 재검증 결과

| 항목 | 이번에 실행한 내용 | 결과와 한계 |
|---|---|---|
| 무게 15 | 공개 `w15-51.blocking.cnf`와 `w15-51.proof`를 DRAT-trim으로 검사 | [VERIFIED](weight15-drat.log). 대칭 제거 제약을 포함한 **배포 CNF**의 모순을 확인했습니다. 모든 제약이 원 문제에서 타당한지 이 검사기가 직접 증명하는 것은 아닙니다. |
| 무게 16 | 공개 전체 인증서 미실행 | [배포처](https://uwaterloo.ca/mathcheck/download/projective-plane-proofs) 기준 **326.2 GiB**. |
| 원시 무게 19: A1 | 공개 CNF와 인증서를 DRAT-trim으로 검증. 별도 코드로 대칭 대응과 차단 절을 대조 | [VERIFIED](a1-drat.log). 대표 66개가 행·열 치환으로 서로 같지 않음을 확인했으며, 나머지 3,300개가 대표 집합에 속함을 명시적 순열로 확인했습니다. |
| 원시 무게 19: A2·최종 완성 배제 | 이번에는 미실행 | 배포처는 전체 마지막 검색 인증서를 **110 TiB**로 기록하며 한 번에 다운로드할 수 없다고 명시합니다. A1 성공만으로 대신할 수 없습니다. |
| 음성 대조 | 같은 A1 CNF를 빈 인증서와 함께 입력 | [NOT VERIFIED](a1-negative.log). 입력이 존재한다는 이유만으로 검사를 통과하지는 않습니다. |
| Lean 결합 | [AssembleLeq11.lean](AssembleLeq11.lean)을 Lean 4.33.1로 실행, 공리 검사 | [PASS](lean.log). H1을 실제로 증명하고, **H2와 H3를 명시적 가정으로** 받아 차수 ≤11의 결론을 도출합니다. Lean에서 H3를 증명한 것은 아닙니다. |

A1의 [독립 대조 코드](audit_a1.py)는 원본 CNF의 절이 그대로 남고, 추가된 3,366개 차단 절이 목록과 정확히 일치함을 확인합니다. 기록된 각 대표의 행 6개는 가능한 순열 720개를 모두 검토하고 열들을 정렬해 비교했습니다. 이 검사는 원 문제를 CNF로 번역하는 전체 수학적 논증을 형식 검증한 것이 아니라 **제공된 A1 CNF와 그 후보 목록**에 대한 검사입니다. [실제 출력](a1-audit.log)

## 재현 방법

- [Waterloo 자료 페이지](https://uwaterloo.ca/mathcheck/download/projective-plane-proofs)의 대칭 제거 버전 무게 15 ZIP을 `weight15.zip`으로, [Zenodo 4310317](https://zenodo.org/records/4310317)의 `w19-a1.7z`를 같은 입력 폴더로 받습니다. 각각 `weight15/`, `a1/` 폴더에 압축을 풉니다. 이 저장소에는 대용량 원본 대신 [입력 SHA-256](REPLAY-INPUTS.sha256)을 제공합니다.
- 검사기는 [공개 DRAT-trim](https://github.com/marijnheule/drat-trim)의 커밋 `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`에서 빌드했습니다. 컴파일: `gcc -D_GNU_SOURCE -std=gnu99 -O2 drat-trim.c -o drat-trim`.
- 입력 폴더에서 아래 명령을 실행합니다. 툴 출력의 `s VERIFIED`가 두 파일 쌍의 검증 근거입니다.

```sh
sha256sum -c /path/to/solve/problems/erdos-723-r2-h3/REPLAY-INPUTS.sha256
/path/to/drat-trim a1/a1.check.cnf a1/a1.proof
/path/to/drat-trim weight15/w15-51.blocking.cnf weight15/w15-51.proof
python3 /path/to/solve/problems/erdos-723-r2-h3/audit_a1.py a1
```

Lean 재현은 [Formal Conjectures 9097e2f](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53)의 Lean/Mathlib 4.33.1 환경에서 `lake env lean --threads=2 /path/to/solve/problems/erdos-723-r2-h3/AssembleLeq11.lean`을 실행합니다.

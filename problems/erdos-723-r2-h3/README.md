[← 풀이 모아보기](../../README.md) · [앞 단계 R2.H2](../erdos-723-r2-h2/)

# 에르되시 723번 R2.H3: 10차 사영평면과 계산 증명

**알려진 결론:** 10차 사영평면은 존재하지 않습니다. Lam·Thiel·Swiercz의 [1989년 계산 증명](https://doi.org/10.4153/CJM-1989-049-4)과 Bright 등의 [후속 SAT 검증](https://arxiv.org/abs/2012.04715)에 근거합니다. 이번에 직접 실행한 범위는 **무게 15의 공개 인증서, 무게 16의 4번 CNF, 원시 무게 19의 A1과 A2**(A2 모순 인증서 66/66, 대칭·차단 절 66/66)입니다. 10차 부존재를 독자적으로 완전히 재검증한 것은 아닙니다.

![가상 10차 평면에서 나오는 세 경우 중 무게 15의 공개 인증서는 통과, 무게 16의 4번 CNF는 새 인증서 검증, 원시 19는 A1 및 A2 66/66 인증서 통과. 최종 완성 배제 미실행](certificates.svg)

## 문헌의 증명은 어떻게 닫히나

1. **가정:** 10차 사영평면이 있다면 111개의 점과 111개의 직선이 있고, 한 직선에는 11개의 점이 있습니다. 입사행렬에서 각 행은 직선 하나에 속하는 점을 나타내는 0/1 벡터입니다.
2. **세 경우로 좁힌다:** 입사행렬의 행을 2를 법으로 더해 이진 선형 코드를 만듭니다. 벡터에서 1의 개수를 무게라 합니다. [Bright 등의 논문](https://arxiv.org/pdf/2012.04715)에서 사용하는 Carter의 정리에 따르면, 가상 평면의 코드에는 무게 15, 무게 16, 또는 **원시 무게 19** 코드워드 중 하나가 있어야 합니다. 마지막 것은 논문의 별도 구조 조건을 만족하는 경우이며, 단순히 1이 19개인 모든 벡터와 같지 않습니다.
3. **세 가지를 모두 배제한다:** 문헌은 각 조건을 만족하는 입사행렬이 완성될 수 있는지를 계산으로 검사합니다. 무게 19의 경우 A1(6×19 초기 블록) → A2(이를 확장한 블록) → 완전한 입사행렬 완성 가능성의 순서입니다. 중간 A1 유형을 전부 찾는 것만으로는 10차 부존재가 나오지 않습니다. 마지막까지 세 갈래가 전부 배제되면 처음의 존재 가정과 모순입니다. □

**11차 이하가 어떻게 결론으로 이어지는가:** [R2.H1](../erdos-723-r2-h1/)은 2부터 11까지 소수 거듭제곱이 아닌 후보를 6과 10으로 좁힙니다. [R2.H2](../erdos-723-r2-h2/)는 6차를 배제합니다. 이미 출판된 10차 부존재를 사용하면 11차 이하의 사영평면은 모두 소수 거듭제곱 차수를 갖습니다. 이 결론은 **기존 문헌을 사용한 수학적 결론**이며, 723번 원문 전체의 새 증명은 아닙니다.

## 실제 재검증 결과

| 항목 | 이번에 실행한 내용 | 결과와 한계 |
|---|---|---|
| 무게 15 | 공개 `w15-51.blocking.cnf`와 `w15-51.proof`를 DRAT-trim으로 검사 | [VERIFIED](weight15-drat.log). 대칭 제거 제약을 포함한 **배포 CNF**의 모순을 확인했습니다. 모든 제약이 원 문제에서 타당한지 이 검사기가 직접 증명하는 것은 아닙니다. |
| 무게 16 | 10개 시작 유형 중 **4번(scales)** 공식 CNF에 대해 새 LRAT 인증서를 생성하고 CakeML 검사기로 확인 | [VERIFIED UNSAT](w16-case4.log). 배포된 기존 DRAT 파일의 재검증은 성공하지 않았습니다. 나머지 9개 유형은 미실행입니다. |
| 원시 무게 19: A1 | 공개 CNF와 인증서를 DRAT-trim으로 검증. 별도 코드로 대칭 대응과 차단 절을 대조 | [VERIFIED](a1-drat.log). 대표 66개가 행·열 치환으로 서로 같지 않음을 확인했으며, 나머지 3,300개가 대표 집합에 속함을 명시적 순열로 확인했습니다. |
| 원시 무게 19: A2 | 배포 CNF·DRAT 쌍 **66/66** 통과(65개는 DRAT-trim, 6번은 GRATgen). 66개 유형 모두 기록된 행·열 순열, 원본 CNF 보존, 추가 차단 절을 독립 검사 | [사례별 결과](a2-replay.tsv). 파일에서 완성 후보 기록 650,370개와 차단 절 2,679,882개를 대조했습니다. 완성 후보가 0개인 15개 유형은 두 번째 검사기도 통과했습니다. 6번은 처음 DRAT-trim 실행에서 시간 초과였으나 같은 입력을 [GRATgen으로 검증](a2-case6-grat.log)했습니다. |
| 원시 무게 19: A2 이후 최종 완성 배제 | 미실행 | 배포처 기준 전체 마지막 검색 인증서 **110 TiB**. A2 후보 열거는 완전한 입사행렬의 부존재 증명이 아닙니다. |
| 음성 대조 | 같은 A1 CNF를 빈 인증서와 함께 입력 | [NOT VERIFIED](a1-negative.log). 입력이 존재한다는 이유만으로 검사를 통과하지는 않습니다. |
| Lean 결합 | [AssembleLeq11.lean](AssembleLeq11.lean)을 Lean 4.33.1로 실행, 공리 검사 | [PASS](lean.log). H1을 실제로 증명하고, **H2와 H3를 명시적 가정으로** 받아 차수 ≤11의 결론을 도출합니다. Lean에서 H3를 증명한 것은 아닙니다. |

A1의 [독립 대조 코드](audit_a1.py)는 원본 CNF의 절이 그대로 남고, 추가된 3,366개 차단 절이 목록과 정확히 일치함을 확인합니다. 기록된 각 대표의 행 6개는 가능한 순열 720개를 모두 검토하고 열들을 정렬해 비교했습니다. 이 검사는 원 문제를 CNF로 번역하는 전체 수학적 논증을 형식 검증한 것이 아니라 **제공된 A1 CNF와 그 후보 목록**에 대한 검사입니다. [실제 출력](a1-audit.log)

### 무게 16의 4번: 같은 식에 새 증명을 만들었다

[Carter의 10개 시작 유형](https://uwaterloo.ca/mathcheck/w16) 중 4번(scales)만 다룹니다. [IJCAI 논문](https://ijcai.org/Proceedings/2020/0203.pdf)은 이 유형을 대칭 제거 제약이 들어간 SAT 식으로 바꿉니다. 배포된 `4.lex.cnf`에는 변수 **11,159개**, 절 **193,298개**가 있습니다.

- **기존 인증서:** [Zenodo 3767062의 `4.7z`](https://zenodo.org/records/3767062)에서 함께 배포된 DRAT 파일은 해시를 확인했지만, 사용한 DRAT-trim의 정방향·역방향 검사 및 별도 GRATgen 시도에서 통과하지 않았습니다. 이 차이의 원인은 아직 확인하지 않았으며, 배포 논문이나 결론이 틀렸다는 뜻은 아닙니다.
- **새 인증서:** CNF를 수정하지 않고 [CaDiCaL 2.1.3](https://github.com/arminbiere/cadical/tree/f13d74439a5b5c963ac5b02d05ce93a8098018b8)으로 다시 풀어 LRAT 인증서를 생성했습니다. 별도 [CakeML `cake_lpr` 검사기](https://github.com/tanyongkiam/cake_lpr/tree/033aad53d1733bd4b8ca41cf6f1b5fb5d84f8de2)가 같은 CNF와 새 인증서에 대해 `s VERIFIED UNSAT`를 출력했습니다.
- **재현:** `4.7z`에서 `4.lex.cnf`를 추출한 뒤 아래 스크립트를 실행합니다. 새 LRAT는 약 980 MB라 저장소에 올리지 않았습니다. [입력과 인증서 해시](W16-CASE4.sha256) · [실행 로그](w16-case4.log).

```sh
bash replay_w16_case4.sh /path/to/4.lex.cnf /path/to/cadical /path/to/cake_lpr ./case4-result
```

이 결과는 **4번 배포 SAT 식의 모순**만 확인하며, SAT 변환의 정당성이나 나머지 9개 유형을 새로 증명한 것이 아닙니다.

### A2 검증이 말해 주는 것

A2는 A1의 앞 6개 행 뒤에 37개의 행을 붙여 만드는 43×19 부분 입사행렬입니다. 완성 후보는 앞 6개 행에 각각 1이 5개, 뒤 37개 행에는 각각 1이 3개여서 합계 141개입니다. 이 단계에 남은 후보가 곧 111×111 사영평면이라는 뜻은 아닙니다.

검증은 두 부분입니다. 첫째, 각 A1 유형의 A2 CNF에 후보를 제외하는 절을 더하고, 더 찾아낼 해가 없다는 DRAT 인증서를 검사합니다. 둘째, 원본 CNF의 모든 절이 그대로 남아 있는지, 추가 절이 기록된 완성 후보 또는 이미 기록한 후보와 행·열 교환으로 같은 부분·완성 후보에 정확히 대응하는지 검사합니다. 부분 후보의 경우에는 [논문 4.2절과 부록 정리 1](https://arxiv.org/pdf/2012.04715)의 대칭 제거 논증을 사용합니다. 주어진 순열은 실제로 전단사인지 검사한 다음 적용했습니다. 제외된 부분·완성 후보 2,029,512개의 대응과 추가 차단 절 2,679,882개를 검사했습니다. 기록된 완성 후보의 유형별 개수는 논문 부록과 66개 모두 일치했습니다.

예를 들어 4번은 추가 차단 절이 0개라 원본 CNF 자체의 모순이 확인됩니다. 14번에는 차단 절이 1개 있습니다. 이 절이 제외하는 부분 후보를 주어진 행·열 순열로 옮기면 이미 기록된 부분 후보와 정확히 같습니다. 두 유형 모두 완성 후보는 0개지만, 그 결론에 이르는 검사는 다릅니다.

A2 기록 수는 검증한 파일의 레코드 수입니다. 기록된 완성 후보가 서로 비동형임을 보이기 위한 A1 대칭군 전수 비교는 이번에 별도로 실행하지 않았습니다. CNF가 사영평면에서 올바르게 유도된다는 논증도 Lean으로 검증한 것은 아닙니다.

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

### A2 재현

1. [Zenodo 4310317](https://zenodo.org/records/4310317)에서 `w19-a2.7z`를 받습니다. 공개 MD5는 `a899fc2acbeb3cddfe052837bbebe0d5`입니다. [이 실행의 SHA-256](A2-INPUTS.sha256)으로도 대조합니다. 압축 파일은 707,433,343바이트, 압축 해제 항목의 합계는 9,115,660,968바이트입니다.
2. 압축을 푼 폴더에서 `sha256sum -c /path/to/solve/problems/erdos-723-r2-h3/A2-DRAT-FILES.sha256`을 실행하면 [재검증을 통과한 입력 쌍](A2-DRAT-FILES.sha256)과 대조합니다.
3. `bash /path/to/solve/problems/erdos-723-r2-h3/replay_a2.sh /path/to/extracted-a2 /path/to/drat-trim ./a2-results 4 14`는 4번과 14번을 재현합니다. 사례 번호를 생략하면 1–66을 순차 검사합니다. DRAT 검사기는 위의 고정 버전을 사용합니다. 6번은 아래의 별도 재현 경로에서 통과했습니다.

별도 검사기 [CakeML `cake_lpr` 033aad5](https://github.com/tanyongkiam/cake_lpr/commit/033aad53d1733bd4b8ca41cf6f1b5fb5d84f8de2)로 완성 후보가 0개인 15개 유형의 **배포 CNF 모순**을 한 번 더 확인했습니다. `drat-trim <check.cnf> <proof> -L <case.lrat>`로 변환하고, `cake_lpr <check.cnf> <case.lrat> --CML_HEAP_SIZE=512 --CML_STACK_SIZE=512`로 검사했습니다. stdout의 `s VERIFIED UNSAT`와 비어 있는 stderr를 모두 요구했습니다. [변환 LRAT 해시](A2-LRAT-FILES.sha256) · [두 번째 검사기 및 음성 대조 출력](a2-controls.log)

#### A2 6번 재현: GRATgen

처음 DRAT-trim 실행은 시간 제한에 도달했습니다. 공개 CNF와 인증서를 바꾸지 않고 [GRATgen d2ff883](https://github.com/curtisbright/gratgen/tree/d2ff883b0c480176af53216dfce958424721d373)으로 확인한 결과, 종료 코드 0과 `s VERIFIED`를 얻었습니다. 4개 스레드에서 약 22분 12초가 걸렸으며, 검사에 사용한 추가 절은 모두 단위 전파로 정당화됐습니다(RUP 1,751,498개, RAT 0개). [검사 출력·입력 해시·음성 대조](a2-case6-grat.log)

```sh
bash replay_a2_case6.sh /path/to/extracted-a2 /path/to/gratgen ./a2-case6.log
```

이 실행에서는 Boost 의존성 대신 [화면 진행 표시만 비활성화하는 호환 헤더](grat-progress-compat.hpp)를 `<include-dir>/boost/progress.hpp`에 두고 `g++ -O3 -DNDEBUG -std=c++11 -pthread -I<include-dir> -o gratgen gratgen.cpp`로 빌드했습니다. 소스의 검사 로직은 변경하지 않았습니다. 별도의 Isabelle/HOL 기반 GRATchk 검증을 거친 것은 아닙니다. 이로써 **A2 중간 후보 열거의 공개 모순 인증서 66개**를 모두 직접 확인했으며, A2 이후 완전한 입사행렬이 될 수 없는지를 확인하는 마지막 단계는 별개입니다.

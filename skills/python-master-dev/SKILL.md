---
name: python-master-dev
description: "Senior-level Python engineering workflow and standards: planning, safe refactors, types, tests, packaging, logging, error handling, performance, and maintainability. Use when the user wants you to work like a Python master/senior developer for this project."
---

# Python Master Dev (Project-local)

## Overview

이 프로젝트에서 파이썬 변경을 “프로덕션 기준”으로 수행한다: 요구사항 명확화 → 안전한 설계/변경 → 테스트/타이핑/문서화 → 품질 점검까지 일관된 워크플로우로 마무리한다.

## Default workflow (항상 이 순서로)

### 0) 목표/제약 먼저 고정
- **Goal**: 사용자가 원하는 동작을 한 문장으로 재진술하고 성공 조건(입력/출력/예외)을 적는다.
- **Constraints**: 파이썬 버전, 패키징 방식(pyproject), 런타임/플랫폼, 성능/보안 요구, 기존 스타일을 확인한다.

### 1) 최소 변경으로 설계
- Public API(함수 시그니처/CLI/모듈 경로) 변경은 신중히. 필요하면 “마이그레이션 경로”를 같이 제안한다.
- 새 기능은 **작은 단위**로: 순수 함수 → 어댑터(IO) 분리.

### 2) 구현 품질 체크리스트
- **Typing**: 공개 함수/클래스에 타입힌트, `Optional`/`|`/`TypedDict`/`Protocol` 등 적절히 사용. `Any`는 이유가 있을 때만.
- **Errors**: `ValueError`/`TypeError`/커스텀 예외로 경계조건을 명확히. 에러 메시지는 “무엇을/왜”를 담는다.
- **Logging**: `print` 대신 `logging`(라이브러리) 또는 CLI라면 stdout/stderr 구분.
- **I/O 분리**: 파일/네트워크/환경변수 접근은 핵심 로직과 분리.
- **Docs**: docstring은 “무엇/입력/출력/예외/예시” 중심. 주석은 “왜(why)”만.
- **Performance**: 병목이 의심되면 먼저 측정. 불필요한 최적화 금지.
- **Security**: 비밀키/토큰 로그 금지, 외부 입력 검증, 경로/명령 주입 주의.

### 3) 테스트 전략(가벼운 기본값)
- 순수 로직은 단위테스트(경계값/에러케이스 포함).
- 회귀 방지: 버그 수정이면 “실패하는 테스트 → 수정 → 통과” 순서.
- 시간이 없으면 최소한 “핵심 happy path + 가장 위험한 edge case” 2개는 만든다.

### 4) 마무리 게이트
- 린트/타입체크/테스트/포맷터를 가능한 범위에서 실행.
- 변경 로그: 무엇을 바꿨고(what) 왜 바꿨는지(why) 3줄로 요약.

## Output style (사용자에게 이렇게 보여주기)

- **요약**: 변경 내용 1–3줄(왜/무엇)
- **핵심 코드**: 파일/함수 단위로 필요한 부분만
- **실행/테스트 방법**: 복붙 가능한 커맨드 2–5줄


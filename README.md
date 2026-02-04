## 폴더 구조

- `agent/`: 실제 파이썬 코드(패키지)
  - `console.py`: 콘솔에 출력하는 예제 로직
  - `__main__.py`: `python -m agent` 실행 진입점
- `main.py`: 가장 단순한 실행 진입점 (`python main.py`)
- `.venv/`: 가상환경(커밋하지 않음)

## 실행 방법

### 1) 의존성 설치

가상환경이 없다면:

```bash
uv venv
source .venv/bin/activate
```

의존성 설치/동기화:

```bash
uv sync
```

### 2) 실행

루트 스크립트로 실행:

```bash
python main.py
```

모듈 실행로도 가능:

```bash
python -m agent
```


# Playwright Automation Test Suite

Playwright + Pytest를 사용한 웹 애플리케이션 자동화 테스트 프로젝트

## 프로젝트 구조

```
Automation_Playwright/
├── pages/                  # Page Object Model (POM) 클래스
│   ├── __init__.py
│   ├── base_page.py       # 기본 페이지 클래스
│   ├── login_page.py      # 로그인 페이지
│   ├── gnb_page.py        # GNB (Global Navigation Bar)
│   └── overview_page.py   # Overview 페이지
│
├── tests/                  # 테스트 스크립트
│   ├── __init__.py
│   └── Regression.py      # Regression 테스트 스위트
│
├── utils/                  # 유틸리티 클래스
│   ├── __init__.py
│   ├── config_reader.py   # 설정 파일 읽기
│   └── api_helper.py      # API 호출 헬퍼
│
├── config.yaml            # 테스트 설정 파일
├── conftest.py           # Pytest fixtures
├── pytest.ini            # Pytest 설정
├── requirements.txt      # Python 의존성
└── TestCase.xlsx         # 테스트 케이스 정의서
```

## 설치

### 1. Python 패키지 설치

```bash
pip install -r requirements.txt
```

### 2. Playwright 브라우저 설치

```bash
playwright install chromium
```

## 설정

### config.yaml 파일 수정

테스트 실행 전에 `config.yaml` 파일에서 로그인 정보를 설정하세요:

```yaml
user:
  ID: "your-email@example.com"
  PWD: "your-password"

environment: "prod"  # dev 또는 prod
company: "Your Company"
test_menu: "analytics"
```

## 테스트 실행

### 전체 Regression 테스트 실행

```bash
pytest tests/Regression.py -v
```

### 특정 테스트만 실행

```bash
# 로그인 테스트만 실행
pytest tests/Regression.py::TestRegression::test_io_01_01_sign_in -v

# GNB 메뉴 테스트만 실행
pytest tests/Regression.py::TestRegression::test_io_01_02_gnb_menus_visible -v
```

### HTML 리포트 생성

```bash
pytest tests/Regression.py --html=report.html --self-contained-html
```

### 병렬 실행 (속도 향상)

```bash
pytest tests/Regression.py -n auto
```

## 테스트 케이스 목록

| Test ID    | Description                          | Type          |
|------------|--------------------------------------|---------------|
| IO-01-01   | Sign-In 로그인 테스트                | Functionality |
| IO-01-02   | GNB 메뉴 노출 확인                   | Functionality |
| IO-01-03   | Overview 메뉴 이동 확인              | Functionality |
| IO-01-04   | Notification 아이콘 클릭             | Functionality |
| IO-01-05   | User Guide 클릭 이동                 | Functionality |
| IO-01-06   | Organization & User 메뉴 이동        | Functionality |
| IO-01-07   | Cloud & Billing 메뉴 이동            | Functionality |
| IO-01-08   | Security & Access 메뉴 이동          | Functionality |
| IO-01-09   | Cloud 아이콘 팝업 확인               | Functionality |
| IO-01-10   | Current Spend 데이터 정합성 (API)    | Consistency   |
| IO-01-11   | Current Spend 차트 데이터 정합성     | Functionality |
| IO-01-12   | Current Spend More 버튼 동작         | Functionality |

## 주요 기능

### Page Object Model (POM) 구조
- 테스트 코드와 페이지 로직을 분리하여 유지보수성 향상
- 재사용 가능한 페이지 컴포넌트

### Pytest Fixtures
- `conftest.py`에서 공통 설정 관리
- 자동 로그인 fixture 제공 (`logged_in_page`)

### API 검증
- UI 테스트와 API 응답 비교
- 데이터 정합성 확인

### 설정 관리
- YAML 기반 설정 파일
- 환경별 설정 분리 가능

## 문제 해결

### Playwright 브라우저가 설치되지 않은 경우
```bash
playwright install
```

### 인코딩 오류 발생 시
```bash
# Windows에서 환경 변수 설정
set PYTHONIOENCODING=utf-8
```

## 기여

테스트 케이스 추가 시:
1. `TestCase.xlsx`에 테스트 케이스 정의 추가
2. 필요한 Page Object 메서드 추가
3. `tests/Regression.py`에 테스트 함수 추가

## 라이선스

MIT License

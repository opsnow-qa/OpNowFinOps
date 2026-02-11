"""
Pytest Configuration
pytest의 fixtures와 설정을 정의하는 파일
"""
import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from utils.config_reader import ConfigReader
from utils.api_helper import APIHelper
from pages.login_page import LoginPage
from pages.gnb_page import GNBPage
from pages.overview_page import OverviewPage


@pytest.fixture(scope="session")
def config():
    """
    설정 파일 읽기 (세션당 1회)

    Returns:
        ConfigReader 객체
    """
    return ConfigReader()


@pytest.fixture(scope="session")
def playwright_instance():
    """
    Playwright 인스턴스 생성 (세션당 1회)

    Yields:
        Playwright 객체
    """
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance):
    """
    브라우저 실행 (세션당 1회)

    Args:
        playwright_instance: Playwright 객체

    Yields:
        Browser 객체
    """
    browser = playwright_instance.chromium.launch(
        headless=False,  # 헤드리스 모드 비활성화 (디버깅용)
        slow_mo=100  # 동작을 천천히 (밀리초)
    )
    yield browser
    browser.close()


@pytest.fixture(scope="session")
def context(browser):
    """
    브라우저 컨텍스트 생성 (세션당 1회 - 모든 테스트가 공유)

    Args:
        browser: Browser 객체

    Yields:
        BrowserContext 객체
    """
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        locale="ko-KR"
    )
    yield context
    context.close()


@pytest.fixture(scope="session")
def page(context):
    """
    새 페이지 생성 (세션당 1회 - 모든 테스트가 공유)

    Args:
        context: BrowserContext 객체

    Yields:
        Page 객체
    """
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture(scope="session")
def login_page(page, config):
    """
    로그인 페이지 객체 생성

    Args:
        page: Page 객체
        config: ConfigReader 객체

    Returns:
        LoginPage 객체
    """
    return LoginPage(page, config)


@pytest.fixture(scope="session")
def gnb_page(page):
    """
    GNB 페이지 객체 생성

    Args:
        page: Page 객체

    Returns:
        GNBPage 객체
    """
    return GNBPage(page)


@pytest.fixture(scope="session")
def overview_page(page):
    """
    Overview 페이지 객체 생성

    Args:
        page: Page 객체

    Returns:
        OverviewPage 객체
    """
    return OverviewPage(page)


@pytest.fixture(scope="session")
def api_helper(config):
    """
    API Helper 객체 생성

    Args:
        config: ConfigReader 객체

    Returns:
        APIHelper 객체
    """
    return APIHelper(config.get_api_base_url())


@pytest.fixture(scope="session")
def logged_in_page(page, login_page):
    """
    로그인된 페이지 (세션당 1회만 로그인 수행)

    Args:
        page: Page 객체
        login_page: LoginPage 객체

    Returns:
        로그인 완료된 Page 객체
    """
    # 첫 번째 테스트에서만 로그인 수행
    login_page.login()
    return page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """테스트 실패 시 스크린샷 캡처 및 IO-04 후 팝업 닫기"""
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        # 테스트 실패 시 스크린샷 캡처
        if "page" in item.funcargs:
            page = item.funcargs["page"]
            try:
                screenshot_path = f"screenshots/{item.name}_failure.png"
                page.screenshot(path=screenshot_path)
                print(f"\n스크린샷 저장됨: {screenshot_path}")

                # 현재 URL 출력
                print(f"현재 URL: {page.url}")

                # 페이지 HTML 일부 출력
                html = page.content()
                print(f"페이지 HTML 길이: {len(html)} characters")
            except Exception as e:
                print(f"스크린샷 캡처 실패: {e}")

    # IO-04 테스트 성공 후 팝업 닫기
    if rep.when == "call" and rep.passed and item.name == "test_io_01_04_notification_icon_click":
        if "page" in item.funcargs:
            page = item.funcargs["page"]
            try:
                print("\n[Hook] IO-04 완료 후 팝업 닫기 시도...")
                for _ in range(3):
                    page.keyboard.press("Escape")
                    page.wait_for_timeout(500)
                print("[Hook] 팝업 닫기 완료")
            except Exception as e:
                print(f"[Hook] 팝업 닫기 실패: {e}")

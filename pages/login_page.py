"""
Login Page Object
로그인 페이지 관련 기능
"""
from playwright.sync_api import Page
from pages.base_page import BasePage
from utils.config_reader import ConfigReader


class LoginPage(BasePage):
    """로그인 페이지 클래스"""

    # Locators
    SIGN_IN_BUTTON = "text=Sign In"
    EMAIL_INPUT = "input[name='username']"
    PASSWORD_INPUT = "input[name='password']"
    LOGIN_SUBMIT_BUTTON = "button:has-text('Sign In')"

    def __init__(self, page: Page, config: ConfigReader):
        """
        Args:
            page: Playwright Page 객체
            config: ConfigReader 객체
        """
        super().__init__(page)
        self.config = config

    def goto_login_page(self) -> None:
        """로그인 페이지로 이동"""
        base_url = self.config.get_base_url()
        self.navigate(base_url)
        self.wait_for_load_state("networkidle")

    def click_sign_in_button(self) -> None:
        """우측 상단 Sign In 버튼 클릭"""
        self.click(self.SIGN_IN_BUTTON)

    def enter_email(self, email: str) -> None:
        """
        이메일 입력

        Args:
            email: 입력할 이메일
        """
        self.fill(self.EMAIL_INPUT, email)

    def enter_password(self, password: str) -> None:
        """
        비밀번호 입력

        Args:
            password: 입력할 비밀번호
        """
        self.fill(self.PASSWORD_INPUT, password)

    def click_login_submit(self) -> None:
        """로그인 버튼 클릭"""
        self.click(self.LOGIN_SUBMIT_BUTTON)

    def login(self, email: str = None, password: str = None) -> None:
        """
        로그인 수행 (전체 플로우)

        Args:
            email: 이메일 (기본값: config.yaml의 값)
            password: 비밀번호 (기본값: config.yaml의 값)
        """
        # 이미 로그인되어 있는지 확인 (URL이 /v2/를 포함하면 로그인된 상태)
        current_url = self.get_current_url()
        if "/v2/" in current_url:
            print(f"이미 로그인되어 있습니다. 현재 URL: {current_url}")
            return

        # 기본값 설정
        if email is None:
            email = self.config.get_user_id()
        if password is None:
            password = self.config.get_user_password()

        # 로그인 페이지로 이동
        self.goto_login_page()

        # 로그인 폼이 나타날 때까지 대기 (추가 시간 대기)
        self.page.wait_for_timeout(3000)  # 3초 대기
        self.wait_for_selector(self.EMAIL_INPUT, timeout=30000)

        # 이메일, 비밀번호 입력
        self.enter_email(email)
        self.enter_password(password)

        # 로그인 버튼 클릭
        self.click_login_submit()

        # 로그인 완료 대기 (메인 페이지 로드)
        self.page.wait_for_url("**/v2/**", timeout=60000)
        self.wait_for_load_state("domcontentloaded")
        self.wait_for_load_state("networkidle")

        # 페이지가 완전히 렌더링될 때까지 추가 대기
        self.page.wait_for_timeout(8000)  # 8초 대기
        print(f"로그인 완료. 현재 URL: {self.get_current_url()}")

    def verify_login_success(self) -> None:
        """로그인 성공 확인"""
        # URL이 v2를 포함하는지 확인 (로그인 성공 후 메인 페이지)
        current_url = self.get_current_url()
        assert "/v2/" in current_url, f"Expected URL to contain '/v2/', but got {current_url}"

    def verify_login_api_response(self, api_helper) -> None:
        """
        로그인 API 응답 확인

        Args:
            api_helper: APIHelper 객체
        """
        # 쿠키를 API Helper에 업데이트
        api_helper.update_cookies_from_context(self.page.context)

        # API 호출
        response = api_helper.get("/platform/v2/users/current-logged-in")

        # 응답 코드가 200인지 확인
        assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}"

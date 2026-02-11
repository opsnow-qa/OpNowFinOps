"""
Base Page Object
모든 페이지 객체가 상속받는 기본 클래스
"""
from playwright.sync_api import Page, expect
from typing import Optional


class BasePage:
    """기본 페이지 클래스"""

    def __init__(self, page: Page):
        """
        Args:
            page: Playwright Page 객체
        """
        self.page = page

    def navigate(self, url: str) -> None:
        """
        URL로 이동

        Args:
            url: 이동할 URL
        """
        self.page.goto(url)

    def click(self, selector: str) -> None:
        """
        요소 클릭

        Args:
            selector: CSS 셀렉터
        """
        self.page.click(selector)

    def fill(self, selector: str, text: str) -> None:
        """
        입력 필드에 텍스트 입력

        Args:
            selector: CSS 셀렉터
            text: 입력할 텍스트
        """
        self.page.fill(selector, text)

    def get_text(self, selector: str) -> str:
        """
        요소의 텍스트 가져오기

        Args:
            selector: CSS 셀렉터

        Returns:
            요소의 텍스트
        """
        return self.page.text_content(selector)

    def is_visible(self, selector: str) -> bool:
        """
        요소가 보이는지 확인

        Args:
            selector: CSS 셀렉터

        Returns:
            요소가 보이면 True, 아니면 False
        """
        return self.page.is_visible(selector)

    def wait_for_selector(self, selector: str, timeout: int = 30000) -> None:
        """
        셀렉터가 나타날 때까지 대기

        Args:
            selector: CSS 셀렉터
            timeout: 대기 시간 (밀리초)
        """
        self.page.wait_for_selector(selector, timeout=timeout)

    def wait_for_url(self, url: str, timeout: int = 30000) -> None:
        """
        특정 URL로 이동할 때까지 대기

        Args:
            url: 대기할 URL
            timeout: 대기 시간 (밀리초)
        """
        self.page.wait_for_url(url, timeout=timeout)

    def get_current_url(self) -> str:
        """
        현재 URL 반환

        Returns:
            현재 페이지 URL
        """
        return self.page.url

    def assert_text_visible(self, text: str) -> None:
        """
        텍스트가 페이지에 보이는지 확인

        Args:
            text: 확인할 텍스트
        """
        expect(self.page.get_by_text(text)).to_be_visible()

    def assert_url_contains(self, url_part: str) -> None:
        """
        URL에 특정 문자열이 포함되어 있는지 확인

        Args:
            url_part: 확인할 URL 부분
        """
        import re
        expect(self.page).to_have_url(re.compile(f".*{re.escape(url_part)}.*"))

    def assert_url_equals(self, expected_url: str) -> None:
        """
        URL이 예상 URL과 일치하는지 확인

        Args:
            expected_url: 예상 URL
        """
        expect(self.page).to_have_url(expected_url)

    def get_all_text_contents(self, selector: str) -> list:
        """
        셀렉터와 일치하는 모든 요소의 텍스트 가져오기

        Args:
            selector: CSS 셀렉터

        Returns:
            텍스트 리스트
        """
        elements = self.page.query_selector_all(selector)
        return [element.text_content() for element in elements]

    def wait_for_load_state(self, state: str = "load") -> None:
        """
        페이지 로드 상태 대기

        Args:
            state: 로드 상태 ('load', 'domcontentloaded', 'networkidle')
        """
        self.page.wait_for_load_state(state)

    def close_popup_if_exists(self) -> None:
        """
        팝업이 열려있으면 닫기 (Escape 키 사용)
        """
        try:
            # 팝업 또는 다이얼로그가 있는지 확인
            dialog_selectors = [
                "[role='dialog']",
                ".MuiDialog-root",
                ".MuiModal-root",
            ]

            has_dialog = False
            for selector in dialog_selectors:
                if self.page.locator(selector).count() > 0:
                    has_dialog = True
                    break

            if has_dialog:
                # Escape 키를 여러 번 눌러서 모든 팝업 닫기
                for _ in range(3):
                    self.page.keyboard.press("Escape")
                    self.page.wait_for_timeout(500)
                print("팝업 닫기: Escape 키 사용")
        except Exception as e:
            # 팝업이 없거나 닫기 실패해도 계속 진행
            print(f"팝업 닫기 시도 중 오류 (무시): {e}")

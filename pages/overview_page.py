"""
Overview Page Object
Overview 페이지 관련 기능
"""
from playwright.sync_api import Page
from pages.base_page import BasePage
import re


class OverviewPage(BasePage):
    """Overview 페이지 클래스"""

    # Locators - Current Spend
    CURRENT_SPEND_AMOUNT = "#root > div.MuiStack-root.css-wok7l4 > div > div > div.MuiBox-root.css-8yg1yb > div:nth-child(1) > div > div:nth-child(1) > div > div.MuiBox-root.css-cpoyh7 > span"
    CURRENT_SPEND_CARD = "#root > div.MuiStack-root.css-wok7l4 > div > div > div.MuiBox-root.css-8yg1yb > div:nth-child(1) > div > div:nth-child(1) > div"

    # Locators - Last Month's Spend
    LAST_MONTH_SPEND_AMOUNT = "#root > div.MuiStack-root.css-wok7l4 > div > div > div.MuiBox-root.css-8yg1yb > div:nth-child(1) > div > div:nth-child(3) > div > div.MuiBox-root.css-cpoyh7 > span"
    LAST_MONTH_SPEND_CARD = "#root > div.MuiStack-root.css-wok7l4 > div > div > div.MuiBox-root.css-8yg1yb > div:nth-child(1) > div > div:nth-child(3) > div > div.MuiBox-root.css-cpoyh7"

    # Locators - Chart
    CHART_AREA = "#root > div.MuiStack-root.css-wok7l4 > div > div > div.MuiBox-root.css-8yg1yb > div:nth-child(2) > div > div"
    CHART_VALUES = "#root > div.MuiStack-root.css-wok7l4 > div > div > div.MuiBox-root.css-8yg1yb > div:nth-child(2) > div > div > div.MuiBox-root.css-171hygg"
    CHART_CAPTION_VALUES = ".MuiTypography-caption"
    MORE_BUTTON = "text=More"
    LAST_MONTH_MORE_BUTTON = "#root > div.MuiStack-root.css-wok7l4 > div > div > div.MuiBox-root.css-8yg1yb > div:nth-child(2) > div > div > div.MuiBox-root.css-107j38g > button > span.label.label-with-icon-right"

    def __init__(self, page: Page):
        """
        Args:
            page: Playwright Page 객체
        """
        super().__init__(page)

    def navigate_to_overview(self) -> None:
        """Overview 페이지로 이동"""
        self.navigate("https://app.mea.opsnow.io/v2/overview")
        self.wait_for_load_state("networkidle")

    def get_current_spend_amount(self) -> float:
        """
        Current Spend 카드의 이번달 비용 가져오기

        Returns:
            비용 금액 (숫자)
        """
        amount_text = self.get_text(self.CURRENT_SPEND_AMOUNT)
        # '$1,234.56' 형식에서 숫자만 추출
        amount_text = amount_text.replace('$', '').replace(',', '').strip()
        return float(amount_text)

    def verify_current_spend_with_api(self, api_helper=None) -> None:
        """
        Current Spend 카드의 비용과 API 값 비교 (page.expect_response 사용)

        Args:
            api_helper: APIHelper 객체 (사용하지 않음, 호환성 유지)
        """
        # API 응답을 기다리면서 Overview 페이지로 이동
        with self.page.expect_response(
            lambda response: "/cost/v3/billing/overview/spend" in response.url and response.status == 200,
            timeout=30000
        ) as response_info:
            self.navigate_to_overview()

        # API 응답 가져오기
        api_response = response_info.value

        # API 응답 확인
        assert api_response.status == 200, f"API call failed with status {api_response.status}"

        # API 데이터 파싱
        api_data = api_response.json()
        print(f"\n[DEBUG] API Response URL: {api_response.url}")
        print(f"[DEBUG] API Response Data: {api_data}")

        # monthToDateSpend 필드 찾기 (경로: data.thisMonthToDate.monthToDateSpend)
        api_amount = 0.0
        if 'data' in api_data and isinstance(api_data['data'], dict):
            if 'thisMonthToDate' in api_data['data'] and isinstance(api_data['data']['thisMonthToDate'], dict):
                if 'monthToDateSpend' in api_data['data']['thisMonthToDate']:
                    api_amount = float(api_data['data']['thisMonthToDate']['monthToDateSpend'])

        print(f"[DEBUG] Extracted API amount: {api_amount}")

        # 페이지에서 비용 가져오기
        ui_amount = self.get_current_spend_amount()
        print(f"[DEBUG] UI amount: {ui_amount}")

        # 비용 비교 (소수점 2자리까지)
        assert round(ui_amount, 2) == round(api_amount, 2), \
            f"Current Spend mismatch: UI={ui_amount}, API={api_amount}"

    def get_chart_total_amount(self) -> float:
        """
        차트 영역의 모든 비용 합계 가져오기

        Returns:
            차트 비용 합계
        """
        # 차트 영역 내의 모든 caption 요소 찾기
        chart_area_selector = f"{self.CHART_VALUES} {self.CHART_CAPTION_VALUES}"

        # 모든 텍스트 가져오기
        text_contents = self.get_all_text_contents(chart_area_selector)

        # 숫자만 추출하여 합산
        total = 0.0
        for text in text_contents:
            if text and '$' in text:
                # '$1,234.56' 형식에서 숫자만 추출
                cleaned_text = text.replace('$', '').replace(',', '').strip()
                try:
                    total += float(cleaned_text)
                except ValueError:
                    continue

        return total

    def verify_chart_amount_with_current_spend(self) -> None:
        """차트 영역 비용 합계와 Current Spend 비용 비교"""
        # Current Spend 비용
        current_spend = self.get_current_spend_amount()

        # 차트 합계
        chart_total = self.get_chart_total_amount()

        # 디버그 출력
        print(f"\n[DEBUG] Current Spend: ${current_spend}")
        print(f"[DEBUG] Chart Total: ${chart_total}")
        print(f"[DEBUG] Difference: ${abs(current_spend - chart_total)}")

        # 비용 비교 (소수점 2자리까지)
        assert round(current_spend, 2) == round(chart_total, 2), \
            f"Amount mismatch: Current Spend={current_spend}, Chart Total={chart_total}"

    def click_more_button(self) -> None:
        """More 버튼 클릭"""
        # 차트 영역 내의 More 버튼 클릭
        self.page.locator(self.CHART_AREA).locator(self.MORE_BUTTON).click()

    def verify_more_button_navigation(self) -> None:
        """More 버튼 클릭 후 페이지 이동 확인"""
        self.click_more_button()
        expected_url = "https://app.mea.opsnow.io/v2/cost/cost-analytics/usage-charges?from=monthToDateSpend&vendor=aws"
        self.assert_url_equals(expected_url)

    # ========== Last Month's Spend 관련 메서드 ==========

    def click_last_month_spend_card(self) -> None:
        """Last Month's Spend 카드 클릭"""
        # 페이지가 완전히 로드될 때까지 충분히 대기
        self.page.wait_for_timeout(5000)
        self.wait_for_load_state("networkidle")

        # Current Spend 카드가 로드될 때까지 대기 (Last Month 카드도 같이 로드됨)
        self.page.wait_for_selector(self.CURRENT_SPEND_AMOUNT, timeout=30000)

        # 여러 셀렉터 시도
        selectors_to_try = [
            self.LAST_MONTH_SPEND_CARD,
            "#root > div.MuiStack-root.css-wok7l4 > div > div > div.MuiBox-root.css-8yg1yb > div:nth-child(1) > div > div:nth-child(3) > div",
            "#root > div.MuiStack-root.css-wok7l4 > div > div > div.MuiBox-root.css-8yg1yb > div:nth-child(1) > div > div:nth-child(3)",
            self.LAST_MONTH_SPEND_AMOUNT,  # 금액 요소의 부모를 클릭
        ]

        clicked = False
        for selector in selectors_to_try:
            try:
                element = self.page.locator(selector).first
                if element.count() > 0:
                    # 클릭 시도
                    element.click(force=True)
                    clicked = True
                    break
            except Exception as e:
                continue

        if not clicked:
            raise Exception("Last Month's Spend 카드를 찾을 수 없습니다")

        # 카드 클릭 후 차트가 업데이트될 때까지 충분히 대기
        self.page.wait_for_timeout(5000)
        self.wait_for_load_state("networkidle")

    def get_last_month_spend_amount(self) -> float:
        """
        Last Month's Spend 카드의 지난달 비용 가져오기

        Returns:
            비용 금액 (숫자)
        """
        amount_text = self.get_text(self.LAST_MONTH_SPEND_AMOUNT)
        # '$1,234.56' 형식에서 숫자만 추출
        amount_text = amount_text.replace('$', '').replace(',', '').strip()
        return float(amount_text)

    def verify_last_month_spend_with_api(self, api_helper=None) -> None:
        """
        Last Month's Spend 카드의 비용과 API 값 비교

        Args:
            api_helper: APIHelper 객체 (사용하지 않음, 호환성 유지)
        """
        # API 응답을 기다리면서 Overview 페이지로 이동
        with self.page.expect_response(
            lambda response: "/cost/v3/billing/overview/spend" in response.url and response.status == 200,
            timeout=30000
        ) as response_info:
            self.navigate_to_overview()

        # API 응답 가져오기
        api_response = response_info.value

        # API 응답 확인
        assert api_response.status == 200, f"API call failed with status {api_response.status}"

        # API 데이터 파싱
        api_data = api_response.json()
        print(f"\n[DEBUG] API Response URL: {api_response.url}")

        # lastMonthTotal 필드 찾기 (경로: data.lastMonthTotal.lastMonthTotal)
        api_amount = 0.0
        if 'data' in api_data and isinstance(api_data['data'], dict):
            if 'lastMonthTotal' in api_data['data'] and isinstance(api_data['data']['lastMonthTotal'], dict):
                if 'lastMonthTotal' in api_data['data']['lastMonthTotal']:
                    api_amount = float(api_data['data']['lastMonthTotal']['lastMonthTotal'])

        print(f"[DEBUG] Extracted Last Month API amount: {api_amount}")

        # 페이지에서 비용 가져오기
        ui_amount = self.get_last_month_spend_amount()
        print(f"[DEBUG] Last Month UI amount: {ui_amount}")

        # 비용 비교 (소수점 2자리까지)
        assert round(ui_amount, 2) == round(api_amount, 2), \
            f"Last Month's Spend mismatch: UI={ui_amount}, API={api_amount}"

    def verify_chart_amount_with_last_month_spend(self) -> None:
        """차트 영역 비용 합계와 Last Month's Spend 비용 비교"""
        # Last Month's Spend 카드 클릭 (해당 카드의 차트 활성화)
        self.click_last_month_spend_card()

        # Last Month's Spend 비용
        last_month_spend = self.get_last_month_spend_amount()

        # 차트 합계
        chart_total = self.get_chart_total_amount()

        # 디버그 출력
        print(f"\n[DEBUG] Last Month's Spend: ${last_month_spend}")
        print(f"[DEBUG] Chart Total: ${chart_total}")
        print(f"[DEBUG] Difference: ${abs(last_month_spend - chart_total)}")

        # 비용 비교 (floating-point 오차를 고려하여 $0.05 이내 허용)
        tolerance = 0.05
        assert abs(last_month_spend - chart_total) < tolerance, \
            f"Amount mismatch: Last Month's Spend={last_month_spend}, Chart Total={chart_total}, Difference={abs(last_month_spend - chart_total)}"

    def click_last_month_more_button(self) -> None:
        """Last Month's Spend More 버튼 클릭"""
        # 차트 영역 내의 Last Month More 버튼 클릭
        self.page.locator(self.LAST_MONTH_MORE_BUTTON).click()

    def verify_last_month_more_button_navigation(self) -> None:
        """Last Month's Spend More 버튼 클릭 후 페이지 이동 확인"""
        # Last Month's Spend 카드 클릭 (해당 카드의 More 버튼 활성화)
        self.click_last_month_spend_card()

        self.click_last_month_more_button()
        expected_url = "https://app.mea.opsnow.io/v2/cost/cost-analytics/usage-charges?from=lastMonthSpend&vendor=aws"
        self.assert_url_equals(expected_url)

"""
GNB (Global Navigation Bar) Page Object
상단 네비게이션 바 관련 기능
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class GNBPage(BasePage):
    """GNB 페이지 클래스"""

    # Locators - GNB 메뉴
    GNB_OVERVIEW = "text=Overview"
    GNB_MONITOR = "text=Monitor"
    GNB_COST = "text=Cost"
    GNB_OPTIMIZE = "text=Optimize"
    GNB_OPERATE = "text=Operate"
    GNB_GOVERN = "text=Govern"

    # Locators - GNB 아이콘
    NOTIFICATION_ICON = "#AlertBellNewalarmOutline > path"
    HELP_ICON = "#BubbleQuestion--Streamline-Core"
    PROFILE_ICON = "#root > div.css-yecrza > div.css-5qmllj > button:nth-child(3) > div"
    CLOUD_ICON = "#Cloud--Streamline-Core"

    # Locators - Profile 드롭다운 메뉴
    ORGANIZATION_USER_MENU = "text=Organization & User"
    CLOUD_BILLING_MENU = "text=Cloud & Billing"
    SECURITY_ACCESS_MENU = "text=Security & Access"
    USER_GUIDE_MENU = "text=User Guide"

    # Locators - 팝업/사이드바 타이틀
    NOTIFICATIONS_TITLE = "text=Notifications"
    ACCOUNT_INGEST_STATUS_TITLE = "text=Account Ingest Status"

    def __init__(self, page: Page):
        """
        Args:
            page: Playwright Page 객체
        """
        super().__init__(page)

    def verify_gnb_menus_visible(self) -> None:
        """GNB 메뉴가 정상적으로 노출되는지 확인"""
        # 페이지가 완전히 로드될 때까지 대기
        self.page.wait_for_timeout(3000)

        menus = [
            ("Overview", self.GNB_OVERVIEW),
            ("Monitor", self.GNB_MONITOR),
            ("Cost", self.GNB_COST),
            ("Optimize", self.GNB_OPTIMIZE),
            ("Operate", self.GNB_OPERATE),
            ("Govern", self.GNB_GOVERN)
        ]

        for menu_name, menu_selector in menus:
            # 여러 방법으로 메뉴 찾기 시도
            found = False
            selectors_to_try = [
                menu_selector,
                f"a:has-text('{menu_name}')",
                f"button:has-text('{menu_name}')",
                f"[role='button']:has-text('{menu_name}')",
            ]

            for selector in selectors_to_try:
                try:
                    if self.page.locator(selector).count() > 0 and self.page.locator(selector).first.is_visible():
                        found = True
                        break
                except:
                    continue

            assert found, f"Menu '{menu_name}' is not visible (tried selectors: {selectors_to_try})"

    def click_overview_menu(self) -> None:
        """Overview 메뉴 클릭"""
        self.click(self.GNB_OVERVIEW)

    def verify_overview_navigation(self) -> None:
        """Overview 메뉴 클릭 후 페이지 이동 확인"""
        self.click_overview_menu()
        self.assert_url_equals("https://app.mea.opsnow.io/v2/overview")

    def click_notification_icon(self) -> None:
        """Notification 아이콘 클릭"""
        self.click(self.NOTIFICATION_ICON)

    def verify_notification_popup(self) -> None:
        """Notification 팝업이 노출되는지 확인"""
        self.click_notification_icon()
        self.assert_text_visible("Notifications")

    def click_help_icon(self) -> None:
        """Help (물음표 말풍선) 아이콘 클릭"""
        self.click(self.HELP_ICON)

    def click_user_guide(self) -> None:
        """User Guide 메뉴 클릭"""
        self.click(self.USER_GUIDE_MENU)

    def verify_user_guide_navigation(self) -> None:
        """User Guide 클릭 후 새 탭 이동 확인"""
        # 헬프 아이콘 클릭
        self.click_help_icon()

        # 새 탭이 열릴 것을 대비해서 context로 처리
        with self.page.context.expect_page() as new_page_info:
            self.click_user_guide()

        new_page = new_page_info.value
        new_page.wait_for_load_state("networkidle")

        # 새 탭의 URL 확인
        assert "https://docs.opsnow.io/v2-opsnow-user-guide-en" in new_page.url, \
            f"Expected URL to contain 'https://docs.opsnow.io/v2-opsnow-user-guide-en', but got {new_page.url}"

        # 새 탭 닫기
        new_page.close()

    def click_profile_icon(self) -> None:
        """Profile 아이콘 클릭"""
        self.click(self.PROFILE_ICON)

    def click_organization_user(self) -> None:
        """Organization & User 메뉴 클릭"""
        self.click(self.ORGANIZATION_USER_MENU)

    def verify_organization_user_navigation(self) -> None:
        """Organization & User 클릭 후 페이지 이동 확인"""
        # 기존 팝업/메뉴 모두 닫기
        self.close_popup_if_exists()
        self.page.wait_for_timeout(1000)

        self.click_profile_icon()
        self.page.wait_for_timeout(500)
        self.click_organization_user()
        self.assert_url_equals("https://app.mea.opsnow.io/v2/settings/organization-user/organizations")

    def click_cloud_billing(self) -> None:
        """Cloud & Billing 메뉴 클릭"""
        self.click(self.CLOUD_BILLING_MENU)

    def verify_cloud_billing_navigation(self) -> None:
        """Cloud & Billing 클릭 후 페이지 이동 확인"""
        # Overview 페이지로 먼저 이동하여 초기화
        self.navigate("https://app.mea.opsnow.io/v2/overview")
        self.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(2000)

        # 기존 팝업/메뉴 모두 닫기
        self.close_popup_if_exists()
        self.page.wait_for_timeout(1000)

        self.click_profile_icon()
        self.page.wait_for_timeout(500)
        self.click_cloud_billing()
        self.assert_url_equals("https://app.mea.opsnow.io/v2/settings/cloud-billing/cloud-accounts/aws")

    def click_security_access(self) -> None:
        """Security & Access 메뉴 클릭"""
        self.click(self.SECURITY_ACCESS_MENU)

    def verify_security_access_navigation(self) -> None:
        """Security & Access 클릭 후 페이지 이동 확인"""
        # Overview 페이지로 먼저 이동하여 초기화
        self.navigate("https://app.mea.opsnow.io/v2/overview")
        self.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(2000)

        # 기존 팝업/메뉴 모두 닫기
        self.close_popup_if_exists()
        self.page.wait_for_timeout(1000)

        self.click_profile_icon()
        self.page.wait_for_timeout(500)
        self.click_security_access()
        self.assert_url_equals("https://app.mea.opsnow.io/v2/settings/security-access/security/my-activity")

    def click_cloud_icon(self) -> None:
        """Cloud 아이콘 클릭"""
        # 여러 방법으로 Cloud 아이콘 찾기 시도
        cloud_selectors = [
            self.CLOUD_ICON,
            "svg#Cloud--Streamline-Core",
            "[data-testid='CloudIcon']",
            "button[aria-label*='cloud' i]",
            "svg[id*='Cloud']",
            "[class*='cloud-icon']",
        ]

        clicked = False
        for selector in cloud_selectors:
            try:
                count = self.page.locator(selector).count()
                print(f"Cloud 아이콘 시도: {selector} (found: {count})")
                if count > 0:
                    # SVG인 경우 부모 버튼을 클릭
                    if selector.startswith("svg") or selector.startswith("#Cloud"):
                        # SVG의 부모 요소(버튼)를 찾아서 클릭
                        parent_button = self.page.locator(selector).first.locator("..").first
                        if parent_button:
                            parent_button.click()
                        else:
                            self.page.locator(selector).first.click()
                    else:
                        self.page.locator(selector).first.click()
                    clicked = True
                    print(f"Cloud 아이콘 클릭 성공: {selector}")
                    break
            except Exception as e:
                print(f"Cloud 아이콘 클릭 실패: {selector} - {e}")
                continue

        if not clicked:
            # 마지막 수단: GNB 오른쪽 영역의 모든 버튼 중 3번째 버튼 (일반적으로 Cloud 아이콘)
            try:
                gnb_buttons = self.page.locator("#root > div.css-yecrza > div.css-5qmllj > button")
                if gnb_buttons.count() >= 2:
                    gnb_buttons.nth(1).click()  # 2번째 버튼 (0-indexed)
                    print("Cloud 아이콘 클릭 성공: GNB 2번째 버튼")
                    clicked = True
            except Exception as e:
                print(f"GNB 버튼 클릭 실패: {e}")

        assert clicked, "Cloud 아이콘을 찾을 수 없습니다"

    def verify_cloud_popup(self) -> None:
        """Cloud 아이콘 클릭 후 팝업 노출 확인"""
        # Overview 페이지로 먼저 이동 (Cloud 아이콘은 overview에서만 보임)
        self.navigate("https://app.mea.opsnow.io/v2/overview")
        self.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(3000)

        # 기존 팝업 닫기
        self.close_popup_if_exists()
        self.page.wait_for_timeout(1000)

        self.click_cloud_icon()

        # 팝업/사이드바가 나타날 때까지 대기
        self.page.wait_for_timeout(3000)

        # 다양한 텍스트 패턴 시도
        text_patterns = [
            "Account Ingest Status",
            "Ingest Status",
            "Account Status",
            "Cloud Account"
        ]

        found = False
        for pattern in text_patterns:
            try:
                if self.page.get_by_text(pattern).count() > 0:
                    self.assert_text_visible(pattern)
                    print(f"Cloud 팝업 확인 성공: '{pattern}' 텍스트 발견")
                    found = True
                    break
            except:
                continue

        if not found:
            # 디버깅: 현재 페이지의 모든 텍스트 출력
            print(f"\n[DEBUG] 페이지 내용 샘플:")
            all_text = self.page.text_content("body")
            print(all_text[:500] if all_text else "No text found")
            self.assert_text_visible("Account Ingest Status")

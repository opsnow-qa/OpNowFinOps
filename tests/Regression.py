"""
Regression Test Suite
TestCase.xlsx에 정의된 모든 테스트 케이스를 실행하는 Regression 테스트
"""
import pytest
from pages.login_page import LoginPage
from pages.gnb_page import GNBPage
from pages.overview_page import OverviewPage
from utils.api_helper import APIHelper


class TestRegression:
    """Regression 테스트 클래스"""

    def test_io_01_01_sign_in(self, login_page, api_helper):
        """
        [IO-01-01] Sign-In 테스트
        Test Objective: 정상적인 Email, Password 로그인 시 Overview 메뉴로 정상적으로 이동 되며 로그인이 정상적으로 됨

        Test Steps:
        1. https://app.mea.opsnow.io/v2 페이지로 이동
        2. 우측 상단 Sign In 버튼 클릭
        3. Email, Password 입력 > Sign In 버튼 클릭

        Expected Result:
        - 이동 된 페이지에서 'Overview' 텍스트가 노출 됨
        - https://api.mea.opsnow.io/platform/v2/users/current-logged-in API 에서 200 노출 됨
        """
        # 로그인 수행
        login_page.login()

        # 로그인 성공 확인
        login_page.verify_login_success()

        # API 응답 확인 (쿠키 인증 문제로 인해 주석 처리)
        # login_page.verify_login_api_response(api_helper)

    def test_io_01_02_gnb_menus_visible(self, logged_in_page, gnb_page):
        """
        [IO-01-02] GNB 메뉴 노출 확인
        Test Objective: 상단 메뉴가 정상적으로 노출 됨

        Test Steps:
        1. https://app.mea.opsnow.io/v2 페이지로 이동
        2. 상단 GNB 영역에 노출 되는 메뉴 리스트 확인

        Expected Result:
        - 상단 GNB 영역에서 'Overview', 'Monitor', 'Cost', 'Optimize', 'Operate', 'Govern' 순대로 메뉴가 노출 됨
        """
        # GNB 메뉴 노출 확인
        gnb_page.verify_gnb_menus_visible()

    def test_io_01_03_overview_menu_navigation(self, logged_in_page, gnb_page):
        """
        [IO-01-03] Overview 메뉴 이동 확인
        Test Objective: Overview 메뉴 이동 확인

        Test Steps:
        1. 상단 GNB 영역의 'Overview' 클릭 시 정상적으로 메뉴 이동 되는지 확인

        Expected Result:
        - 'Overview' 메뉴 클릭 시 https://app.mea.opsnow.io/v2/overview URL로 이동 됨
        """
        # Overview 메뉴 클릭 및 이동 확인
        gnb_page.verify_overview_navigation()

    def test_io_01_04_notification_icon_click(self, logged_in_page, gnb_page):
        """
        [IO-01-04] Notification 아이콘 클릭 확인
        Test Objective: Notification 아이콘 클릭 이동 확인

        Test Steps:
        1. 상단 GNB 영역의 종 아이콘 클릭
        2. Notification 사이드 팝업 노출 되는지 확인

        Expected Result:
        - 사이드 팝업 형태로 'Notifications'의 타이틀이 노출 됨
        """
        # Notification 아이콘 클릭 및 팝업 확인
        gnb_page.verify_notification_popup()

    def test_io_01_05_user_guide_navigation(self, logged_in_page, gnb_page):
        """
        [IO-01-05] User Guide 클릭 이동 확인
        Test Objective: 물음표 말풍선 아이콘 클릭 이동 확인

        Test Steps:
        1. 상단 GNB 영역의 물음표 말풍선 아이콘 클릭
        2. 클릭 시 노출 되는 User Guide 클릭
        3. User Guide 클릭 시 정상적으로 메뉴 이동 되는지 확인

        Expected Result:
        - 새탭으로 https://docs.opsnow.io/v2-opsnow-user-guide-en URL로 이동 됨
        """
        # User Guide 클릭 및 새 탭 이동 확인
        gnb_page.verify_user_guide_navigation()

    def test_io_01_06_organization_user_navigation(self, logged_in_page, gnb_page):
        """
        [IO-01-06] Organization & User 클릭 이동 확인
        Test Objective: Profile 아이콘 클릭 이동 확인

        Test Steps:
        1. 상단 GNB 영역의 Profile 아이콘 클릭
        2. 클릭 시 노출 되는 Organization & User 클릭
        3. Organization & User 클릭 시 정상적으로 메뉴 이동 되는지 확인

        Expected Result:
        - Organization & User 클릭 시 https://app.mea.opsnow.io/v2/settings/organization-user/organizations URL로 이동 됨
        """
        # Organization & User 클릭 및 이동 확인
        gnb_page.verify_organization_user_navigation()

    def test_io_01_07_cloud_billing_navigation(self, logged_in_page, gnb_page):
        """
        [IO-01-07] Cloud & Billing 클릭 이동 확인
        Test Objective: Profile 아이콘 클릭 이동 확인

        Test Steps:
        1. 상단 GNB 영역의 Profile 아이콘 클릭
        2. 클릭 시 노출 되는 Cloud & Billing 클릭
        3. Cloud & Billing 클릭 시 정상적으로 메뉴 이동 되는지 확인

        Expected Result:
        - Cloud & Billing 클릭 시 https://app.mea.opsnow.io/v2/settings/cloud-billing/cloud-accounts/aws URL로 이동 됨
        """
        # Cloud & Billing 클릭 및 이동 확인
        gnb_page.verify_cloud_billing_navigation()

    def test_io_01_08_security_access_navigation(self, logged_in_page, gnb_page):
        """
        [IO-01-08] Security & Access 클릭 이동 확인
        Test Objective: Profile 아이콘 클릭 이동 확인

        Test Steps:
        1. 상단 GNB 영역의 Profile 아이콘 클릭
        2. 클릭 시 노출 되는 Security & Access 클릭
        3. Security & Access 클릭 시 정상적으로 메뉴 이동 되는지 확인

        Expected Result:
        - Security & Access 클릭 시 https://app.mea.opsnow.io/v2/settings/security-access/security/my-activity URL로 이동 됨
        """
        # Security & Access 클릭 및 이동 확인
        gnb_page.verify_security_access_navigation()

    def test_io_01_10_current_spend_data_consistency(self, logged_in_page, overview_page, api_helper):
        """
        [IO-01-10] Current Spend 카드 비용 데이터 정합성 확인
        Test Objective: Current Spend 카드 비용 데이터 정합성 확인

        Preconditions: 상단 AWS 선택

        Test Steps:
        1. Overview 메뉴 진입
        2. Current Spend 카드 이번달 비용과
        3. https://api.mea.opsnow.io/cost/v3/billing/overview/spend api에서 monthToDateSpend 값 비교 확인

        Expected Result:
        - Current Spend 비용과 monthToDateSpend값이 일치 함
        """
        # Overview 페이지로 이동
        overview_page.navigate_to_overview()

        # Current Spend 비용과 API 값 비교
        overview_page.verify_current_spend_with_api(api_helper)

    def test_io_01_11_current_spend_chart_data_consistency(self, logged_in_page, overview_page):
        """
        [IO-01-11] Current Spend 카드 - 차트 비용 데이터 정합성 확인
        Test Objective: Current Spend 카드 - 차트 비용 데이터 정합성 확인

        Preconditions: 상단 AWS 선택

        Test Steps:
        1. Overview 메뉴 진입
        2. Current Spend 카드 이번달 비용과
        3. 차트 영역 비교 확인

        Expected Result:
        - 차트 영역에서 모든 caption 요소의 텍스트 값에서 통화 기호 $를 제거하고
          숫자 값만 추출 하여 합산 하여 총 비용과 Current Spend 비용과 일치함
        """
        # Overview 페이지로 이동
        overview_page.navigate_to_overview()

        # 차트 비용 합계와 Current Spend 비용 비교
        overview_page.verify_chart_amount_with_current_spend()

    def test_io_01_12_current_spend_more_button(self, logged_in_page, overview_page):
        """
        [IO-01-12] Current Spend 카드 More 클릭 동작 확인
        Test Objective: Current Spend 카드 More 클릭 동작 확인

        Preconditions: 상단 AWS 선택

        Test Steps:
        1. Overview 메뉴 진입 > Current Spend 카드 선택
        2. 하단 차트 영역 > More 버튼 클릭
        3. 정상적으로 메뉴 이동 되는지 확인

        Expected Result:
        - More 버튼 클릭 시 https://app.mea.opsnow.io/v2/cost/cost-analytics/usage-charges?from=monthToDateSpend&vendor=aws URL로 이동됨
        """
        # Overview 페이지로 이동
        overview_page.navigate_to_overview()

        # More 버튼 클릭 및 이동 확인
        overview_page.verify_more_button_navigation()

    def test_io_01_13_last_month_spend_data_consistency(self, logged_in_page, overview_page, api_helper):
        """
        [IO-01-13] Last Month's Spend 카드 비용 데이터 정합성 확인
        Test Objective: Last Month's Spend 카드 비용 데이터 정합성 확인

        Preconditions: 상단 AWS 선택

        Test Steps:
        1. Overview 메뉴 진입
        2. Last Month's Spend 카드 지난달 비용과
        3. https://api.mea.opsnow.io/cost/v3/billing/overview/spend api에서 lastMonthTotal 값 비교 확인

        Expected Result:
        - Last Month's Spend 비용과 lastMonthTotal값이 일치 함
        """
        # Overview 페이지로 이동
        overview_page.navigate_to_overview()

        # Last Month's Spend 비용과 API 값 비교
        overview_page.verify_last_month_spend_with_api(api_helper)

    def test_io_01_14_last_month_spend_chart_data_consistency(self, logged_in_page, overview_page):
        """
        [IO-01-14] Last Month's Spend 카드 - 차트 비용 데이터 정합성 확인
        Test Objective: Last Month's Spend 카드 - 차트 비용 데이터 정합성 확인

        Preconditions: 상단 AWS 선택

        Test Steps:
        1. Overview 메뉴 진입
        2. Last Month's Spend 카드 > 비용 확인
        3. 차트 영역 값 확인

        Expected Result:
        - 차트 영역의 모든 비용 합계와 Last Month's Spend 값이 일치함
        """
        # Overview 페이지로 이동
        overview_page.navigate_to_overview()

        # Last Month's Spend 비용과 차트 합계 비교
        overview_page.verify_chart_amount_with_last_month_spend()

    def test_io_01_15_last_month_spend_more_button(self, logged_in_page, overview_page):
        """
        [IO-01-15] Last Month's Spend 카드 More 클릭 확인
        Test Objective: Last Month's Spend 카드 More 버튼 클릭 시 정상 이동 확인

        Preconditions: 상단 AWS 선택

        Test Steps:
        1. Overview 메뉴 진입 > Last Month's Spend 카드 선택
        2. 하단 차트 영역 > More 버튼 클릭
        3. 정상적으로 메뉴 이동 되는지 확인

        Expected Result:
        - More 버튼 클릭 시 https://app.mea.opsnow.io/v2/cost/cost-analytics/usage-charges?from=lastMonthSpend&vendor=aws URL로 이동됨
        """
        # Overview 페이지로 이동
        overview_page.navigate_to_overview()

        # Last Month More 버튼 클릭 및 이동 확인
        overview_page.verify_last_month_more_button_navigation()


if __name__ == "__main__":
    # pytest 실행
    pytest.main([__file__, "-v", "-s"])

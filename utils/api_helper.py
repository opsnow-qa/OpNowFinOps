"""
API Helper Utility
API 호출을 도와주는 유틸리티
"""
import requests
from typing import Dict, Any, Optional


class APIHelper:
    """API 호출 헬퍼 클래스"""

    def __init__(self, base_url: str, cookies: Optional[Dict] = None):
        """
        Args:
            base_url: API 기본 URL
            cookies: 인증을 위한 쿠키
        """
        self.base_url = base_url
        self.session = requests.Session()
        if cookies:
            self.session.cookies.update(cookies)

    def get(self, endpoint: str, params: Optional[Dict] = None, headers: Optional[Dict] = None) -> requests.Response:
        """
        GET 요청

        Args:
            endpoint: API 엔드포인트
            params: 쿼리 파라미터
            headers: 요청 헤더

        Returns:
            응답 객체
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.get(url, params=params, headers=headers, verify=False)
        return response

    def post(self, endpoint: str, data: Optional[Dict] = None, json: Optional[Dict] = None,
             headers: Optional[Dict] = None) -> requests.Response:
        """
        POST 요청

        Args:
            endpoint: API 엔드포인트
            data: 폼 데이터
            json: JSON 데이터
            headers: 요청 헤더

        Returns:
            응답 객체
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.post(url, data=data, json=json, headers=headers, verify=False)
        return response

    def update_cookies_from_context(self, context) -> None:
        """
        Playwright context에서 쿠키를 가져와서 업데이트

        Args:
            context: Playwright browser context
        """
        cookies = context.cookies()
        for cookie in cookies:
            self.session.cookies.set(cookie['name'], cookie['value'])

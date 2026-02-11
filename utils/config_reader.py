"""
Config Reader Utility
config.yaml 파일을 읽어서 설정값을 반환하는 유틸리티
"""
import yaml
from pathlib import Path


class ConfigReader:
    """설정 파일 읽기 클래스"""

    def __init__(self, config_path: str = None):
        """
        Args:
            config_path: config.yaml 파일 경로 (기본값: 프로젝트 루트의 config.yaml)
        """
        if config_path is None:
            config_path = Path(__file__).parent.parent / "config.yaml"

        with open(config_path, 'r', encoding='utf-8') as file:
            self.config = yaml.safe_load(file)

    def get_user_id(self) -> str:
        """사용자 ID 반환"""
        return self.config['user']['ID']

    def get_user_password(self) -> str:
        """사용자 비밀번호 반환"""
        return self.config['user']['PWD']

    def get_environment(self) -> str:
        """환경 반환 (dev/prod)"""
        return self.config['environment']

    def get_company(self) -> str:
        """회사명 반환"""
        return self.config['company']

    def get_test_menu(self) -> str:
        """테스트 대상 메뉴 반환"""
        return self.config['test_menu']

    def get_base_url(self) -> str:
        """기본 URL 반환"""
        return "https://app.mea.opsnow.io"

    def get_api_base_url(self) -> str:
        """API 기본 URL 반환"""
        return "https://api.mea.opsnow.io"

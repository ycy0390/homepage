"""TGMCR-3 카탈로그 미리보기 생성. 원본 C32~C35, 공통 안내와 안전 안내 포함."""
from catalog_preview import render_catalog

if __name__ == "__main__":
    render_catalog("tgmcr-3", "pressure-valve-detail", "TGMCR-3")

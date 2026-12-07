"""CGR-02 카탈로그 미리보기 생성. 원본 C30~C31, 공통 안내와 안전 안내 포함."""
from catalog_preview import render_catalog

if __name__ == "__main__":
    render_catalog("cgr-02", "pressure-valve-detail", "CGR-02")

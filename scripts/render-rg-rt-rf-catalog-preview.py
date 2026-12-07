"""R(C)G, R(C)T, RF 카탈로그 미리보기 생성. 원본 C45~C52, 공통 안내와 안전 안내 포함."""
from catalog_preview import render_catalog

if __name__ == "__main__":
    render_catalog("rg-rt-rf", "pressure-valve-detail", "R(C)G, R(C)T, RF")

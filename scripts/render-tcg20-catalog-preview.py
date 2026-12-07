"""TCG20 카탈로그 미리보기 생성. 원본 PDF 페이지: [1, 2, 3, 4, 5, 6, 7, 67, 68]."""
from catalog_preview import render_catalog

if __name__ == "__main__":
    render_catalog("tcg20", "pressure-valve-detail", "TCG20")

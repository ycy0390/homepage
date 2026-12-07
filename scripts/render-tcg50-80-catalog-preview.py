"""TCG50~80 카탈로그 미리보기 생성. 원본 PDF 페이지: [1, 2, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 4, 67, 68]."""
from catalog_preview import render_catalog

if __name__ == "__main__":
    render_catalog("tcg50-80", "pressure-valve-detail", "TCG50~80")

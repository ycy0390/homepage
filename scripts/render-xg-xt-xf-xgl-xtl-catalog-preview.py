"""X(C)G, X(C)T, XF, XGL, XTL 카탈로그 미리보기 생성. 원본 C55~C63, 공통 안내와 안전 안내 포함."""
from catalog_preview import render_catalog

if __name__ == "__main__":
    render_catalog("xg-xt-xf-xgl-xtl", "pressure-valve-detail", "X(C)G, X(C)T, XF, XGL, XTL")

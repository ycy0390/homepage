"""Shared preview rendering for the SQP triple and VQ product scripts.

Requires Pillow and Poppler. PDFs are read only; only images and the HTML
between the preview markers are updated. The website does not run Python.
"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- catalog-preview:pages:start -->'
END = '<!-- catalog-preview:pages:end -->'


def render_catalog(slug, folder, label):
    renderer = shutil.which('pdftoppm')
    if renderer is None:
        raise SystemExit('Poppler pdftoppm must be available on PATH.')
    html_path = ROOT / 'public' / f'{slug}.html'
    catalog_directory = ROOT / 'public' / folder / 'catalogs'
    html = html_path.read_text(encoding='utf-8')
    if html.count(START) != 1 or html.count(END) != 1:
        raise SystemExit('Expected one catalog preview start/end marker pair.')
    output = catalog_directory / f'{slug}-preview'
    output.mkdir(parents=True, exist_ok=True)
    figures = []
    with tempfile.TemporaryDirectory(prefix=f'{slug}-catalog-') as temporary:
        subprocess.run(
            [renderer, '-png', '-scale-to-x', '1600', '-scale-to-y', '-1',
             str(catalog_directory / f'{slug}.pdf'), str(Path(temporary) / 'page')],
            check=True,
        )
        pages = sorted(Path(temporary).glob('page-*.png'),
                       key=lambda path: int(path.stem.split('-')[-1]))
        if not pages:
            raise SystemExit('PDF rendering produced no pages.')
        for number, path in enumerate(pages, 1):
            with Image.open(path) as rendered:
                image = rendered.convert('RGB')
            width, height = image.size
            stem = f'page-{number:02d}'
            image.save(output / f'{stem}-1600.webp', quality=90, method=6)
            small = image.resize((800, round(height * 800 / width)), Image.Resampling.LANCZOS)
            small.save(output / f'{stem}-800.webp', quality=88, method=6)
            url = f'./{folder}/catalogs/{slug}-preview/{stem}'
            figures.append(
                '            <figure class="catalog-page">\n'
                f'              <img src="{url}-1600.webp" '
                f'srcset="{url}-800.webp 800w, {url}-1600.webp 1600w" '
                'sizes="(max-width: 600px) calc(100vw - 70px), '
                '(max-width: 720px) calc(100vw - 114px), '
                '(max-width: 1030px) calc(100vw - 146px), 900px" '
                f'width="{width}" height="{height}" '
                f'alt="{label} 카탈로그 {number}페이지" loading="lazy" decoding="async">\n'
                f'              <figcaption>{number} / {len(pages)} 페이지</figcaption>\n'
                '            </figure>'
            )
    replacement = START + '\n' + '\n'.join(figures) + '\n            ' + END
    html = re.sub(re.escape(START) + r'.*?' + re.escape(END),
                  lambda _: replacement, html, flags=re.DOTALL)
    html_path.write_text(html, encoding='utf-8', newline='\n')
    print(f'Rendered {len(figures)} pages for {slug} at 800px and 1600px.')

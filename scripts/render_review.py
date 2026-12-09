#!/usr/bin/env python3
"""Render an exported PDF into review images without modifying its source."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--output-dir', required=True, type=Path,
                        help='A new directory for images and the review manifest.')
    parser.add_argument('--pages', help='Optional one-based page list, for example 1,3-5.')
    parser.add_argument('--scale', type=float, default=1.8)
    args = parser.parse_args()
    if args.scale <= 0 or args.scale > 4:
        parser.error('--scale must be greater than 0 and no greater than 4')
    try:
        import pypdfium2 as pdfium
        from PIL import Image, ImageDraw
    except ImportError as exc:
        parser.error('Use the bundled Python runtime with pypdfium2 and Pillow: ' + str(exc))

    source = args.pdf.resolve(strict=True)
    document = pdfium.PdfDocument(source)
    total = len(document)
    selected = set(range(1, total + 1))
    if args.pages:
        selected = set()
        try:
            for item in args.pages.split(','):
                bounds = item.strip().split('-')
                if len(bounds) == 1:
                    selected.add(int(bounds[0]))
                elif len(bounds) == 2:
                    start, end = map(int, bounds)
                    if start > end:
                        raise ValueError('Descending page range')
                    selected.update(range(start, end + 1))
                else:
                    raise ValueError('Invalid page range')
        except ValueError:
            parser.error('--pages must contain integers or ascending ranges')
    if not selected or min(selected) < 1 or max(selected) > total:
        parser.error(f'Page selection must be inside 1..{total}')

    output = args.output_dir.resolve()
    if output.exists():
        parser.error('--output-dir already exists; choose a new review directory')
    output.mkdir(parents=True)
    pages = []
    thumbnails = []
    for number in sorted(selected):
        page = document[number - 1]
        bitmap = page.render(scale=args.scale)
        rendered = bitmap.to_pil().convert('RGB').copy()
        bitmap.close()
        page.close()
        filename = f'page-{number:03d}.png'
        rendered.save(output / filename)
        pages.append({'page': number, 'image': filename, 'width': rendered.width, 'height': rendered.height})
        rendered.thumbnail((440, 622))
        thumb = Image.new('RGB', (460, 658), '#eeeeee')
        thumb.paste(rendered, ((460 - rendered.width) // 2, 28))
        ImageDraw.Draw(thumb).text((12, 8), f'Page {number}', fill='black')
        thumbnails.append(thumb)
    document.close()
    sheets = []
    for start in range(0, len(thumbnails), 6):
        sheet = Image.new('RGB', (1380, 1316), '#dddddd')
        for offset, thumb in enumerate(thumbnails[start:start + 6]):
            sheet.paste(thumb, ((offset % 3) * 460, (offset // 3) * 658))
        filename = f'contact-{start // 6 + 1:03d}.png'
        sheet.save(output / filename)
        sheets.append(filename)
    manifest = {'source_pdf': str(source), 'total_pages': total, 'rendered_pages': pages,
                'contact_sheets': sheets, 'note': 'Rendering is evidence for visual review, not an aesthetic or content-quality verdict.'}
    (output / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2))
    print(json.dumps({'output_dir': str(output), 'total_pages': total,
                      'rendered_pages': len(pages), 'contact_sheets': len(sheets)}, ensure_ascii=False))


if __name__ == '__main__':
    main()

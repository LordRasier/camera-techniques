"""Check the offline gallery, media inventory and documentation with Python 3."""
from pathlib import Path
import base64
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'camera-techniques'


class GalleryTests(unittest.TestCase):
    def test_catalog(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        study = (SKILL / 'references/study.md').read_text(encoding='utf-8')
        self.assertEqual((ROOT / 'LICENSE').read_bytes(), (SKILL / 'LICENSE').read_bytes())
        self.assertEqual(len(list((ROOT / 'media/gallery').glob('*.gif'))), 36)
        self.assertEqual(len(list((ROOT / 'media/clips').glob('*.mp4'))), 36)
        for n in range(1, 37):
            tag = f'{n:02}'
            with self.subTest(study=tag):
                recipe = re.search(r'\| ' + tag + r' \| \[([^\]]+)\]\(([^)]+)\)', study)
                self.assertIsNotNone(recipe)
                self.assertIn('skills/camera-techniques/references/' + recipe[2], readme)
                self.assertIn(tag + ' ' + recipe[1], readme)
                gif, = (ROOT / 'media/gallery').glob(tag + '-*.gif')
                self.assertIn('media/gallery/' + gif.name, readme)
                self.assertIn('media/clips/' + gif.stem + '.mp4', readme)
                with gif.open('rb') as stream:
                    self.assertIn(stream.read(6), (b'GIF87a', b'GIF89a'))

    def test_links(self):
        for doc in [ROOT / 'README.md', *SKILL.rglob('*.md')]:
            for ref in re.findall(r'\]\(([^)]+)\)', doc.read_text(encoding='utf-8')):
                if ref.startswith('https://'):
                    continue
                with self.subTest(file=doc.name, link=ref):
                    path, _, anchor = ref.partition('#')
                    target = doc.parent / path if path else doc
                    self.assertTrue(target.exists(), target)
                    self.assertIn(ROOT, target.resolve().parents)
                    if anchor:
                        headings = re.findall(r'^#{1,6} (.+)$', target.read_text(encoding='utf-8'), re.M)
                        ids = [re.sub('[^a-z0-9 -]', '', h.lower()).replace(' ', '-') for h in headings]
                        self.assertIn(anchor, ids)

    def test_offline_player(self):
        html = (ROOT / 'demo/index.html').read_text(encoding='utf-8')
        self.assertNotRegex(html, r'(?i)(?:src|href)="https?://')
        self.assertEqual(html.count('data:image/jpeg;base64,'), 36)
        clips = sorted((ROOT / 'media/clips').glob('*.mp4'))
        embedded = re.findall(r'data:video/mp4;base64,([A-Za-z0-9+/=]+)', html)
        self.assertEqual(len(embedded), 36)
        for clip, data in zip(clips, embedded):
            with self.subTest(clip=clip.name):
                self.assertEqual(clip.read_bytes(), base64.b64decode(data, validate=True))
        self.assertGreater((ROOT / 'examples/Camera-Techniques.blend').stat().st_size, 0)
        with (ROOT / 'media/Camera-Techniques.mp4').open('rb') as reel:
            self.assertEqual(reel.read(8)[4:], b'ftyp')


if __name__ == '__main__':
    unittest.main()

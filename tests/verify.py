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
        self.assertEqual(len(list((ROOT / 'media/gallery').glob('*.gif'))), 38)
        self.assertEqual(len(list((ROOT / 'media/clips').glob('*.mp4'))), 38)
        for n in range(1, 39):
            tag = f'{n:02}'
            with self.subTest(study=tag):
                if n >= 37:
                    rigs = (SKILL / 'references/rigs.md').read_text(encoding='utf-8')
                    heading = re.search(r'^## (' + tag + ' .+)$', rigs, re.M)
                    self.assertIsNotNone(heading)
                    title = heading[1]
                    ref = 'rigs.md#' + title.lower().replace(' ', '-')
                else:
                    recipe = re.search(r'\| ' + tag + r' \| \[([^\]]+)\]\(([^)]+)\)', study)
                    self.assertIsNotNone(recipe)
                    title, ref = tag + ' ' + recipe[1], recipe[2]
                self.assertIn('skills/camera-techniques/references/' + ref, readme)
                self.assertIn(title, readme)
                gif, = (ROOT / 'media/gallery').glob(tag + '-*.gif')
                self.assertIn('media/gallery/' + gif.name, readme)
                self.assertIn('media/clips/' + gif.stem + '.mp4', readme)
                with gif.open('rb') as stream:
                    self.assertIn(stream.read(6), (b'GIF87a', b'GIF89a'))

    def test_featured_comparison(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        preview = 'media/overlook-preview.gif'
        film = 'media/Camera-Overlook-Compare.mp4'
        intro = readme.split('## Gallery')[0]
        self.assertTrue(f']({preview})]({film})' in intro, 'Link the synced preview to the full MP4')
        self.assertGreaterEqual(intro.count('](' + film + ')'), 2)
        self.assertEqual(intro.count('](' + preview + ')'), 1)
        gif = ROOT / preview
        self.assertLess(gif.stat().st_size, 10_000_000)
        with gif.open('rb') as stream:
            self.assertEqual(stream.read(6), b'GIF89a')
            self.assertGreaterEqual(int.from_bytes(stream.read(2), 'little'), 760)
        with (ROOT / film).open('rb') as stream:
            self.assertEqual(stream.read(8)[4:], b'ftyp')

    def test_player_continuity(self):
        from json import loads
        model = loads((ROOT / 'drone/player.json').read_text(encoding='utf-8'))
        self.assertEqual(model['source'], '28_PlayerArt')
        self.assertEqual(len(model['parts']), 13)
        for path in ('README.md', 'AGENTS.md', 'drone/README.md', 'skills/camera-techniques/SKILL.md'):
            with self.subTest(document=path):
                self.assertIn('PlayerArt', (ROOT / path).read_text(encoding='utf-8'))
        sheet = (ROOT / 'media/player-reference.png').read_bytes()
        self.assertTrue(sheet.startswith(b'\x89PNG'))
        self.assertGreaterEqual(int.from_bytes(sheet[16:20], 'big'), 1200)

    def test_drone(self):
        self.assertGreater((ROOT / 'examples/Overlook.blend').stat().st_size, 10000)
        html = (ROOT / 'demo/overlook.html').read_text(encoding='utf-8')
        self.assertNotRegex(html, r'(?i)(?:src|href)="https?://')
        for token in ['data-mode="auto"', 'data-mode="sky"', 'data-mode="eyes"', 'data-mode="shoulder"', 'Three.js']:
            self.assertIn(token, html)
        for gif in (ROOT / 'media/gallery').glob('3[78]*.gif'):
            self.assertLess(gif.stat().st_size, 10_000_000)

    def test_links(self):
        for doc in [ROOT / 'README.md', ROOT / 'drone/README.md', *SKILL.rglob('*.md')]:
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
        self.assertEqual(html.count('data:image/jpeg;base64,'), 38)
        clips = sorted((ROOT / 'media/clips').glob('*.mp4'))
        embedded = re.findall(r'data:video/mp4;base64,([A-Za-z0-9+/=]+)', html)
        self.assertEqual(len(embedded), 38)
        for clip, data in zip(clips, embedded):
            with self.subTest(clip=clip.name):
                self.assertEqual(clip.read_bytes(), base64.b64decode(data, validate=True))
        self.assertGreater((ROOT / 'examples/Camera-Techniques.blend').stat().st_size, 0)
        with (ROOT / 'media/Camera-Techniques.mp4').open('rb') as reel:
            self.assertEqual(reel.read(8)[4:], b'ftyp')


if __name__ == '__main__':
    unittest.main()

import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import compare_pack as pack


class IdentityTests(unittest.TestCase):
    def test_scripts_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / 'scripts'
            folder.mkdir()
            (folder / 'recipe.zs').write_text('test')
            self.assertIn('scripts/recipe.zs', pack.inventory(tmp)['files'])

    def test_case_only_is_review_not_add(self):
        old = {'config/Quest.snbt': {'sha1': 'a'}}
        new = {'config/quest.snbt': {'sha1': 'a'}}
        rows = pack.compare(old, new, old)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['status'], 'case_review')
        self.assertEqual(rows[0]['paths']['base'], 'config/Quest.snbt')

    def test_hash_rename_keeps_local_edit(self):
        old = {'mods/1.jar': {'sha1': 'a'}}
        new = {'mods/2.jar': {'sha1': 'a'}}
        local = {'mods/1.jar': {'sha1': 'b'}}
        rows = pack.compare(old, new, local)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['status'], 'rename_review')
        self.assertEqual(rows[0]['content_status'], 'keep_local')

    def test_id_match_across_loaders_is_not_compatibility(self):
        def jar(name, manifest):
            data = io.BytesIO()
            with zipfile.ZipFile(data, 'w') as z:
                z.writestr(name, manifest)
            return pack.fingerprint(data.getvalue(), 'mod.jar')
        old = {'mods/f.jar': jar('fabric.mod.json', '{"id":"same","version":"1"}')}
        new = {'mods/n.jar': jar('META-INF/neoforge.mods.toml', '[[mods]]\nmodId="same"\nversion="2"')}
        rows = pack.compare(old, new, old)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['status'], 'identity_review')
        self.assertEqual(rows[0]['content_status'], 'update_candidate')

    def test_no_inferred_install_for_ambiguous_replacement(self):
        a = {'sha1': 'a'}
        rows = pack.compare({'mods/a.jar': a}, {'mods/b.jar': a, 'mods/c.jar': a}, {})
        self.assertEqual(len(rows), 3)
        self.assertTrue(all(row['status'] == 'ambiguous_review' for row in rows))

    def test_different_domains_and_unchanged_paths_are_not_renames(self):
        a = {'sha1': 'a'}
        rows = pack.compare({'mods/a.jar': a}, {'mods/a.jar': a, 'resourcepacks/a.zip': a}, {})
        self.assertEqual([r['status'] for r in rows], ['keep_local_deletion', 'add_candidate'])

    def test_unresolved_side_is_never_verified(self):
        rows = pack.compare({'mods/a.jar': {'sha1': 'a'}},
                            {'mods/b.jar': {'sha1': 'a', 'unresolved': True}}, {})
        self.assertNotIn('add_candidate', {r['status'] for r in rows})
        self.assertIn('unresolved', {r.get('content_status', r['status']) for r in rows})

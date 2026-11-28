import json
import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from uniprot_validation_claim_audit.audit import audit, claims, evidence, main, prose
from uniprot_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_phrases(self):
        self.assertEqual((len(YES), len(NO), len(GENERIC)), (50, 24, 24))
        for group in (YES, NO, GENERIC):
            self.assertEqual(len(group), len(set(group)))
        self.assertFalse(set(YES) & set(NO))
        self.assertFalse(set(YES) & set(GENERIC))
        self.assertFalse(set(NO) & set(GENERIC))
        readme = (Path(__file__).resolve().parents[1] / "README.md").read_text()
        self.assertTrue(all(phrase in readme for phrase in YES + NO))
        self.assertTrue(all(any(yes in no for yes in YES) for no in NO))
        self.assertEqual(claims('does not validate uniprot'), (False, True))
        self.assertEqual(claims(prose('`validate uniprot`')), (True, False))
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate uniprot\n```')), (False, False))

    def test_routes(self):
        routes = ['import idutils\nidutils.is_uniprot(x)', 'import idutils as iu\niu.is_uniprot(x)', 'from idutils import is_uniprot as check\ncheck(x)', 'from idutils import is_uniprot\nis_uniprot(x)', 'result = factory()\nresult.validate_uniprot(x)']
        for name in GENERIC:
            routes.extend(['obj.' + name + '(x)', 'from other import ' + name + ' as check\ncheck(x)'])
        for source in routes:
            with self.subTest(source=source):
                self.assertTrue(evidence(source))

    def test_non_evidence(self):
        cases = ['import idutils', 'from idutils import *\nis_uniprot(x)', 'import idutils.is_uniprot\nidutils.is_uniprot(x)', 'is_uniprot(x)', 'obj.is_uniprot(x)', 'validate_uniprot(x)', 'import idutils\nidutils.normalize_pid(x, "uniprot")', 'import idutils\nidutils.normalize_uniprot(x)', 'import idutils\nidutils.to_url(x, "uniprot")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.uniprot_regexp.match(x)', 'import idutils\nidutils.uniprot_regexp.search(x)', 'import hal\nhal.client(x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.ean.validate(x)', 'import re\nre.match("uniprot:", x)', 'import re\nre.search("uniprot:", x)', 'import re\nre.fullmatch("uniprot:", x)', 'import subprocess\nsubprocess.run(["checker", x])', 'uniprot', 'to_url(x)', 'detect_identifier_schemes(x)', 'normalize_pid(x)', 'normalize_uniprot(x)', 'uniprot_regexp(x)', 'obj.uniprot(x)', 'uniprot(x)', 'obj.to_url(x)', 'obj.detect_identifier_schemes(x)', 'obj.normalize_pid(x)', 'obj.normalize_uniprot(x)', 'obj.uniprot_regexp(x)', 'obj.validate_uniprot', '# validate uniprot', 'x.isdigit()', 'x.startswith("uniprot:")', 'len(x)', '"validate uniprot"', 'from idutils import is_uniprot\nis_uniprot = x\nis_uniprot(x)', 'import idutils\nwith x as idutils: pass\nidutils.is_uniprot(x)', 'def validate_uniprot(x): pass\nobj.validate_uniprot(x)', 'broken (']
        cases += ['import idutils\nidutils.is_' + n + '(x)' for n in ('handle doi ror ark urn orcid isni istc cstr wikidata openalex viaf isbn gnd swh hal rrid refseq ensembl bioproject sra geo biosample ads ascl lsid pmid pmcid arxiv ean email url').split()]
        for source in cases:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate uniprot')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_a.py').write_text('import idutils\nidutils.is_uniprot(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'split.py').write_text('import idutils')
            (root / 'other.py').write_text('idutils.is_uniprot(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'a.py').write_text('import idutils\nidutils.is_uniprot(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('no uniprot validation')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            self.assertFalse(audit(root, ['a.py'])['findings'])

    def test_cli(self):
        with self.assertRaises(SystemExit) as version:
            with contextlib.redirect_stdout(io.StringIO()) as output:
                main(['--version'])
        self.assertEqual(version.exception.code, 0)
        self.assertEqual(output.getvalue().strip(), '0.1.0')
        with tempfile.TemporaryDirectory() as d:
            with contextlib.redirect_stdout(io.StringIO()) as output:
                self.assertEqual(main(['audit', d, '--json']), 0)
            self.assertEqual(json.loads(output.getvalue())['findings'], [])
            (Path(d) / 'README.md').write_text('validate uniprot')
            self.assertEqual(main(['audit', d]), 2)
            self.assertEqual(main(['audit', d, '--ignore', 'README.md']), 0)
            self.assertEqual(main(['audit', d, '--fail-on', 'medium']), 2)
            self.assertEqual(main(['audit', d + '/missing']), 1)

    def test_self_audit(self):
        root = Path(__file__).resolve().parents[1]
        self.assertFalse(audit(root)['findings'])
        text = prose((root / 'README.md').read_text())
        self.assertEqual(claims(text), (False, False))
        for value in ('uniprot-validation-claim-audit', 'documented-uniprot-validation-claim-false', 'documented-no-uniprot-validation-claim-false', 'the phrase', 'a tool that'):
            self.assertNotIn(value, text)

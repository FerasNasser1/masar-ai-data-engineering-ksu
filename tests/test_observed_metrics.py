"""Publication contract tests; synthetic cases are not execution evidence."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from masar.release_evidence import learner_observed_metrics


class ObservedMetricsTests(unittest.TestCase):
    def report(self):
        def run(i):
            return {'attempt': i, 'status': 'PASSED',
                    'days': [{'day': d, 'metrics': {'test_only': d}} for d in range(1, 6)]}
        return {'status': 'PASSED', 'independent_course_runs': 2, 'results': [run(1), run(2)],
                'host': 'unit test only', 'source_git_revision': 'a' * 40,
                'implementation_sha256': 'b' * 64, 'verified_at_utc': '2026-11-29T00:00:00+00:00'}

    def test_metrics_are_separate_and_tied_to_source(self):
        r = self.report()
        value = learner_observed_metrics(r)
        self.assertEqual(value['days']['day04'], {'test_only': 4})
        self.assertEqual(value['source_git_revision'], r['source_git_revision'])
        self.assertEqual(value['from_attempt'], 1)

    def test_incomplete_or_disagreeing_runs_cannot_generate_metrics(self):
        r = self.report()
        r['results'][0]['days'].pop()
        with self.assertRaises(ValueError):
            learner_observed_metrics(r)
        r = self.report()
        r['results'][1]['days'][3]['metrics']['test_only'] = 99
        with self.assertRaises(ValueError):
            learner_observed_metrics(r)

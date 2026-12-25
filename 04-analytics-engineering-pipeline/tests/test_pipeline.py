import tempfile
import unittest
from pathlib import Path

from pipeline.run_pipeline import run_pipeline


class TestPipeline(unittest.TestCase):
    def test_pipeline_runs_and_quality_tests_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_pipeline(db_path=Path(tmp) / 'warehouse.db', regenerate_data=True)
        self.assertGreater(result['customers'], 0)
        self.assertGreater(result['completed_orders'], 0)
        self.assertTrue(result['all_tests_passed'])
        self.assertEqual(len(result['quality_tests']), 5)


if __name__ == '__main__':
    unittest.main()

import importlib.util
import os
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "Skills" / "skill 03" / "visionport_lifecycle_benchmark.py"
spec = importlib.util.spec_from_file_location("benchmark_under_test", SCRIPT)
benchmark = importlib.util.module_from_spec(spec)
spec.loader.exec_module(benchmark)


class LifecycleChartTests(unittest.TestCase):
    def test_default_chart_has_four_samples(self):
        figure = benchmark.build_benchmark_figure()
        self.assertEqual(len(figure.axes[0].patches), 16)
        self.assertIn("simulated", figure.axes[0].get_title().lower())

    def test_rejects_wrong_length_and_invalid_levels(self):
        for levels in ([1, 2, 3], [1, 1, 4, 8], [0, 2, 4, 8], [1, 2, 3, 4.5]):
            with self.subTest(levels=levels), self.assertRaises(ValueError):
                benchmark.build_benchmark_figure(levels)

    def test_writes_to_new_parent_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "nested" / "figure.png"
            result = benchmark.run_advanced_benchmark(output, show=False)
            self.assertEqual(result, output)
            self.assertGreater(output.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()

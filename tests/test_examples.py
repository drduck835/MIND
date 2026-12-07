"""Small regression tests for the current learning examples."""
import contextlib
import io
import math
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_example(relative_path):
    return runpy.run_path(str(ROOT / relative_path))


class GridworldTests(unittest.TestCase):
    def setUp(self):
        self.grid = load_example("search_algorithms/gridworld.py")

    def test_valid_move(self):
        self.assertEqual(self.grid["move"]((2, 3), "a"), (2, 2))

    def test_rejects_invalid_moves(self):
        move = self.grid["move"]
        for position, direction in [((2, 2), "a"), ((0, 2), "w"), ((2, 3), "x")]:
            with self.subTest(position=position, direction=direction):
                self.assertEqual(move(position, direction), position)

    def test_render_without_path(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.grid["render"]()
        self.assertEqual(len(output.getvalue().splitlines()), 5)


class RegressionTests(unittest.TestCase):
    def test_initial_mse(self):
        example = load_example("machine_learning/linear_regression.py")
        expected = sum((actual - value) ** 2 for value, actual in zip(example["x"], example["y"])) / len(example["x"])
        self.assertAlmostEqual(example["calculate_mse"](1, 0), expected)

    def test_training_reduces_loss(self):
        with contextlib.redirect_stdout(io.StringIO()):
            example = runpy.run_path(str(ROOT / "machine_learning/linear_regression.py"), run_name="__main__")
        loss = example["calculate_mse"]
        self.assertLess(loss(example["w"], example["b"]), loss(1, 0))


class ClassificationTests(unittest.TestCase):
    def setUp(self):
        self.example = load_example("machine_learning/logistic_regression.py")

    def test_sigmoid_and_cross_entropy(self):
        self.assertAlmostEqual(self.example["sigmoid"](0), 0.5)
        self.assertAlmostEqual(self.example["binary_cross_entropy"](1, 0.5), math.log(2))

    def test_evaluation(self):
        evaluate = self.example["evaluate_predictions"]
        matches, accuracy = evaluate([0, 1, 1], [0.1, 0.5, 0.2], 0.5)
        self.assertEqual(matches, [True, True, False])
        self.assertAlmostEqual(accuracy, 200 / 3)

    def test_invalid_inputs(self):
        evaluate = self.example["evaluate_predictions"]
        for labels, probabilities, threshold in [
            ([], [], 0.5), ([0, 1], [0.1], 0.5),
            ([2], [0.8], 0.5), ([0], [1.2], 0.5), ([0], [0.1], 2),
        ]:
            with self.subTest(labels=labels, probabilities=probabilities, threshold=threshold):
                with self.assertRaises(ValueError):
                    evaluate(labels, probabilities, threshold)

    def test_training_reduces_loss(self):
        with contextlib.redirect_stdout(io.StringIO()):
            example = runpy.run_path(str(ROOT / "machine_learning/logistic_regression.py"), run_name="__main__")
        self.assertLess(example["final_loss"], example["initial_loss"])


if __name__ == "__main__":
    unittest.main()

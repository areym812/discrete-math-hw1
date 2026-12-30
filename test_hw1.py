import unittest
from sets import check, parse, powerset, subset, size
from ventilation import controller, smoke
from regions import regions

class TestHW1(unittest.TestCase):
    def test_masks(self):
        self.assertEqual(set(powerset(5)), {0, 1, 4, 5})
        self.assertTrue(subset(1, 5))
        self.assertEqual(size(5), 2)

    def test_parser(self):
        with self.assertRaises(ValueError):
            parse("A)")

    def test_distributivity(self):
        eq = "A∩(B∪C)=(A∩B)∪(A∩C)"
        self.assertEqual(check(eq, 3), (True, 512, None))
        self.assertEqual(check(eq, 3, True), (True, 8, None))

    def test_counterexample(self):
        self.assertEqual(check("A∖B=A", 3)[2], {"A": {1}, "B": {1}})

    def test_methods(self):
        for eq in ["¬(A∪B)=¬A∩¬B", "¬(A∩B)=¬A∪¬B", "¬¬A=A", "A△B=B△A"]:
            for fast in [False, True]:
                self.assertTrue(check(eq, 3, fast)[0])
                self.assertFalse(check("(A∖B)∖C=A∖(B∖C)", 3, fast)[0])

    def test_interpolation(self):
        self.assertAlmostEqual(smoke(0.8), 0.8)

    def test_controller(self):
        for x, mean, peak in [(0.1, 23.33, 10), (0.9, 71.33, 90)]:
            result = controller(x)
            self.assertAlmostEqual(result[1], mean, places=2)
            self.assertEqual(result[2], peak)
        with self.assertRaises(ValueError):
            controller(2)

    def test_regions(self):
        rows = list(regions(20, 24, 22, 13, 12, 14, 60))
        self.assertEqual([r[6] for r in rows], list(range(5, 13)))
        for row in rows:
            a,b,c,p,q,r,t,_ = row
            self.assertEqual(sum(row), 60)
            self.assertGreaterEqual(min(row), 0)
            self.assertEqual((a+p+q+t,b+p+r+t,c+q+r+t), (20,24,22))
            self.assertEqual((p+t,q+t,r+t), (13,12,14))

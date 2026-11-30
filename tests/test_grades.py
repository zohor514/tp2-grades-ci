import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from grades import average, clean_grades, max_grade, mention


class TestGrades(unittest.TestCase):
    def test_clean_grades(self):
        self.assertEqual(clean_grades([12, -3, 25, "15", 10.5, 0, 20, True]), [12, 10.5, 0, 20])
        self.assertEqual(clean_grades([]), [])

    def test_average(self):
        self.assertIsNone(average([]))
        self.assertEqual(average([10, 14]), 12.0)

    def test_mention(self):
        self.assertEqual(mention(None), "Aucune note")
        self.assertEqual(mention(9.99), "Insuffisant")
        self.assertEqual(mention(10), "Moyen")
        self.assertEqual(mention(13.99), "Moyen")
        self.assertEqual(mention(14), "Bien")


if __name__ == "__main__":
    unittest.main()

def test_max_grade(self):
    self.assertIsNone(max_grade([]))
    self.assertEqual(max_grade([12, 18.5, 9, 20]), 20)
    self.assertEqual(max_grade([-5]), -5)
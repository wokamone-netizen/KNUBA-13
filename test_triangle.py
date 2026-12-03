import unittest
from triangle import Triangle


class TestTriangleCreation(unittest.TestCase):
    """Тести створення об'єкта Triangle та обробки помилок."""

    def test_create_triangle(self):
        """Перевірка, що сторони зберігаються правильно."""
        t = Triangle(3, 4, 5)
        self.assertEqual((t.a, t.b, t.c), (3, 4, 5))
        self.assertIsInstance(t, Triangle)

    def test_float_sides(self):
        """Перевірка створення трикутника з дробовими сторонами."""
        t = Triangle(1.5, 2.5, 3.5)
        self.assertIsNotNone(t)

    def test_zero_side(self):
        """Нульова сторона викликає ValueError."""
        with self.assertRaises(ValueError):
            Triangle(0, 4, 5)

    def test_negative_side(self):
        """Від'ємна сторона викликає ValueError."""
        with self.assertRaises(ValueError):
            Triangle(-3, 4, 5)

    def test_triangle_inequality(self):
        """Сторони, що не утворюють трикутник, викликають ValueError."""
        with self.assertRaisesRegex(ValueError, "нерівність"):
            Triangle(1, 2, 10)

    def test_degenerate_triangle(self):
        """Вироджений трикутник (a + b = c) не допускається."""
        self.assertRaises(ValueError, Triangle, 1, 2, 3)

    def test_string_side(self):
        """Нечислова сторона викликає TypeError."""
        with self.assertRaises(TypeError):
            Triangle("3", 4, 5)

    def test_none_side(self):
        """Значення None викликає TypeError."""
        with self.assertRaises(TypeError):
            Triangle(3, None, 5)

    def test_str(self):
        """Перевірка текстового представлення."""
        self.assertEqual(str(Triangle(3, 4, 5)), "Triangle(3, 4, 5)")


class TestTriangleCalculations(unittest.TestCase):
    """Тести обчислення периметра та площі."""

    def setUp(self):
        """Fixture: створює трикутники перед кожним тестом."""
        self.right = Triangle(3, 4, 5)
        self.equilateral = Triangle(2, 2, 2)
        self.isosceles = Triangle(5, 5, 6)
        self.scalene = Triangle(7, 8, 9)

    def test_perimeter_right(self):
        """Периметр прямокутного трикутника 3-4-5."""
        self.assertEqual(self.right.get_perimeter(), 12)

    def test_perimeter_equilateral(self):
        """Периметр рівностороннього трикутника."""
        self.assertEqual(self.equilateral.get_perimeter(), 6)

    def test_perimeter_float(self):
        """Периметр з дробовими сторонами."""
        self.assertAlmostEqual(Triangle(0.1, 0.2, 0.25).get_perimeter(), 0.55)

    def test_area_right(self):
        """Площа трикутника 3-4-5 дорівнює 6."""
        self.assertAlmostEqual(self.right.get_area(), 6.0)

    def test_area_equilateral(self):
        """Площа рівностороннього трикутника: a^2 * sqrt(3) / 4."""
        self.assertAlmostEqual(self.equilateral.get_area(), 3 ** 0.5)

    def test_area_isosceles(self):
        """Площа рівнобедреного трикутника 5-5-6 дорівнює 12."""
        self.assertAlmostEqual(self.isosceles.get_area(), 12.0)

    def test_area_scalene(self):
        """Площа різностороннього трикутника 7-8-9."""
        self.assertAlmostEqual(self.scalene.get_area(), 26.8328, places=4)

    def test_area_positive(self):
        """Площа будь-якого коректного трикутника більша за нуль."""
        for t in (self.right, self.equilateral, self.isosceles, self.scalene):
            with self.subTest(triangle=str(t)):
                self.assertGreater(t.get_area(), 0)


class TestTriangleTypes(unittest.TestCase):
    """Тести визначення типу трикутника."""

    def test_equilateral(self):
        """Рівносторонній трикутник."""
        t = Triangle(4, 4, 4)
        self.assertTrue(t.is_equilateral())
        self.assertTrue(t.is_isosceles())
        self.assertEqual(t.get_type(), "рівносторонній")

    def test_isosceles(self):
        """Рівнобедрений трикутник."""
        t = Triangle(5, 5, 8)
        self.assertFalse(t.is_equilateral())
        self.assertTrue(t.is_isosceles())
        self.assertEqual(t.get_type(), "рівнобедрений")

    def test_scalene(self):
        """Різносторонній трикутник."""
        t = Triangle(4, 5, 6)
        self.assertFalse(t.is_isosceles())
        self.assertEqual(t.get_type(), "різносторонній")

    def test_right(self):
        """Прямокутні трикутники (порядок сторін не важливий)."""
        for sides in ((3, 4, 5), (5, 3, 4), (6, 8, 10), (5, 12, 13)):
            with self.subTest(sides=sides):
                self.assertTrue(Triangle(*sides).is_right())

    def test_not_right(self):
        """Непрямокутний трикутник."""
        self.assertFalse(Triangle(4, 5, 6).is_right())

    def test_type_in_allowed(self):
        """Метод get_type повертає одне з допустимих значень."""
        allowed = ["рівносторонній", "рівнобедрений", "різносторонній"]
        self.assertIn(Triangle(7, 8, 9).get_type(), allowed)


def suite():
    """Формує тестовий набір з усіх груп тестів."""
    loader = unittest.TestLoader()
    test_suite = unittest.TestSuite()
    test_suite.addTests(loader.loadTestsFromTestCase(TestTriangleCreation))
    test_suite.addTests(loader.loadTestsFromTestCase(TestTriangleCalculations))
    test_suite.addTests(loader.loadTestsFromTestCase(TestTriangleTypes))
    return test_suite


if __name__ == "__main__":
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite())

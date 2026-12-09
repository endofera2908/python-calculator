import unittest
from main import add, subtract, multiply, divide, calculate_average


class TestCalculator(unittest.TestCase):
    """Набор модульных тестов для функций консольного калькулятора."""

    def test_add(self):
        """Проверка сложения положительных и отрицательных чисел."""
        self.assertEqual(add(10, 5), 15)
        self.assertEqual(add(-3, 3), 0)

    def test_subtract(self):
        """Проверка вычитания чисел."""
        self.assertEqual(subtract(10, 4), 6)
        self.assertAlmostEqual(subtract(5.5, 2.2), 3.3)

    def test_multiply(self):
        """Проверка умножения чисел."""
        self.assertEqual(multiply(6, 7), 42)
        self.assertEqual(multiply(10, 0), 0)

    def test_divide_normal(self):
        """Проверка корректного деления двух чисел."""
        self.assertEqual(divide(15, 3), 5.0)
        self.assertEqual(divide(7, 2), 3.5)

    def test_calculate_average_normal(self):
        """Проверка вычисления среднего арифметического для списка чисел."""
        self.assertEqual(calculate_average([10, 20, 30, 40]), 25.0)
        self.assertEqual(calculate_average([5]), 5.0)

    def test_divide_by_zero(self):
        """Проверка выброса исключения ZeroDivisionError при делении на ноль."""
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_calculate_average_empty_list(self):
        """Проверка выброса исключения ValueError при пустом списке."""
        with self.assertRaises(ValueError):
            calculate_average([])


if __name__ == "__main__":
    unittest.main()

import math


class Triangle:
    """Клас, що представляє трикутник, заданий довжинами трьох сторін."""

    def __init__(self, a, b, c):
        """
        Конструктор класу Triangle.

        Args:
            a, b, c: Довжини сторін трикутника (додатні числа).

        Raises:
            TypeError: Якщо сторона не є числом.
            ValueError: Якщо сторона не додатна або не виконується
                нерівність трикутника.
        """
        for side in (a, b, c):
            if isinstance(side, bool) or not isinstance(side, (int, float)):
                raise TypeError("Довжина сторони повинна бути числом.")
            if side <= 0:
                raise ValueError("Довжина сторони повинна бути додатною.")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Сторони не задовольняють нерівність трикутника.")
        self.a = a
        self.b = b
        self.c = c

    def get_perimeter(self):
        """
        Повертає периметр трикутника.

        Returns:
            Сума довжин трьох сторін.
        """
        return self.a + self.b + self.c

    def get_area(self):
        """
        Повертає площу трикутника за формулою Герона.

        Returns:
            Площа трикутника.
        """
        p = self.get_perimeter() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

    def is_equilateral(self):
        """Повертає True, якщо всі сторони рівні (рівносторонній)."""
        return math.isclose(self.a, self.b) and math.isclose(self.b, self.c)

    def is_isosceles(self):
        """Повертає True, якщо хоча б дві сторони рівні (рівнобедрений)."""
        return (math.isclose(self.a, self.b) or math.isclose(self.b, self.c)
                or math.isclose(self.a, self.c))

    def is_right(self):
        """Повертає True, якщо трикутник прямокутний (теорема Піфагора)."""
        x, y, z = sorted((self.a, self.b, self.c))
        return math.isclose(x * x + y * y, z * z)

    def get_type(self):
        """
        Визначає тип трикутника за сторонами.

        Returns:
            Рядок: "рівносторонній", "рівнобедрений" або "різносторонній".
        """
        if self.is_equilateral():
            return "рівносторонній"
        if self.is_isosceles():
            return "рівнобедрений"
        return "різносторонній"

    def __str__(self):
        """Повертає текстове представлення трикутника."""
        return f"Triangle({self.a}, {self.b}, {self.c})"

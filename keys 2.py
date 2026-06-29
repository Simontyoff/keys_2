class ArrayAnalyzer:
    """Класс для анализа одномерного массива."""

    def __init__(self, array: list[float]):
        """
        Инициализация анализатора массивом.

        Args:
            array: одномерный массив числовых элементов.
        """
        if not isinstance(array, list):
            raise TypeError("Ожидается список (list).")
        self._array = array

    @property
    def array(self) -> list[float]:
        return list(self._array)  # возвращаем копию

    @property
    def size(self) -> int:
        return len(self._array)

    def count_and_product_above(self, threshold: float) -> dict:
        """
        Находит количество элементов, больших заданного порога,
        и их произведение.

        Args:
            threshold: число B (пороговое значение).

        Returns:
            dict с ключами:
                'count'   — количество элементов > B,
                'product' — произведение этих элементов (1, если count == 0),
                'found'   — True, если найден хотя бы один элемент.
        """
        if not isinstance(threshold, (int, float)):
            raise TypeError("Порог B должен быть числом.")

        count = 0
        product = 1.0

        for element in self._array:
            if element > threshold:
                count += 1
                product *= element

        return {
            "count": count,
            "product": product if count > 0 else None,
            "found": count > 0
        }


def main():
    """Главная функция — интерактивный ввод и вывод результата."""
    try:
        # --- Ввод размера массива ---
        n = int(input("Введите размер массива N: "))
        if n <= 0:
            print("Ошибка: размер массива должен быть положительным числом.")
            return

        # --- Ввод элементов массива ---
        print(f"Введите {n} элементов массива через пробел:")
        raw = input().split()
        if len(raw) != n:
            print(f"Ошибка: ожидалось {n} элементов, получено {len(raw)}.")
            return
        a = [float(x) for x in raw]

        # --- Ввод числа B ---
        b = float(input("Введите число B: "))

        # --- Обработка ---
        analyzer = ArrayAnalyzer(a)
        result = analyzer.count_and_product_above(b)

        # --- Вывод ---
        if result["found"]:
            print(f"\nКоличество элементов > {b}: {result['count']}")
            print(f"Их произведение: {result['product']}")
        else:
            print(f"\nЭлементов, больших {b}, не найдено.")

    except ValueError:
        print("Ошибка: введите корректные числовые значения.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
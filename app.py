from shapes.factory import ShapeFactory


class TerminalApp:
    MENU = """
================================
       TERMINAL SHAPE DRAWER
================================
1. Square
2. Rectangle
3. Right Triangle
4. Inverted Right Triangle
5. Pyramid
6. Diamond
7. Hollow Square
8. Hollow Rectangle
0. Exit
"""

    def run(self) -> None:
        print("Welcome to Terminal Shape Drawer!")
        while True:
            print(self.MENU)
            choice = input("Select a shape: ").strip()

            if choice == "0":
                print("Goodbye!")
                return

            if choice not in {str(number) for number in range(1, 9)}:
                print("Invalid selection. Choose a number from 0 to 8.\n")
                continue

            try:
                dimensions = self._get_dimensions(choice)
                shape = ShapeFactory.create(choice, dimensions)
                print("\n" + shape.draw() + "\n")
                print("Shape drawn successfully!\n")
            except (ValueError, TypeError) as error:
                print(f"Input error: {error}\n")
            except (EOFError, KeyboardInterrupt):
                print("\nInput cancelled. Returning to the menu.\n")

    @staticmethod
    def _read_dimension(prompt: str) -> int:
        raw_value = input(prompt).strip()
        try:
            return int(raw_value)
        except ValueError as error:
            raise ValueError("Please enter a whole number.") from error

    def _get_dimensions(self, choice: str) -> tuple[int, ...]:
        if choice in {"1", "7"}:
            return (self._read_dimension("Enter size: "),)
        if choice in {"2", "8"}:
            width = self._read_dimension("Enter width: ")
            height = self._read_dimension("Enter height: ")
            return width, height
        if choice in {"3", "4", "5"}:
            return (self._read_dimension("Enter height: "),)
        return (self._read_dimension("Enter radius: "),)


if __name__ == "__main__":
    TerminalApp().run()

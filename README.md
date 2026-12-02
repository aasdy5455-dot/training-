# Terminal Shape Drawer

An interactive Python command-line program that renders geometric shapes with `*`.
The project demonstrates abstraction, inheritance, encapsulation, and polymorphism.

## Requirements

- Python 3.10 or newer
- No third-party dependencies

## Run

From the project directory:

```bash
python app.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Available shapes

1. Square
2. Rectangle
3. Right triangle
4. Inverted right triangle
5. Pyramid
6. Diamond
7. Hollow square
8. Hollow rectangle

Dimensions must be positive integers. To keep terminal output manageable, each
dimension is limited to 100.

## Project structure

```text
terminal_shape_drawer/
├── app.py
├── README.md
├── shapes/
│   ├── __init__.py
│   ├── base.py
│   ├── basic.py
│   └── factory.py
└── tests/
    └── test_shapes.py
```

## OOP design

- **Abstraction:** `Shape` is an abstract base class. It requires concrete shapes
  to implement `draw()`.
- **Inheritance:** All eight shape classes inherit from `Shape`.
- **Encapsulation:** Shape dimensions and the drawing symbol are stored in
  underscore-prefixed attributes and exposed through read-only properties.
  Constructor validation prevents invalid dimensions.
- **Polymorphism:** The application calls `draw()` without needing to know the
  concrete shape type. Each class supplies its own implementation.
- **Factory pattern:** `ShapeFactory` centralizes object creation based on the
  menu selection.

## Design notes

Rendering logic is kept inside each shape class. `TerminalApp` is responsible
only for the user interface, input collection, and displaying results.

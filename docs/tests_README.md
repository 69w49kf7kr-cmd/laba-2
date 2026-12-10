# Тесты фигур

Тесты в `tests.py` написаны на `unittest`. Всего 16 тестов, по 4 на фигуру.

`assertEqual` проверяет точное равенство. `assertAlmostEqual` используется в тестах круга, где вычисления с `math.pi` могут дать небольшую погрешность.

### Запуск из корня репозитория

```bash
python3 -m unittest -v tests
```

Можно запустить тесты одной фигуры, например квадрата:

```bash
python3 -m unittest -v tests.SquareTestCase
```

---

## Circle

Класс тестов — `CircleTestCase`.

#### Area

***Тест:*** `test_area`

***Формула:*** `S = πr²`

***Принимает:*** r — **int** — радиус круга, 5

***Пример:*** `area(5) = 25 * math.pi`

```python
def test_area (self):
    res = circ_area(5)
    self.assertAlmostEqual (res, 25 * math.pi)
```

#### Perimeter

***Тест:*** `test_per`

***Формула:*** `P = 2πr`

***Принимает:*** r — **int** — радиус круга, 5

***Пример:*** `perimeter(5) = 10 * math.pi`

```python
def test_per(self):
    res = circ_per(5)
    self.assertAlmostEqual(res, 2 * math.pi * 5)
```

#### Area и Perimeter с дробным радиусом

***Тест:*** `test_aoaao`

***Формула:*** `S = πr²`, `P = 2πr`

***Принимает:*** r — **float** — радиус круга, 4.5

***Пример:*** `area(4.5) = 20.25 * math.pi`, `perimeter(4.5) = 9 * math.pi`

```python
def test_aoaao(self):
    self.assertAlmostEqual(circ_area(4.5), 20.25 * math.pi)
    self.assertAlmostEqual(circ_per(4.5), 9 * math.pi)
```

#### Area и Perimeter при нулевом радиусе

***Тест:*** `test_zero`

***Формула:*** `S = πr²`, `P = 2πr`

***Принимает:*** r — **int** — радиус круга, 0

***Пример:*** `area(0) = 0`, `perimeter(0) = 0`

```python
def test_zero(self):
    self.assertEqual(circ_area(0), 0)
    self.assertEqual(circ_per(0), 0)
```

---

## Square

Класс тестов — `SquareTestCase`.

#### Area

***Тест:*** `test_area`

***Формула:*** `S = a²`

***Принимает:*** a — **int** — сторона квадрата, 5

***Пример:*** `area(5) = 25`

```python
def test_area (self):
    res = sq_area(5)
    self.assertEqual (res, 25)
```

#### Perimeter

***Тест:*** `test_per`

***Формула:*** `P = 4a`

***Принимает:*** a — **int** — сторона квадрата, 5

***Пример:*** `perimeter(5) = 20`

```python
def test_per(self):
    res = sq_per(5)
    self.assertEqual(res, 20)
```

#### Area и Perimeter с дробной стороной

***Тест:*** `test_aoaao`

***Формула:*** `S = a²`, `P = 4a`

***Принимает:*** a — **float** — сторона квадрата, 4.5

***Пример:*** `area(4.5) = 20.25`, `perimeter(4.5) = 18`

```python
def test_aoaao(self):
    self.assertEqual(sq_area(4.5), 20.25)
    self.assertEqual(sq_per(4.5), 18)
```

#### Area и Perimeter при нулевой стороне

***Тест:*** `test_zero`

***Формула:*** `S = a²`, `P = 4a`

***Принимает:*** a — **int** — сторона квадрата, 0

***Пример:*** `area(0) = 0`, `perimeter(0) = 0`

```python
def test_zero(self):
    self.assertEqual(sq_area(0), 0)
    self.assertEqual(sq_per(0), 0)
```

---

## Rectangle

Класс тестов — `RectangleTestCase`.

#### Area

***Тест:*** `test_area`

***Формула:*** `S = a · b`

***Принимает:*** a — **int** — первая сторона, 5

***Принимает:*** b — **int** — вторая сторона, 10

***Пример:*** `area(5, 10) = 50`

```python
def test_area (self):
    res = rec_area(5, 10)
    self.assertEqual (res, 50)
```

#### Perimeter

***Тест:*** `test_per`

***Формула:*** `P = 2(a + b)`

***Принимает:*** a — **int** — первая сторона, 5

***Принимает:*** b — **int** — вторая сторона, 10

***Пример:*** `perimeter(5, 10) = 30`

```python
def test_per(self):
    res = rec_per(5, 10)
    self.assertEqual(res, 30)
```

#### Area и Perimeter с дробной стороной

***Тест:*** `test_aoaao`

***Формула:*** `S = a · b`, `P = 2(a + b)`

***Принимает:*** a — **int** — первая сторона, 9

***Принимает:*** b — **float** — вторая сторона, 13.5

***Пример:*** `area(9, 13.5) = 121.5`, `perimeter(9, 13.5) = 45`

```python
def test_aoaao(self):
    self.assertEqual(rec_area(9, 13.5), 121.5)
    self.assertEqual(rec_per(9, 13.5), 45)
```

#### Area и Perimeter при нулевой стороне

***Тест:*** `test_zero`

***Формула:*** `S = a · b`, `P = 2(a + b)`

***Принимает:*** a и b — **int** — стороны прямоугольника. Одну сторону задаём равной 0, вторую равной 5. Проверяем оба порядка аргументов.

***Пример:*** `area(0, 5) = 0`, `area(5, 0) = 0`, `perimeter(0, 5) = 10`, `perimeter(5, 0) = 10`

```python
def test_zero(self):
    self.assertEqual(rec_area(0, 5), 0)
    self.assertEqual(rec_area(5, 0), 0)
    self.assertEqual(rec_per(0, 5), 10)
    self.assertEqual(rec_per(5, 0), 10)
```

---

## Triangle

Класс тестов — `TriangleTestCase`.

#### Area

***Тест:*** `test_area`

***Формула:*** `S = 0.5 · a · h`

***Принимает:*** a — **int** — основание, 10

***Принимает:*** h — **int** — высота, 5

***Пример:*** `area(10, 5) = 25`

```python
def test_area (self):
    res = tr_area(10, 5)
    self.assertEqual (res, 1/2 * 10 * 5)
```

#### Perimeter

***Тест:*** `test_per`

***Формула:*** `P = a + b + c`

***Принимает:*** a, b и c — **int** — стороны треугольника, 3, 4 и 5

***Пример:*** `perimeter(3, 4, 5) = 12`

```python
def test_per(self):
    res = tr_per(3, 4, 5)
    self.assertEqual(res, 12)
```

#### Area и Perimeter с дробными сторонами

***Тест:*** `test_aoaao`

***Формула:*** `S = 0.5 · a · h`, `P = a + b + c`

***Принимает:*** a — **float** — основание, 13.5

***Принимает:*** h — **int** — высота, 18

***Принимает:*** Для периметра передаём три стороны: a = 13.5, b = 18, c = 22.5.

***Пример:*** `area(13.5, 18) = 121.5`, `perimeter(13.5, 18, 22.5) = 54`

```python
def test_aoaao(self):
    self.assertEqual(tr_area(13.5, 18), 121.5)
    self.assertEqual(tr_per(13.5, 18, 22.5), 54)
```

#### Area и Perimeter при нулевом размере

***Тест:*** `test_wrong`

***Формула:*** `S = 0.5 · a · h`, `P = a + b + c`

***Принимает:*** a и h — **int** — основание и высота. Одно значение равно 0, другое равно 4.

***Принимает:*** a, b и c — **int** — стороны для расчёта периметра, 0, 4 и 4. Функция складывает эти значения и возвращает 8.

***Пример:*** `area(4, 0) = 0`, `area(0, 4) = 0`, `perimeter(0, 4, 4) = 8`

```python
def test_wrong(self):
    self.assertEqual(tr_area(4, 0), 0)
    self.assertEqual(tr_area(0, 4), 0)
    self.assertEqual(tr_per(0, 4, 4), 8)
```

# Документация

Модуль `converter.py`:

| Функция | Что делает |
|---|---|
| `celsius_to_fahrenheit(c)` | Цельсий в Фаренгейт |
| `fahrenheit_to_celsius(f)` | Фаренгейт в Цельсий |
| `celsius_to_kelvin(c)` | Цельсий в Кельвины |

Пример:

```python
from converter import celsius_to_fahrenheit
print(celsius_to_fahrenheit(36.6))  # 97.88
```

HTML-документация собирается в CI из docstring'ов (`pydoc`) и лежит в артефакте `docs`.

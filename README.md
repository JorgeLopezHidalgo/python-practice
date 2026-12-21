# 🐍 Python Practice

The exercises I wrote while learning Python, from the basics to intermediate concepts and computer vision. This repo shows the **practice behind my projects**: each folder is one step of the path.

For finished projects, see [investment-simulator](https://github.com/JorgeLopezHidalgo/investment-simulator) and [hikvision-camera-monitor](https://github.com/JorgeLopezHidalgo/hikvision-camera-monitor).

## Learning path

| Folder | Topics |
|---|---|
| [`01-fundamentals`](01-fundamentals) | Variables, operators, strings, lists, tuples, sets, dictionaries, conditionals, loops, `match`, functions, lambdas, list comprehensions, exceptions, first classes |
| [`02-exercises`](02-exercises) | Numbered practice problems (21–33): number games, string manipulation, small algorithms |
| [`03-oop`](03-oop) | Object-oriented programming: a small library system with classes and `__str__` |
| [`04-modules`](04-modules) | Splitting code into modules and importing them |
| [`05-file-handling`](05-file-handling) | Reading and writing files; **file organizer** that sorts a folder into subfolders by file type |
| [`06-intermediate`](06-intermediate) | Coffee-machine order system split into modules; f-strings, type hints, docstrings, `map`/`filter`/`enumerate`, custom exceptions and a NewsAPI client with retries |
| [`07-computer-vision`](07-computer-vision) | OpenCV (2024): live capture from an **ESP32-CAM** over Wi-Fi, real-time processing, cropping, brightness and drawing on images |

## Running the examples

```bash
python 01-fundamentals/palindromo.py
python 05-file-handling/file-organizer/main.py
```

The NewsAPI client reads its key from an environment variable: `export NEWS_API_KEY=your_key`. Computer-vision scripts need `pip install opencv-python numpy`.

> Code comments and prompts are mostly in Spanish, my native language.

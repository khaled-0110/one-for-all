# 🛠️ All-in-One Multi-Tool CLI

A robust, interactive command-line utility built in Python featuring 7 custom converters and calculators. Designed with input validation, graceful error handling, and intuitive step-back menu navigation.

---

## ✨ Features

- 🧮 **Simple Calculator:** Performs addition, subtraction, multiplication, and division with zero-division protection.
- 🌡️ **Temperature Converter:** Converts between Celsius and Fahrenheit.
- 📏 **Distance Converter:** Handles conversions across Centimetres, Metres, and Kilometres.
- ⚖️ **Weight Converter:** Supports Grams, Kilograms, and Tons.
- ⏱️ **Time Converter:** Converts Hours to Minutes.
- 💱 **Currency Converter:** Calculates exchanges between USD, EGP, EUR, and BTC.
- 💾 **Data Storage Converter:** Converts between Bytes, KB, MB, GB, and TB (1024 base).
- 🛡️ **Robust Validation:** Uses custom validation logic to reject invalid input strings without crashing the program.

---

## 🚀 Getting Started

### Prerequisites
- [Python 3.x](https://www.python.org/downloads/) installed on your machine.
- No external dependencies required! (Uses standard Python modules).

### How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR-USERNAME/multi-tool-cli.git](https://github.com/YOUR-USERNAME/multi-tool-cli.git)

```

2. **Navigate into the directory:**
```bash
cd multi-tool-cli

```


3. **Run the application:**
```bash
python main.py

```



---

## 🕹️ Usage Example

```text
====================
Welcome to the one for all multi-tool.
====================
choose a function from 1-8:
====================
1- Calculator.
2- Temperature converter.
...
8- Exit

```

* Enter any number from **1 to 7** to enter a specific tool.
* Type `'back'` during any numeric input prompt to return to the tool's choice menu.
* Select **8** from the main menu to quit.

```

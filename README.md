# Python Learning Journey

I am **Islam Aliyev**, a Python learner based in Dubai. I am building a foundation in programming and data analysis on the way to machine learning engineering, and I am also interested in business automation — CRM bots, AI voice receptionists, lead-routing workflows, and AI search optimization (GEO) for local businesses.

This repository holds the practice programs and data projects I completed while learning Python.

## Contents

- [Level 1 — Python fundamentals](#level-1--python-fundamentals)
- [Level 2 — Data analysis with pandas](#level-2--data-analysis-with-pandas)
- [Skills](#skills)
- [How to run](#how-to-run)
- [Roadmap](ROADMAP.md)

## Level 1 — Python fundamentals

Practice programs covering input, conditions, loops, functions, and files:

| Program | Description |
| --- | --- |
| [even_odd.py](level-1/exercises/even_odd.py) | Checks whether a number is even or odd |
| [calculator.py](level-1/exercises/calculator.py) | Two-number calculator with `+`, `-`, `*`, `/` and divide-by-zero handling |
| [fibonacci.py](level-1/exercises/fibonacci.py) | Prints the Fibonacci sequence up to a given number |
| [factorial.py](level-1/exercises/factorial.py) | Computes a factorial with a loop |
| [prime_check.py](level-1/exercises/prime_check.py) | Tests whether a number is prime |
| [palindrome.py](level-1/exercises/palindrome.py) | Checks if a word or sentence is a palindrome |
| [word_frequency.py](level-1/exercises/word_frequency.py) | Counts how often each word appears in a paragraph |
| [student_grade_report.py](level-1/exercises/student_grade_report.py) | Totals marks for five subjects and assigns a grade |
| [guess_the_number.py](level-1/exercises/guess_the_number.py) | Number-guessing game with too-high / too-low hints |
| [file_word_character_count.py](level-1/exercises/file_word_character_count.py) | Counts words and characters in a text file and saves the result |
| [banking_system.py](level-1/exercises/banking_system.py) | Menu-driven deposit, withdraw, and balance program |

## Level 2 — Data analysis with pandas

### Project 1 — Excel price update and chart

Reads a fruit sales spreadsheet, adds a **New Price** column (Sale increased by 7%), saves the updated Excel file, and plots Sale vs New Price.

```bash
python level-2/project-1-excel-chart/update_prices.py
```

![Sale vs New Price](level-2/project-1-excel-chart/sale_new_price_chart.png)

### Project 2 — Sales data analysis

Analyzes a 2,823-row sales dataset: totals, averages, sales by country and product line, and monthly trends. The script answers the mini-project questions and saves charts.

```bash
python level-2/project-2-sales-analysis/sales_analysis.py
```

![Sales by Country](level-2/project-2-sales-analysis/sales_by_country.png)

![Sales by Product Line](level-2/project-2-sales-analysis/sales_by_product_line.png)

![Monthly Sales Trend](level-2/project-2-sales-analysis/monthly_sales_trend.png)

On this dataset, the United States has the highest sales, Ireland the lowest, Classic Cars is the top product line, and November is the strongest month.

## Skills

- Python (variables, strings, lists, dictionaries, conditionals, loops, functions, files)
- pandas (read Excel/CSV, groupby, describe, new columns)
- matplotlib (line, bar, and pie charts)
- Excel and CSV data handling
- Git and GitHub

## How to run

```bash
git clone https://github.com/therealgame33/python-learning-journey.git
cd python-learning-journey
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Then run any script, for example:

```bash
python level-1/exercises/fibonacci.py
python level-1/exercises/calculator.py
python level-2/project-1-excel-chart/update_prices.py
python level-2/project-2-sales-analysis/sales_analysis.py
```

For `file_word_character_count.py`, you can use the included sample file:

```bash
cd level-1/exercises
python file_word_character_count.py
# When prompted, enter: sample.txt
```

See [ROADMAP.md](ROADMAP.md) for what I have completed and what I plan to learn next.

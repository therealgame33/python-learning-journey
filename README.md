# Learning Python in Dubai 👋

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![matplotlib](https://img.shields.io/badge/matplotlib-11557c?style=flat-square&logo=python&logoColor=white)
![Learning in public](https://img.shields.io/badge/learning-in%20public-ff69b4?style=flat-square)

Hi, I'm **Islam**. I'm learning Python in Dubai alongside my work in real estate and design. I speak 5 languages, and my goal is to become an ML engineer — and to build automation tools that help local businesses.

This repo is my practice space. I'm proud of these first projects, and I'll keep adding more as I go.

```
🐍  Level 1 — Python basics     ██████████  done
📊  Level 2 — pandas & charts   ██████████  done
🚀  What's next                 ██░░░░░░░░  just getting started
```

## 🐍 Level 1 — Practice programs

Little programs I wrote while learning the basics:

| Program | The fun part |
| --- | --- |
| [even_odd.py](level-1/exercises/even_odd.py) | Even or odd? One `%` and we know. |
| [calculator.py](level-1/exercises/calculator.py) | A tiny calculator that refuses to divide by zero. |
| [fibonacci.py](level-1/exercises/fibonacci.py) | The classic 0, 1, 1, 2, 3… sequence, up to your number. |
| [factorial.py](level-1/exercises/factorial.py) | `5! = 120`, built with a simple loop. |
| [prime_check.py](level-1/exercises/prime_check.py) | Is it prime? We check all the way to the square root. |
| [palindrome.py](level-1/exercises/palindrome.py) | "A man a plan a canal Panama" — still the same backwards. |
| [word_frequency.py](level-1/exercises/word_frequency.py) | How often does each word show up? Let's count. |
| [student_grade_report.py](level-1/exercises/student_grade_report.py) | Five subject scores in, a grade out. |
| [guess_the_number.py](level-1/exercises/guess_the_number.py) | I pick a number from 1 to 100. Can you catch me? |
| [file_word_character_count.py](level-1/exercises/file_word_character_count.py) | Opens a text file and tallies the words and characters. |
| [banking_system.py](level-1/exercises/banking_system.py) | Deposit, withdraw, check your balance — a bank in the terminal. |

## 📊 Level 2 — Playing with real data

### Project 1 — A 7% price bump

I opened a fruit sales spreadsheet, added a **New Price** column (Sale × 1.07), and plotted the before and after.

![Sale vs New Price](level-2/project-1-excel-chart/sale_new_price_chart.png)

- **What I learned:** how to read and write Excel with pandas, add a calculated column, and save a chart.

### Project 2 — 2,823 sales orders

I explored a real sales dataset (~$10 million in orders) to see which countries, products, and months stood out.

<table>
  <tr>
    <td align="center">
      <img src="level-2/project-2-sales-analysis/sales_by_country.png" alt="Sales by country" width="420" />
      <br/>Sales by country
    </td>
    <td align="center">
      <img src="level-2/project-2-sales-analysis/sales_by_product_line.png" alt="Sales by product line" width="420" />
      <br/>Sales by product line
    </td>
  </tr>
</table>

![Monthly sales trend](level-2/project-2-sales-analysis/monthly_sales_trend.png)

The USA led sales, Classic Cars was the top product line, and November was the busiest month.

- **What I learned:** `groupby`, totals and averages, and turning numbers into bar, pie, and line charts.

## 🚀 What's next

The full checklist lives in [ROADMAP.md](ROADMAP.md). Up next for me:

- Git (this repo is part of the practice)
- SQL
- Machine learning
- WhatsApp and AI automation bots for local businesses

## ▶️ Run it yourself

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python level-1/exercises/fibonacci.py
python level-2/project-2-sales-analysis/sales_analysis.py
```

Thanks for stopping by — I'm just getting started, and I'll keep this page updated as I learn. ✨

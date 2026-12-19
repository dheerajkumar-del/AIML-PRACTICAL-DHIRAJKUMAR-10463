# AIML-PRACTICAL-DHIRAJKUMAR-10463
# 🤖 Introduction to AI & ML - Practicals

**👤 Name: Dhiraj Kumar
**🆔 ERP No.: RU-25-10463

![Practicals](https://img.shields.io/badge/Practicals-30-blue)
![Prolog](https://img.shields.io/badge/Prolog-SWI--Prolog-orange)
![Python](https://img.shields.io/badge/Python-3.8%2B-yellow)

A complete, unit-wise collection of all **30 practicals** for the course *Introduction to AI & ML* 🧠. Every program is self-contained, commented, and prints its own output when run ✅

## 📖 About This Project

This repository contains the practical work for the course **Introduction to AI & ML**, covering all five units from basic AI concepts and search algorithms to probabilistic reasoning, game playing and machine learning basics. Each practical has its own program with clear comments and sample output, so it is easy to read, run and revise before exams or viva 🎓

## 📚 Contents

| Unit | Topic | Practicals | Language |
|---|---|---|---|
| 1 | Introduction to AI and Intelligent Agents | 1 - 6 | 🦉 SWI-Prolog |
| 2 | Problem Solving and Searching | 7 - 12 | 🦉 SWI-Prolog |
| 3 | Knowledge Representation and Reasoning | 13 - 18 | 🐍 Python |
| 4 | Reasoning Under Uncertainty and Game Playing | 19 - 24 | 🐍 Python |
| 5 | Fundamentals of Machine Learning and AI Ethics | 25 - 30 | 🐍 Python |

## 📁 Repository Structure

```
AIML-Practicals/
├── README.md
├── Unit 1 Introduction to AI and Intelligent Agents/     # P01 - P06  (.pl)
├── Unit 2 Problem Solving and Searching/                 # P07 - P12  (.pl)
├── Unit 3 Knowledge Representation and Reasoning/        # P13 - P18  (.py)
├── Unit 4 Reasoning Under Uncertainty and Game Playing/  # P19 - P24  (.py)
└── Unit 5 Fundamentals of ML and AI Ethics/              # P25 - P30  (.py)
```

Files are named `P<number>_<topic>.<ext>`, for example `P08_a_star.pl` or `P25_naive_bayes.py`.

## 🛠️ Requirements

| Tool | Used for | Install |
|---|---|---|
| [SWI-Prolog](https://www.swi-prolog.org/Download.html) 9.x | Units 1 and 2 | `sudo apt install swi-prolog` or the Windows/macOS installer |
| Python 3.8+ | Units 3, 4, 5 | [python.org](https://www.python.org/downloads/) |
| NumPy, pandas, scikit-learn | Unit 5 (and P27-P30) | `pip install numpy pandas scikit-learn` |

## ▶️ How to Run

**🦉 Prolog programs (Practicals 1 - 12)**

```bash
cd "Unit 1 Introduction to AI and Intelligent Agents"
swipl -q -g main -t halt P01_knowledge_base.pl
```

**🐍 Python programs (Practicals 13 - 30)**

```bash
cd "Unit 3 Knowledge Representation and Reasoning"
python P13_blocks_world.py
```

## 📝 Practical List

### 🧩 Unit 1 - Introduction to AI and Intelligent Agents
| No. | Practical | File |
|---|---|---|
| 1 | 📖 Knowledge Base using facts, predicates, clauses and goals (Student-Course Database) | `P01_knowledge_base.pl` |
| 2 | ➕ Arithmetic operations, Factorial and Fibonacci using recursion | `P02_arithmetic_factorial_fibonacci.pl` |
| 3 | 📋 Append, reverse, member search and list length | `P03_list_operations.pl` |
| 4 | 🗓️ Timetable database: faculty, subjects, classrooms | `P04_timetable.pl` |
| 5 | 🎓 Classify students as topper / average / fail (rule-based) | `P05_student_performance.pl` |
| 6 | 🌐 Breadth-First Search (BFS) shortest path | `P06_bfs.pl` |

### 🔍 Unit 2 - Problem Solving and Searching
| No. | Practical | File |
|---|---|---|
| 7 | 🎯 Greedy Best-First Search with heuristic | `P07_greedy_best_first.pl` |
| 8 | ⭐ A* Search (path cost + heuristic) | `P08_a_star.pl` |
| 9 | ⛰️ Hill Climbing for optimization | `P09_hill_climbing.pl` |
| 10 | 🔥 Simulated Annealing to escape local optima | `P10_simulated_annealing.pl` |
| 11 | 🗺️ Map-Coloring as a CSP (backtracking) | `P11_map_coloring.pl` |
| 12 | ♛ N-Queens using backtracking | `P12_n_queens.pl` |

### 📐 Unit 3 - Knowledge Representation and Reasoning
| No. | Practical | File |
|---|---|---|
| 13 | 🧱 Blocks World and validity of stacking states | `P13_blocks_world.py` |
| 14 | 🎒 Elective course recommendation (University Course Advisory) | `P14_course_advisor.py` |
| 15 | ⚖️ Resolution Principle and Unification in First Order Logic | `P15_resolution_unification.py` |
| 16 | 🕸️ Semantic Network and Forward Chaining | `P16_semantic_network.py` |
| 17 | 🪪 Legal Eligibility Checker (rule-based) | `P17_legal_eligibility.py` |
| 18 | 🚗 Rule-based Expert System for fault diagnosis | `P18_expert_system.py` |

### 🎲 Unit 4 - Reasoning Under Uncertainty and Game Playing
| No. | Practical | File |
|---|---|---|
| 19 | 🧮 Conditional and posterior probability using Bayes' Theorem | `P19_bayes_theorem.py` |
| 20 | 🚨 Bayesian Network (Burglary-Alarm) | `P20_bayesian_network.py` |
| 21 | 💯 Uncertain reasoning with confidence factors | `P21_confidence_factors.py` |
| 22 | 🌦️ Weather prediction using probabilistic reasoning | `P22_weather_prediction.py` |
| 23 | ❌⭕ Tic-Tac-Toe agent using Min-Max | `P23_minmax_tictactoe.py` |
| 24 | ✂️ Alpha-Beta Pruning vs Min-Max | `P24_alpha_beta.py` |

### 📊 Unit 5 - Fundamentals of Machine Learning and AI Ethics
| No. | Practical | File |
|---|---|---|
| 25 | 📬 Naive Bayes classifier | `P25_naive_bayes.py` |
| 26 | 📏 Min-Max Scaling and Standardization | `P26_scaling.py` |
| 27 | 📝 Exam outcome prediction (attendance + internal marks) | `P27_exam_prediction.py` |
| 28 | ⚖️ Bias-Variance tradeoff | `P28_bias_variance.py` |
| 29 | ✅ Classifier accuracy from a confusion matrix | `P29_confusion_matrix.py` |
| 30 | 💰 Loan approval classifier with precision, recall, F1-score | `P30_loan_approval.py` |

## 🖥️ Sample Output

`P29_confusion_matrix.py`

```
Confusion matrix
                 Pred Positive   Pred Negative
Actual Positive  TP = 8          FN = 2
Actual Negative  FP = 2          TN = 8

Accuracy = (TP+TN)/(TP+TN+FP+FN) = (8+8)/20 = 0.8000
Accuracy percentage = 80.00%
```

## 📌 Notes

- ✅ Tested with SWI-Prolog 9.0.4 and Python 3.
- 🗂️ Datasets (graphs, marks, loan data, etc.) are small sample data made for demonstration.
- 🎲 `P10_simulated_annealing.pl` uses a fixed random seed, so results are reproducible.
- 📦 `P20_bayesian_network.py` uses plain probability tables (no pgmpy needed).

## 👨‍💻 Author

| | |
|---|---|
| **Name** | Dhiraj Kumar |
| **ERP No.** | RU-25-10463 |
| **Course** | Introduction to AI & ML |
| **Repository** | AIML-Practicals |

## 🧰 Built With

- 🦉 **SWI-Prolog 9** - logic programming (Units 1 and 2)
- 🐍 **Python 3** - Units 3, 4 and 5
- 📊 **NumPy, pandas, scikit-learn** - data handling and machine learning (Unit 5)
- 🤖 **Claude (by Anthropic)** - AI assistant used to help write and test the code

## 🙏 Acknowledgements

- Course faculty, for the practical list and guidance 👨‍🏫
- Prescribed textbooks and reading resources of the course 📚
- [SWI-Prolog](https://www.swi-prolog.org/) and [scikit-learn](https://scikit-learn.org/) communities 💙

## 📄 License

This project is released under the [MIT License](https://opensource.org/licenses/MIT). Free to use for learning ✨

## ⭐ Support

If this repo helped you, give it a star ⭐ and share it with your friends! 🚀

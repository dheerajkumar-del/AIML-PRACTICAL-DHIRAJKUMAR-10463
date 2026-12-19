# Introduction to AI & ML - Practicals

30 practicals, unit-wise. Units 1-2 use **SWI-Prolog**, Units 3-5 use **Python 3**.

## How to run

```bash
# Prolog (Unit 1 & 2)
swipl -q -g main -t halt P01_knowledge_base.pl

# Python (Unit 3, 4, 5)
pip install numpy pandas scikit-learn
python P13_blocks_world.py
```

## Unit 1 Introduction to AI and Intelligent Agents

| No. | Title | File |
|---|---|---|
| 1 | Create a simple Knowledge Base using facts, predicates, clauses, and goals (Student-Course Database) | [P01_knowledge_base.pl](Unit%201%20Introduction%20to%20AI%20and%20Intelligent%20Agents/P01_knowledge_base.pl) |
| 2 | Implement arithmetic operations, Factorial, and Fibonacci Series using recursion | [P02_arithmetic_factorial_fibonacci.pl](Unit%201%20Introduction%20to%20AI%20and%20Intelligent%20Agents/P02_arithmetic_factorial_fibonacci.pl) |
| 3 | Perform append, reverse, member search, and list length operations | [P03_list_operations.pl](Unit%201%20Introduction%20to%20AI%20and%20Intelligent%20Agents/P03_list_operations.pl) |
| 4 | Develop a timetable database and answer queries regarding faculty, subjects, and classrooms | [P04_timetable.pl](Unit%201%20Introduction%20to%20AI%20and%20Intelligent%20Agents/P04_timetable.pl) |
| 5 | Classify students as topper, average, and fail using rule-based reasoning | [P05_student_performance.pl](Unit%201%20Introduction%20to%20AI%20and%20Intelligent%20Agents/P05_student_performance.pl) |
| 6 | Implement Breadth-First Search (BFS) to find the shortest path in a graph | [P06_bfs.pl](Unit%201%20Introduction%20to%20AI%20and%20Intelligent%20Agents/P06_bfs.pl) |

## Unit 2 Problem Solving and Searching

| No. | Title | File |
|---|---|---|
| 7 | Implement Greedy Best-First Search using a heuristic function to find a path in a graph | [P07_greedy_best_first.pl](Unit%202%20Problem%20Solving%20and%20Searching/P07_greedy_best_first.pl) |
| 8 | Implement the A* Search algorithm to find the optimal path using path cost and heuristic estimate | [P08_a_star.pl](Unit%202%20Problem%20Solving%20and%20Searching/P08_a_star.pl) |
| 9 | Implement Hill Climbing for optimization problems | [P09_hill_climbing.pl](Unit%202%20Problem%20Solving%20and%20Searching/P09_hill_climbing.pl) |
| 10 | Solve an optimization problem using Simulated Annealing to escape local optima | [P10_simulated_annealing.pl](Unit%202%20Problem%20Solving%20and%20Searching/P10_simulated_annealing.pl) |
| 11 | Represent a Map-Coloring problem as a CSP and solve it using backtracking search | [P11_map_coloring.pl](Unit%202%20Problem%20Solving%20and%20Searching/P11_map_coloring.pl) |
| 12 | Solve the N-Queens problem using backtracking to satisfy CSP constraints | [P12_n_queens.pl](Unit%202%20Problem%20Solving%20and%20Searching/P12_n_queens.pl) |

## Unit 3 Knowledge Representation and Reasoning

| No. | Title | File |
|---|---|---|
| 13 | Represent the classic AI Blocks World Problem and check the validity of stacking states | [P13_blocks_world.py](Unit%203%20Knowledge%20Representation%20and%20Reasoning/P13_blocks_world.py) |
| 14 | Recommend elective courses based on student interests and skills | [P14_course_advisor.py](Unit%203%20Knowledge%20Representation%20and%20Reasoning/P14_course_advisor.py) |
| 15 | Apply the Resolution Principle and Unification to prove a theorem in First Order Logic | [P15_resolution_unification.py](Unit%203%20Knowledge%20Representation%20and%20Reasoning/P15_resolution_unification.py) |
| 16 | Represent knowledge using a Semantic Network and infer new facts using Forward Chaining | [P16_semantic_network.py](Unit%203%20Knowledge%20Representation%20and%20Reasoning/P16_semantic_network.py) |
| 17 | Create a Legal Eligibility Checker using rule-based reasoning | [P17_legal_eligibility.py](Unit%203%20Knowledge%20Representation%20and%20Reasoning/P17_legal_eligibility.py) |
| 18 | Build a rule-based Expert System for Fault Diagnosis using IF-THEN production rules | [P18_expert_system.py](Unit%203%20Knowledge%20Representation%20and%20Reasoning/P18_expert_system.py) |

## Unit 4 Reasoning Under Uncertainty and Game Playing

| No. | Title | File |
|---|---|---|
| 19 | Calculate conditional and posterior probabilities using Bayes' Theorem for a diagnostic scenario | [P19_bayes_theorem.py](Unit%204%20Reasoning%20Under%20Uncertainty%20and%20Game%20Playing/P19_bayes_theorem.py) |
| 20 | Implement a Bayesian Network (e.g., Burglary-Alarm problem) to compute joint probabilities | [P20_bayesian_network.py](Unit%204%20Reasoning%20Under%20Uncertainty%20and%20Game%20Playing/P20_bayesian_network.py) |
| 21 | Handle uncertain reasoning using confidence values and probability weights | [P21_confidence_factors.py](Unit%204%20Reasoning%20Under%20Uncertainty%20and%20Game%20Playing/P21_confidence_factors.py) |
| 22 | Predict weather conditions using probabilistic/Bayesian reasoning based on observations | [P22_weather_prediction.py](Unit%204%20Reasoning%20Under%20Uncertainty%20and%20Game%20Playing/P22_weather_prediction.py) |
| 23 | Implement a 3x3 Tic-Tac-Toe game-playing agent using Min-Max game-tree heuristics | [P23_minmax_tictactoe.py](Unit%204%20Reasoning%20Under%20Uncertainty%20and%20Game%20Playing/P23_minmax_tictactoe.py) |
| 24 | Implement Alpha-Beta Pruning to improve the efficiency of Min-Max search on a game tree | [P24_alpha_beta.py](Unit%204%20Reasoning%20Under%20Uncertainty%20and%20Game%20Playing/P24_alpha_beta.py) |

## Unit 5 Fundamentals of Machine Learning and AI Ethics

| No. | Title | File |
|---|---|---|
| 25 | Develop a simple Naive Bayes classifier for a small dataset | [P25_naive_bayes.py](Unit%205%20Fundamentals%20of%20ML%20and%20AI%20Ethics/P25_naive_bayes.py) |
| 26 | Apply Min-Max Scaling and Standardization techniques to numerical data | [P26_scaling.py](Unit%205%20Fundamentals%20of%20ML%20and%20AI%20Ethics/P26_scaling.py) |
| 27 | Predict examination outcomes using attendance and internal assessment data | [P27_exam_prediction.py](Unit%205%20Fundamentals%20of%20ML%20and%20AI%20Ethics/P27_exam_prediction.py) |
| 28 | Demonstrate the Bias-Variance tradeoff by testing a classifier with varying thresholds/constraints | [P28_bias_variance.py](Unit%205%20Fundamentals%20of%20ML%20and%20AI%20Ethics/P28_bias_variance.py) |
| 29 | Calculate the accuracy of a classifier using a confusion matrix (TP, TN, FP, FN) | [P29_confusion_matrix.py](Unit%205%20Fundamentals%20of%20ML%20and%20AI%20Ethics/P29_confusion_matrix.py) |
| 30 | Implement a rule-based/distance-based classifier for loan approval and evaluate it with precision, recall, and F1-score | [P30_loan_approval.py](Unit%205%20Fundamentals%20of%20ML%20and%20AI%20Ethics/P30_loan_approval.py) |

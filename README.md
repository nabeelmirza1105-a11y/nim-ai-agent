# Nim — Self-Learning Q-Learning Agent

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![CS50 AI](https://img.shields.io/badge/CS50AI-Project%204b-A51C30)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-2EA44F)
![Tests](https://img.shields.io/badge/Tests-unittest-blue)

An AI that **teaches itself to play Nim** through reinforcement learning (Q-learning) by playing 10,000 training games against itself — no strategy hard-coded. Built for **CS50's Introduction to Artificial Intelligence with Python**.

## The Game
Nim starts with several piles of objects. Players alternate removing any number of objects from a single pile; whoever removes the **last object loses**.

## How It Works
- **State:** the pile sizes, e.g. `(1, 3, 5, 7)`
- **Action:** a pair `(i, j)` = take `j` objects from pile `i`
- **Q-learning update:**
  `Q(s, a) ← Q(s, a) + alpha · ((reward + future reward) − Q(s, a))`
- Rewards: losing move = −1, winning move = +1, continuing moves = 0 (plus future reward)
- **Action selection:** ε-greedy (random with probability ε during training, greedy otherwise)

## Implemented Functions
`get_q_value`, `update_q_value`, `best_future_reward`, `choose_action`

## Project Structure
```text
nim/
├── nim.py           # Nim game + Q-learning AI (my implementation in NimAI)
├── play.py          # Play against the trained AI
├── test_nim.py      # Unit tests
├── .gitignore
└── README.md
```

## Run
```powershell
python play.py
```
Trains on 10,000 self-play games, then you play against the AI.

## Run Tests
```powershell
python -m unittest discover -s . -p "test*.py" -v
```

## Author
**Nabeel Mirza** — [@nabeelmirza1105-a11y](https://github.com/nabeelmirza1105-a11y)

## References
[CS50 AI — Nim Project](https://cs50.harvard.edu/ai/projects/4/nim/)
# The Lost Lab Notebook — CLI Choose-Your-Own-Adventure

A small command-line choose-your-own-adventure game written in Python 3 (standard library only).
You wake up in the campus computer lab, and your project is due tomorrow, but your lab notebook is missing. The choices you make decide whether you find it.

Built for the MLH Global Hack Week: Open Source challenge **"Use GitHub Copilot to Build a Simple Application."**

## Run it

```bash
python3 adventure.py
```

Type the number of a choice and press Enter.

## Automated play (for demos and tests)

```bash
python3 adventure.py --auto 1,2,1,1   # reaches the winning ending
python3 adventure.py --auto 2,2       # reaches the give-up ending
```

## Tests

```bash
python3 -m unittest -v
```

The tests check that every choice leads to a scene that exists, that every scene except an ending offers choices, that both endings can be reached, and that an invalid choice is rejected.

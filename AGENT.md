# EVOBOTS — Evolving Food-Hunting Bots (Purely Functional)

## Overview
A functional simulation where agents hunt for food on a 2D grid. All logic is expressed using pure functions and immutable data structures; evolution is driven by functional genetic operators.

## Read First
Before acting on any task, read `HISTORY.md` to understand the project's current state, past decisions, and what has already been built.

**Every code change must be recorded in `HISTORY.md`** with a brief entry describing what was changed and why.

## Stack
- Python 3.x (functional style)
- `uv` for environment management
- `numpy`, `matplotlib`, `pygame` for data handling and visualization (used functionally)
- `deap` for the genetic algorithm (functional GA operators)
- `pytorch` (optional) for neural network evolution, also used functionally

## Setup
```bash
cd /home/antsa/AppProjects/evobots
uv venv .venv
source .venv/bin/activate
pip install numpy matplotlib pygame deap pytorch
```

## Planned Modules (functional)
- `world.py` — defines immutable grid and food structures, provides pure functions for placement and updates.
- `agent.py` — defines pure agent data classes and pure functions for sensing, acting, and fitness calculation.
- `evolver.py` — implements functional population management, selection, crossover, mutation using DEAP's functional API.
- `simulate.py` — drives the simulation with pure functions for stepping the world and rendering.

## Evolution Loop (functional)
1. **Initialize** population as a list of pure agent genotypes.
2. **Evaluate** fitness using a pure function that runs a simulation and returns a numeric score.
3. **Select** fittest individuals using a functional selection operator (e.g., tournament selection).
4. **Breed** new population with functional crossover and mutation, producing new immutable genotypes.
5. **Iterate** until a stopping condition (max generations or convergence) is met.

## Next Steps
- Implement minimal grid and pure functions for food placement and agent movement.
- Write a pure fitness function that evaluates an agent's performance.
- Use DEAP to define selection, crossover, and mutation as pure functions.
- Optionally integrate PyTorch for evolving neural network weights in a functional way.

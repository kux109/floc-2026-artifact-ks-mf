# MiniSAT-RL: FLoC 2026 Artifact Evaluation

This repository contains the source code necessary to evaluate the **MiniSAT-RL** tool, demonstrating Context-Aware Dynamic Strategy Selection via Reinforcement Learning.

## Contents
* `minisat/`: The modified CDCL solver source code (MiniSat 2.2 integrated with LinUCB C++ Agent).
* `datasets/`: The academic, industrial, and custom phase-transition ($n=300$) datasets used for evaluation.
* `*.py`: Python scripts to trigger evaluations and ablation studies and generate the datasets.

## Docker Setup
To ensure reproducibility without environment hassles, we provide a standalone Docker container. 

### 1. Build the Docker Image
Navigate to this directory (where the `Dockerfile` is located) and run:
```bash
docker build -t minisat-rl-artifact .
```
This will configure an Ubuntu 22.04 environment, install all C++ / Python dependencies, and compile the MiniSAT-RL solver binaries from source.

### 2. Run the Docker Container
Launch the container interactively:
```bash
docker run -it minisat-rl-artifact
```

### 3. Executing the Solver Manually
Inside the container (which defaults to `/app`), the solver binary is automatically compiled and located at `./minisat/core/minisat`.

You can test the solver manually against any of the embedded datasets by passing a specific `.cnf` file. 

**Run standard VSIDS (Baseline):**
```bash
./minisat/core/minisat datasets/satlib_uf250/uf250-01.cnf
```

**Run Contextual LinUCB (MiniSAT-RL):**
```bash
./minisat/core/minisat -rl datasets/satlib_uf250/uf250-01.cnf
```

**Run RL with rapid tracking epochs (100 Decisions):**
```bash
./minisat/core/minisat -rl -rl-step=100 datasets/satlib_uf250/uf250-01.cnf
```

The terminal will stream real-time epoch statistics (LBD and Glue clause ratios) directly to standard output.

## Extensible CLI Flags (Artifact Prototyping)
To allow reviewers to test the bounds of the LinUCB configuration without recompiling the C++ core, the solver intercepts several custom flags:
* `-rl`: The master switch. Activates the LinUCB contextual agent. Without it, the solver runs standard VSIDS.
* `-rl-step=<int>`: Modifies the Epoch boundary (default 500 decisions). Try `-rl-step=100` for rapid oscillation.
* `-rl-dummy`: Enacts a blind random walk. At Epoch boundaries, the agent bypasses the Sherman-Morrison calculation entirely and simply flips a coin to dictate VSIDS vs. Polarity Flipping. Used to ablate structural intelligence.
* `-rl-no-glue` / `-rl-no-lbd`: Explicitly ablates specific topological signals from the reward tracking arrays.

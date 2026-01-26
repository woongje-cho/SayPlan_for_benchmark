# 🧠 SayPlan: Scalable Mental Navigation for Large-Scale Environments

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent-orange?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

SayPlan is a cutting-edge benchmarking agent designed to solve complex navigation and planning tasks in large-scale 3D scene graphs. By leveraging a **mental navigation** engine, SayPlan can efficiently search, remember, and plan in massive environments like multi-story buildings, handling hundreds of rooms and objects with ease.

This repository hosts a standalone, benchmark-ready version of SayPlan, optimized for integration with the OntoPlan evaluation framework.

---

## ✨ Key Features

- **🚀 Semantic Search Strategy**: Uses hierarchical scene graphs to narrow down search spaces from floors to rooms to objects, minimizing token usage and maximizing speed.
- **🧠 Expansive Memory**: Maintains a long-term memory of visited locations and object states, preventing redundant exploration.
- **🗺️ Graph-Based Planning**: Constructs a dynamic `collapsed_graph` of the environment, allowing for logical pathfinding and state tracking.
- **⚡ Hot-Pluggable Architecture**: Built on `LangGraph`, making it easy to swap LLM backends (OpenAI, Anthropic) or extend the graph with new nodes.

---

## 🛠️ Installation

### Prerequisites
- Python 3.10 or higher
- Git

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/woongje-cho/SayPlan_for_benchmark.git
   cd SayPlan_for_benchmark
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment:**
   Copy the example environment file and add your API keys.
   ```bash
   cp .env.example .env
   ```
   Open `.env` and fill in your keys:
   ```ini
   OPENAI_API_KEY=sk-...
   ANTHROPIC_API_KEY=sk-...
   ```

---

## 🚀 Usage

Run the SayPlan agent on a specific scene with a natural language goal.

```bash
python main.py --scene <SCENE_NAME> --goal "<YOUR_GOAL>"
```

### Arguments

| Argument | Description | Default |
| :--- | :--- | :--- |
| `--scene` | Name of the environment (e.g., `Lindenwood`, `Klickitat`) | `Lindenwood` |
| `--goal` | The natural language instruction for the agent | `"Find a book..."` |
| `--recursion_limit` | Max steps the agent can take before stopping | `50` |

### Example

```bash
python main.py --scene Lindenwood --goal "Find the red book in the living room and place it on the centralized table."
```

---

## 📂 Project Structure

```
SayPlan_for_benchmark/
├── data/               # Scene graphs and environment data
│   └── env/            # Environment definitions (TTL, JSON)
├── src/                # Core source code
│   ├── graph.py        # LangGraph construction
│   ├── planner.py      # Planning logic
│   └── loader.py       # Scene loading utilities
├── results/            # Execution logs and outputs
├── main.py             # Entry point
└── requirements.txt    # Dependencies
```

---

## 🔗 Citation

If you use SayPlan in your research, please cite the original paper:

```bibtex
@inproceedings{sayplan2023,
  title={SayPlan: Grounding Large Language Models using 3D Scene Graphs for Scalable Task Planning},
  author={CollDiff Team},
  booktitle={CoRL},
  year={2023}
}
```

---

<p align="center">
  Built with ❤️ for the OntoPlan Benchmark
</p>
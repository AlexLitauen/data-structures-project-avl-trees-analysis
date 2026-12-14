# AVL Tree Implementation & Empirical Complexity Analysis

A Python implementation of a self-balancing **AVL Tree** and a standard **Binary Search Tree (BST)**, accompanied by unit tests and empirical benchmarks analyzing worst-case, average-case, and amortized rebalancing behavior.

> **Full Report:** Detailed asymptotic proofs, benchmark tables, and runtime/height plots are available in **[`AVLTree_Report.pdf`](./AVLTree_Report.pdf)**.

---

## Implementation Highlights (`AVLTree.py`)

* **Dual-Mode Architecture:** `AVLTree(is_avl: bool)` supports both self-balancing AVL mode (`is_avl=True`) and standard unbalanced BST mode (`is_avl=False`) within a unified codebase.
* **Shared Sentinel Node:** Uses a single shared virtual leaf node (`virtual_node`) across the entire tree to simplify pointer reassignment during rotations and minimize memory overhead.
* **Operation Telemetry:** `search()` and `insert()` instrument and return structural cost metrics (`search_time`, `rotations`, and `height_changes`) to enable exact empirical complexity measurement.
* **Stack-Safe Traversals:** `avl_to_list()` (in-order traversal) and `get_height()` (in BST mode) are implemented iteratively to avoid Python's recursion limit on degenerate $O(n)$-height trees.
* **Asymptotic Guarantees (AVL Mode):** $O(\log n)$ worst-case `search`, `insert`, and `delete`, with $O(1)$ `get_height()`.

---

## Empirical Experiments & Findings

### 1. Ordered vs. Random Insertions (`experiments.py`)
Benchmarks both BST and AVL trees across input sizes $n = 300 \cdot 2^i$ for $i = 1 \dots 10$ ($n = 600$ up to $307,200$; random permutations averaged over 20 trials):
* **Ordered BST:** Degrades into a linear chain of height $n - 1$ with $\Theta(n^2)$ total operations.
* **Ordered & Random AVL:** Enforces logarithmic height ($\approx \log_2 n$), performs at most **1 rotation** (single or double) per insertion, and maintains **$O(1)$ amortized rebalancing cost** across insert-only sequences.

### 2. Amortized Cost Degradation Under Mixed Operations (`worstcase.py`)
Demonstrates empirically that the $O(1)$ amortized rebalancing bound breaks down when deletions are introduced: alternating insertions and deletions on a worst-case key forces cascading height updates along the root-to-leaf path, degrading the amortized balancing cost to **$\Theta(\log n)$** per insertion.

---

## Repository Structure

| File | Description |
| :--- | :--- |
| `AVLTree.py` | Core `AVLNode` and `AVLTree` data structure implementation. |
| `experiments.py` | Benchmark runner for ordered and random insertion experiments + runtime plots. |
| `worstcase.py` | Experiment demonstrating $\Theta(\log n)$ amortized balancing cost under alternating insert/delete loops. |
| `student_tester.py` | Unit test suite (`unittest`) covering insertions, deletions, rotations, and search/height metrics. |
| `AVLTree_Report.pdf` | Full theoretical proofs, benchmark tables, and generated graphs. |

---

## Running Tests & Benchmarks

Run the unit test suite (standard library only):
    ```bash
    python student_tester.py

To run the empirical benchmarks and render the matplotlib plots:
    ```bash
    pip install matplotlib
    python experiments.py
    python worstcase.py
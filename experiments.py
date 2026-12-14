import time
import random
import sys
import matplotlib.pyplot as plt
from AVLTree import AVLTree

# Increase recursion limit to prevent Python from crashing on degenerate trees
sys.setrecursionlimit(500000)

def run_ordered_experiment(n, is_avl):
    tree = AVLTree(is_avl)
    total_search_time = 0
    total_rotations = 0
    total_height_changes = 0

    start_time = time.perf_counter()
    for i in range(1, n + 1):
        _, s_time, rot, h_changes = tree.insert(i, str(i))
        total_search_time += s_time
        total_rotations += rot
        total_height_changes += h_changes
    end_time = time.perf_counter()

    return {
        "n": n,
        "ms": (end_time - start_time) * 1000,
        "ops": total_search_time + total_rotations + total_height_changes,
        "height_changes": total_height_changes,
        "rotations": total_rotations,
        "height": tree.get_height(),
        "size": tree.size()
    }

def run_random_experiment(n, is_avl, trials=20):
    agg = {"n": n, "ms": 0, "ops": 0, "height_changes": 0, "rotations": 0, "height": 0, "size": 0}
    
    for _ in range(trials):
        tree = AVLTree(is_avl)
        total_search_time = 0
        total_rotations = 0
        total_height_changes = 0
        
        keys = list(range(1, n + 1))
        random.shuffle(keys)

        start_time = time.perf_counter()
        for key in keys:
            _, s_time, rot, h_changes = tree.insert(key, str(key))
            total_search_time += s_time
            total_rotations += rot
            total_height_changes += h_changes
        end_time = time.perf_counter()

        agg["ms"] += (end_time - start_time) * 1000
        agg["ops"] += total_search_time + total_rotations + total_height_changes
        agg["height_changes"] += total_height_changes
        agg["rotations"] += total_rotations
        agg["height"] += tree.get_height()
        agg["size"] += tree.size()

    return {k: (v / trials if k != "n" else v) for k, v in agg.items()}

def print_header(title):
    print(f"\n{'='*100}")
    print(f"{title.upper():^100}")
    print(f"{'='*100}")
    header = f"{'n':<10} | {'Runtime (ms)':<15} | {'Runtime (ops)':<15} | {'Height Changes':<15} | {'Rotations':<15} | {'Height':<10} | {'Size':<10}"
    print(header)
    print("-" * len(header))

def print_row(res):
    print(f"{res['n']:<10} | {res['ms']:<15.2f} | {res['ops']:<15.0f} | {res['height_changes']:<15.0f} | {res['rotations']:<15.0f} | {res['height']:<10.1f} | {res['size']:<10.0f}")

def plot_experiment_graph(fig_num, title, results, color):
    plt.figure(fig_num, figsize=(8, 5))
    n_values = [res['n'] for res in results]
    ms_values = [res['ms'] for res in results]
    plt.plot(n_values, ms_values, marker='o', color=color, linewidth=2)
    plt.title(f'Runtime vs. $n$\n{title}')
    plt.xlabel('Number of elements ($n$)')
    plt.ylabel('Total Runtime (ms)')
    plt.grid(True)
    plt.tight_layout()

def main():
    n_values = [300 * (2 ** i) for i in range(1, 11)]
    
    # --- Experiment 1 ---
    print_header("Experiment 1: Ordered Insertions (BST)")
    exp1_results = []
    for n in n_values:
        res = run_ordered_experiment(n, is_avl=False)
        print_row(res) 
        exp1_results.append(res)
    plot_experiment_graph(1, "Experiment 1: Ordered Insertions (BST)", exp1_results, 'blue')

    # --- Experiment 2 ---
    print_header("Experiment 2: Ordered Insertions (AVL)")
    exp2_results = []
    for n in n_values:
        res = run_ordered_experiment(n, is_avl=True)
        print_row(res)
        exp2_results.append(res)
    plot_experiment_graph(2, "Experiment 2: Ordered Insertions (AVL)", exp2_results, 'orange')

    # --- Experiment 3 ---
    print_header("Experiment 3: Random Insertions (BST) [Averages of 20]")
    exp3_results = []
    for n in n_values:
        res = run_random_experiment(n, is_avl=False, trials=20)
        print_row(res)
        exp3_results.append(res)
    plot_experiment_graph(3, "Experiment 3: Random Insertions (BST)", exp3_results, 'green')

    # --- Experiment 4 ---
    print_header("Experiment 4: Random Insertions (AVL) [Averages of 20]")
    exp4_results = []
    for n in n_values:
        res = run_random_experiment(n, is_avl=True, trials=20)
        print_row(res)
        exp4_results.append(res)
    plot_experiment_graph(4, "Experiment 4: Random Insertions (AVL)", exp4_results, 'red')

    print("\nAll experiments completed. Rendering graphs...")
    plt.show()

if __name__ == "__main__":
    main()
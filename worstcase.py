import matplotlib.pyplot as plt
from AVLTree import AVLTree

def run_q5_experiment():
    n_values = [1000, 2000, 4000, 8000, 16000, 32000, 64000]
    results = []

    print(f"{'n':<10} | {'Avg Height Changes per Insertion'}")
    print("-" * 45)

    for n in n_values:
        tree = AVLTree(True)
        
        # 1. Build the baseline tree
        for i in range(n):
            tree.insert(i, str(i))
            
        # 2. Probe to find a worst-case key that triggers an O(log n) cascade 
        # (Negative keys attach to the far left of the ordered tree)
        max_hc = 0
        worst_case_key = -1
        
        for k in range(-100, 0):
            _, _, _, hc = tree.insert(k, str(k))
            if hc > max_hc:
                max_hc = hc
                worst_case_key = k
            tree.delete(tree.search(k)[0])
            
        # 3. Trap the tree in an alternating Insert/Delete loop
        trials = 500
        total_hc_in_trials = 0
        
        for _ in range(trials):
            _, _, _, hc = tree.insert(worst_case_key, str(worst_case_key))
            total_hc_in_trials += hc
            tree.delete(tree.search(worst_case_key)[0])
            
        avg_hc = total_hc_in_trials / trials
        results.append({"n": n, "avg_hc": avg_hc})
        
        print(f"{n:<10} | {avg_hc:<10.2f}")

    # Plotting the degradation of the amortized cost
    plt.figure(figsize=(8, 5))
    n_vals = [r['n'] for r in results]
    hc_vals = [r['avg_hc'] for r in results]
    
    plt.plot(n_vals, hc_vals, marker='o', color='purple', linewidth=2)
    plt.title('Amortized Balancing Cost (Insert/Delete Loop)')
    plt.xlabel('Tree Size ($n$)')
    plt.ylabel('Avg Height Changes per Insertion')
    plt.grid(True)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_q5_experiment()
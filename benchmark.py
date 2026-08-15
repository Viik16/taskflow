from backend.algorithms import insertion_sort_count, binary_search_count, linear_search_count

def run_benchmark():
    sizes = [10, 500, 3000]
    with open("results.txt", "w") as f:
        f.write("Algorithm Benchmark Results\n")
        f.write("===========================\n\n")
        
        for size in sizes:
            # डमी डेटा बनाना
            tasks = [{"id": i, "title": f"Task {i}", "priority": "medium"} for i in range(size)]
            
            # Linear Search टेस्ट
            l_res = linear_search_count(tasks, f"Task {size+1}", "title")
            
            # Insertion Sort टेस्ट (worst case scenario)
            tasks_reversed = list(reversed(tasks))
            i_count = insertion_sort_count(tasks_reversed, "title")
            
            # Binary Search टेस्ट
            tasks_sorted = sorted(tasks, key=lambda x: x["title"])
            b_res = binary_search_count(tasks_sorted, f"Task {size-1}", "title")
            
            f.write(f"Data Size: {size} tasks\n")
            f.write(f"- Insertion Sort Comparisons: {i_count}\n")
            f.write(f"- Binary Search Comparisons: {b_res['comparison_count']}\n")
            f.write(f"- Linear Search Comparisons: {l_res['comparison_count']}\n\n")
            
    print("results.txt file successfully created!")

if __name__ == "__main__":
    run_benchmark()
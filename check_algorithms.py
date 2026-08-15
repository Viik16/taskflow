from backend.algorithms import insertion_sort, binary_search, insertion_sort_count, binary_search_count, linear_search_count

def run_checks():
    # Case 1: Empty list
    empty = []
    insertion_sort(empty, "val")
    if empty == []: print("PASS: insertion_sort on empty list")
    else: print("FAIL: insertion_sort on empty list")

    # Case 2: Single element list
    single = [{"val": 1}]
    insertion_sort(single, "val")
    if single == [{"val": 1}]: print("PASS: insertion_sort on single-element list")
    else: print("FAIL: insertion_sort on single-element list")

    # Case 3 & 4: Binary search cases
    sorted_list = [{"k": 10}, {"k": 20}, {"k": 30}, {"k": 40}, {"k": 50}]
    if binary_search(sorted_list, 10, "k") == 0: print("PASS: binary_search finds first index")
    if binary_search(sorted_list, 50, "k") == 4: print("PASS: binary_search finds last index")
    if binary_search(sorted_list, 30, "k") == 2: print("PASS: binary_search finds middle index")
    if binary_search(sorted_list, 99, "k") == -1: print("PASS: binary_search returns not-found correctly")

    # Case 5: insertion_sort_count
    small_list = [{"val": 3}, {"val": 1}, {"val": 2}]
    c = insertion_sort_count(small_list, "val")
    if small_list == [{"val": 1}, {"val": 2}, {"val": 3}] and type(c) == int and c > 0: 
        print("PASS: insertion_sort_count sorts correctly and returns int > 0")

    # Case 6: binary_search_count
    b_res = binary_search_count(sorted_list, 40, "k")
    if b_res["index"] == 3 and type(b_res["comparison_count"]) == int and b_res["comparison_count"] > 0: 
        print("PASS: binary_search_count returns correct dict shape and counts")

    # Case 7: linear_search_count
    l_res = linear_search_count(sorted_list, 99, "k")
    if l_res["index"] == -1 and l_res["comparison_count"] == len(sorted_list): 
        print("PASS: linear_search_count scans full list for absent value")

if __name__ == "__main__":
    run_checks()
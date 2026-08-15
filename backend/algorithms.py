def insertion_sort(records, key):
    for i in range(1, len(records)):
        current_record = records[i]
        current_val = current_record[key]
        j = i - 1
        while j >= 0 and records[j][key] > current_val:
            records[j + 1] = records[j]
            j -= 1
        records[j + 1] = current_record

def binary_search(sorted_records, target_value, key):
    low = 0
    high = len(sorted_records) - 1
    while low <= high:
        mid = (low + high) // 2
        mid_val = sorted_records[mid][key]
        if mid_val == target_value:
            return mid
        elif mid_val < target_value:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def linear_search(records, target_value, key):
    for i, record in enumerate(records):
        if record[key] == target_value:
            return i
    return -1

# Benchmark wrappers (टेस्टिंग के लिए)
def insertion_sort_count(records, key):
    comparisons = 0
    for i in range(1, len(records)):
        current_record = records[i]
        current_val = current_record[key]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if records[j][key] > current_val:
                records[j + 1] = records[j]
                j -= 1
            else:
                break
        records[j + 1] = current_record
    return comparisons

def binary_search_count(sorted_records, target_value, key):
    low, high = 0, len(sorted_records) - 1
    comparisons = 0
    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        mid_val = sorted_records[mid][key]
        if mid_val == target_value:
            return {"index": mid, "comparison_count": comparisons}
        comparisons += 1
        if mid_val < target_value:
            low = mid + 1
        else:
            high = mid - 1
    return {"index": -1, "comparison_count": comparisons}

def linear_search_count(records, target_value, key):
    comparisons = 0
    for i, record in enumerate(records):
        comparisons += 1
        if record[key] == target_value:
            return {"index": i, "comparison_count": comparisons}
    return {"index": -1, "comparison_count": comparisons}
import time
import random

def shell_sort_knuth(arr):
    n = len(arr)
    h = 1
    
    while h < n // 3:
        h = 3 * h + 1

    while h >= 1:
        for i in range(h, n):
            temp = arr[i]
            j = i
            while j >= h and arr[j - h] > temp:
                arr[j] = arr[j - h]
                j -= h
            arr[j] = temp
        h //= 3

if __name__ == "__main__":
    sizes = [100, 10000, 1000000]
    
    print("Розмір (кількість елементів) | Час (наносекунди)")
    print("-" * 50)
    
    for size in sizes:
        arr = [random.randint(0, 1000000) for _ in range(size)]
        
        start_time = time.perf_counter_ns()
        shell_sort_knuth(arr)
        end_time = time.perf_counter_ns()
        
        exec_time = end_time - start_time
        print(f"{size:<28} | {exec_time}")

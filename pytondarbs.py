#1
def bubble_sort_desc(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
                        if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

lst = [20, 5, 1, 8, 15, 3]
sorted_lst = bubble_sort_desc(lst)
print("Sakārtots dilstoši:", sorted_lst)




#2
def bubble_sort_count(arr1):
    n = len(arr1)
    swap_count = 0 
    for i in range(n):
        for j in range(0, n-i-1):
            if arr1[j] > arr1[j+1]:
                arr1[j], arr1[j+1] = arr1[j+1], arr1[j]
                swap_count += 1
    return swap_count
nums1 = [5, 1, 4, 2, 8]
swaps = bubble_sort_count(nums1)
print("Kopējais maiņu skaits:", swaps)

#3

def selection_sort_strings(arr2):
    n = len(arr2)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr2[j] < arr2[min_index]:
                min_index = j
               arr2[i], arr2[min_index] = arr2[min_index], arr2[i]
    return arr2

words = ["Melon", "Apple", "Zebra", "Grape"]
sorted_words = selection_sort_strings(words)
print("Sakārtots alfabētiski:", sorted_words)

#4
def insertion_sort_desc(arr3):
    for i in range(1, len(arr3)):
        key = arr3[i]
        j = i - 1
        while j >= 0 and arr3[j] < key:
            arr3[j + 1] = arr3[j]
            j -= 1
        arr3[j + 1] = key
    return arr3


words = ["Melon", "Apple", "Zebra", "Grape"]
sorted_words = insertion_sort_desc(words)
print("Sakārtots dilstoši alfabētiski:", sorted_words)

#5
def selection_sort_with_duplicates(arr4):
    n = len(arr4)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):

            if arr4[j] < arr4[min_index]:
                min_index = j
        arr4[i], arr4[min_index] = arr4[min_index], arr4[i]
    
    return arr4

nums2 = [7, 3, 5, 3, 1, 7]
print(selection_sort_with_duplicates(nums2))




#6
def bubble_sort_by_grade_desc(arr5):
    n = len(arr5)
    for i in range(n):
        for j in range(0, n - i - 1):
            
            if arr5[j][1] < arr5[j + 1][1]:  
                arr5[j], arr5[j + 1] = arr5[j + 1], arr5[j]
    return arr5

students = [(101, 85), (102, 70), (103, 95)]
print(bubble_sort_by_grade_desc(students))


#7

def bubble_sort_tourism(arr6):
    n = len(arr6)
    for i in range(n):
        for j in range(0, n - i - 1):
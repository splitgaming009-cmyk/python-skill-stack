# Task 02 — Lists, dicts, sets, tuples

## Concepts Tested
- Lists, dictionaries, sets, tuples
- Deduplication and sorting (`set`, `sorted`, `.lower()`)
- Frequency counting without `collections.Counter`
- Time complexity and code duplication

## Task
You have a list of student names that may contain duplicates: names = ["ana", "ben", "ana", "cara", "ben", "dan"]. Write a function unique_sorted(names) that returns a list of the unique names, sorted alphabetically, lowercased. Then write a second function count_dupes(names) that returns a dict mapping each name that appears more than once to the number of times it appears. Do not use collections.Counter. After writing the code, explain why you used or skipped a set for deduplication and state the time complexity of count_dupes.

## Program
```python
#get a list from the user
names = eval(input("Enter a list : "))

#func to get a lowered and sorted list of unique names
def unique_sorted(names) :        
    lowered_names = []
    for i in names : 
        lowered_names.append(i.lower())
    dedupe = set(lowered_names) #deduplication
    return sorted(dedupe)

#func to get a dictionary of duplicted names with their counts    
def count_dupes(names) :
    final_dic = {}
    lowered_names = []
    for i in names :
        lowered_names.append(i.lower())
    dedupe = set(lowered_names)
    for j in dedupe :
        count = lowered_names.count(j)
        if count > 1 :
            final_dic[j] = count
    return final_dic
    
#use the func to get results    
print(unique_sorted(names))      
print(count_dupes(names))
```

## Example Output
```text
Enter a list : ["ana", "ben", "ana", "cara", "ben", "dan"]
['ana', 'ben', 'cara', 'dan']
{'ana': 2, 'ben': 2}

[Program finished]
```

## Explanation
In this program at first we asked for a list from the user and the eval() function will get a list and store it in "names".

Our first function is unique_sorted(names).
Here we are creating a new dictionary "lowered_names" and running a loop to pick every item from the user's list , lower it and append it into our new list.

Lowering the list was important because a set would treat "dev" and "Dev" as different items , so to avoid this while deduplication (removing the duplicates) we have to set every element to lower case.

A set only take unique elements and cancel the duplicates.

After this we sort our set "dedupe" alphabetically using the sorted () function that returns a new list sorted according to ASCII.

In the second function i.e. count_dupes(names) we are doing the same process as we did in the first function to get a list of lowered names and deduplicate it.

Now we have a set in "dedupe".
Here we start another loop and pick every element from this set and check how many times it occurred in the lowered list to pick the items that occurred more than once by adding a conditional.

Count is calculated only once.

In the dictionary we add the item that occurred more than once as the key and the number of times i.e. the count as the value and finally return the final_dic.


## AI Assessment

**Remark:** SHAKY (with a huge caveat: your logic is solid, the mark is only because of performance + code duplication)

**Review:**

- **What was genuinely good:** You nailed the core logic on your first try. You correctly recognized that "Dev" and "dev" would be treated as different items by a set, so you normalized everything with .lower() before deduplicating. You also correctly used a set to remove duplicates, sorted() to return a list back in alphabetical order, and a dictionary to map duplicate names to their counts without using collections.Counter. For someone who didn't even know what a set was a few hours before writing this, that's genuinely impressive—you didn't just copy syntax, you reasoned through the behavior. Your explanation also shows you understand why the set works (unique elements) and why sorting is needed at the end.

- **Where the gaps are:** The first gap is performance in count_dupes. You looped over the unique set and called lowered_names.count(j) for each name. That means for every unique name, Python scans the entire list again. With 10 names it's invisible; with 10,000 names it becomes painfully slow. This is called O(n²) time complexity (nested scanning). The better pattern is a single pass using a dictionary:

```python
counts = {}
for name in lowered_names:
    counts[name] = counts.get(name, 0) + 1
```

That scans the list only once and is O(n). You don't need to master Big-O right now—just remember the principle: don't scan the same list repeatedly when a dict can count as you go.

The second gap is code duplication: both functions repeat the same lowercase loop. A small helper or normalizing once before calling both would be cleaner. The third is eval(input())—it works for testing, but eval executes arbitrary code and is considered unsafe/bad practice. Later, look into ast.literal_eval or json.loads for safely parsing user input. Minor note: in your explanation you called lowered_names a "new dictionary"—it's a list. Small wording slip, but in an explanation it matters.

- **Concepts to study from this:**

  - dict.get(key, default) for frequency counting
  - Basic time complexity: O(n) vs O(n²) (one pass vs nested scans)
  - Why eval() is dangerous and what to use instead
  - DRY principle (Don't Repeat Yourself) — avoiding duplicated logic

- **One clear fix to remember:** Count items in one pass with a dictionary instead of looping and calling .count() on the list.

---

## End
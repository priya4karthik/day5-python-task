# --- FEBRUARY 27 PYTHON LOGIC TASKS (1-10) ---

# ---------------------------------------------------------
print("TASK 1: Rotate List to Right by K")
nums = [1, 2, 3, 4, 5]
k = 2
k_pos = k % len(nums)
task1_res = nums[-k_pos:] + nums[:-k_pos]
print(f"Input: {nums}, k={k}")
print(f"Result: {task1_res}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 2: Longest Substring Without Repeating Characters")
s = "abcabcbb"
used = {}
start = max_len = 0
for i, char in enumerate(s):
    if char in used and start <= used[char]:
        start = used[char] + 1
    else:
        max_len = max(max_len, i - start + 1)
    used[char] = i
print(f"Input String: '{s}'")
print(f"Max Length: {max_len}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 3: Compress String Using Character Counts")
s_comp = "aaabbcccc"
res_comp = ""
count = 1
for i in range(len(s_comp)-1):
    if s_comp[i] == s_comp[i+1]:
        count += 1
    else:
        res_comp += s_comp[i] + str(count)
        count = 1
res_comp += s_comp[-1] + str(count)
print(f"Original: {s_comp}")
print(f"Compressed: {res_comp}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 4: Find All Duplicate Words")
para = "python is great and python is fast"
words = para.split()
dup_words = list(set([w for w in words if words.count(w) > 1]))
print(f"Paragraph: {para}")
print(f"Duplicates Found: {dup_words}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 5: Circular Rotation Check")
l1, l2 = [1, 2, 3, 4], [3, 4, 1, 2]
is_rot = len(l1) == len(l2) and str(l2)[1:-1] in str(l1+l1)
print(f"List 1: {l1}, List 2: {l2}")
print(f"Is Rotation: {is_rot}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 6: Elements Appearing More Than Once")
nums_list = [1, 2, 3, 1, 2, 4]
repeats = list(set([x for x in nums_list if nums_list.count(x) > 1]))
print(f"List: {nums_list}")
print(f"Repeated Elements: {repeats}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 7: Index of First Repeating Element")
arr = [10, 5, 3, 4, 3, 5, 6]
first_rep_idx = -1
seen_map = {}
for i, n in enumerate(arr):
    if n in seen_map:
        first_rep_idx = seen_map[n]
        break
    seen_map[n] = i
print(f"Array: {arr}")
print(f"Index of first repeat: {first_rep_idx}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 8: Group Anagrams")
ana_words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = {}
for w in ana_words:
    key = "".join(sorted(w))
    groups[key] = groups.get(key, []) + [w]
print(f"Words: {ana_words}")
print(f"Anagram Groups: {list(groups.values())}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 9: Remove Consecutive Duplicate Characters")
s_con = "aabbccddeff"
clean_s = s_con[0] + "".join([s_con[i] for i in range(1, len(s_con)) if s_con[i] != s_con[i-1]])
print(f"Original: {s_con}")
print(f"Result: {clean_s}")
print("-" * 50)

# ---------------------------------------------------------
print("TASK 10: Split List into N-sized Chunks")
data_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
chunk_size = 3
chunks = [data_list[i:i + chunk_size] for i in range(0, len(data_list), chunk_size)]
print(f"Data: {data_list}, Chunk Size: {chunk_size}")
print(f"Result: {chunks}")
print("-" * 50)
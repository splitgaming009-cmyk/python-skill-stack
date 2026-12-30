#get a list from the user
names = eval(input("Enter a list : "))

#func to get a lowered and sorted list of unique names
def unique_sorted(names) :
    lowered_names = []
    for i in names :
        lowered_names.append(i.lower())
    dedupe = set(lowered_names) #deduplication
    return sorted(dedupe)

#func to get a dictionary of duplicated names with their counts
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
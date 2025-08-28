#Birinchi
my_list = [1, 2, 3]
my_list.append(4)
my_list.append(5)
my_list.append(6)
print("Yangi elimentlar qoshilgandan kgn:", my_list)

#ikkinchi
a = int(input(" eliment krit: "))
if a in my_list:
    my_list.remove(a)
    print("Element o/‘chirildi. Yangi list:", my_list)
else:
    print("Element listda yo/‘q.")

#uchinchi
my_list.sort()
print("O/‘sish:", my_list)

my_list.reverse()
print("kamayish:", my_list)

#tortinchi
list1 = [10, 20, 30]
list2 = [40, 50]
umumiy_list = list1 + list2
print(" list:", umumiy_list)

#Beshinchi
umumiy_list.clear()
print("list:", umumiy_list)





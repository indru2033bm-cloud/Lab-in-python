# Name = input("Enter name: ")
# USN = input("Enter USN: ")

# sub1 = int(input("Enter marks in 1st subject: "))
# sub2 = int(input("Enter marks in 2nd subject: "))
# sub3 = int(input("Enter marks in 3rd subject: "))
# total_marks = sub1 + sub2 + sub3

# if sub1 > 100:
#     print("Enter Valed marks for subject 1")
# if sub2 > 100:
#     print("Enter Valed marks for subject 2")
        
# if sub3 > 100:
#     print("Enter Valed marks for subject 3")
# else:
#     per = total_marks / 3

#     print("---Student Detail---")
#     print(f"Name: {Name}")
#     print(f"USn: {USN}")
#     print(f"Total marks is: {total_marks}")
#     print(f"persentage:%.2f: {per}")
def get_marks(sub):
    mark = int(input(f"Enter marks in {sub}: "))
    if mark > 100:
        print(f"Enter valid marks for {sub}")
        return None
    return mark


def calculate_total(m1, m2, m3):
    return m1 + m2 + m3


def calculate_percentage(total):
    return total / 3


def print_details(name, usn, total, percentage):
    print("\n--- Student Detail ---")
    print(f"Name: {name}")
    print(f"USN: {usn}")
    print(f"Total marks: {total}")
    print(f"Percentage: {percentage:.2f}")

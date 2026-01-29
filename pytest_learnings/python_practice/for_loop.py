# print("Print numbers from 1 to 10")

# for i in range(1,10):
#     print(i)

# print("Print even numbers between 1 and 20")

# for i in   range(1,20):
#     if i % 2 == 0:
#         print("Even numbers are: ", i)

# print("🔢 3. Print numbers in reverse (10 to 1)")

# for i in range(10, 1 ,-1):
#     print(i)

# print("➕ 4. Sum of first 10 numbers")

# total=0
# for i in range(1, 10):
#     total +=i
#     print(total)

# print(total)

# print("Multiplication table ")
# # num = int(input("Enter number:"))

# # for i in range(1, 11):
# #     print(num*i)
    
# # print(" Print each character in a string")


# string = "Jagdish"

# for i in string:
#     print(i)


# print("📋 7. Print items from a list")


# fruites = {"Apple", "banana", "mango"}

# for i in fruites:
#     print(i)


string ="JagdishPatil"

for letter in string:
    if letter.lower() in ("aeiou"):
        print(letter)

print("Print only positive number from list")

nums = [10, -5, 7, -3, 0, 12]


for num in nums:
    if num >= 0 :
        print("positive number is :", num)

print("Find the largest number in list")

nums = [4, 7000, 2, 9, 100]

max = 0
for num in nums:
    if num > max:
        max = num

print(max)


print("Check prime number")

number = int(input("Enter the number :"))

for num in range(2, number):
    if num%2 ==0:
        print("entered number is prime number: ", num)

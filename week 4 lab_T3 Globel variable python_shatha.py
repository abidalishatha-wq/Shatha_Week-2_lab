#Author Sana Alyasri
#Class:Software Development
#Example 4: Accessing a Globle Variable
count = 0
def increment():
    global count #Declare 'count' as global
    count += 1
    print(f"count inside function: {count}")

# Call the function
increment() 
increment() 

#Access the global variable
print(f"Count outside function: {count}")

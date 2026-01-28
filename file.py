with open('demo.txt', 'w') as f:
    f.write("Hello world\n")
    f.write("I am learning python.")

with open('demo.txt', 'r') as f:
    content = f.read()
    print(content)

# with open('new.txt', 'x') as f:
#     f.write('I just got created.')

# with open('new.txt', 'r') as f:
#     content = f.read()
#     print(content)

with open("new.txt", 'x') as f:
    f.write('I just got created.')

with open('new.txt', 'r') as f:
    content = f.read()
    print(content)
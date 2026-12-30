from criteria import Criteria
import os
import random
import string

password_directory = 'directory'
password_length = 16

print('PassGen: The password checker')
print('================================')

password = input('Please enter your password (leave it blank to have one random): ')
if password == '':
    while True:
        # Define the character set to use for the password
        characters = string.ascii_letters + string.digits + string.punctuation
        # Use the random module to generate a password of the specified length
        password = "".join(random.choice(characters) for i in range(password_length))
        c = Criteria(password)
        r = c.checkAll()
        if all(val == True for val in r):
            break
    print(f"Here is your password: {password}")

print("checking...")
criteria = Criteria(password)
result = criteria.checkAll()

if all(val == True for val in result):
    print("Basic criteria Passed!")
    print("Now checking password dictionary...")
else:
    print("Your password does not meet the following criteria:")
    for s in result:
        if not s == True:
            print(s)
    exit()

for filename in os.listdir(password_directory):
    if filename.endswith('.txt'):
        filepath = os.path.join(password_directory, filename)
        try:
            with open(filepath, 'r', encoding="utf-8") as file:
                common = file.read().splitlines()
                print(f"Checking {filename}")
                for word in common:
                    if word != '' and word in password:
                        print("You password contain words in password dictionary, consider changing it")
                        print(f"Containing {word}")
                        # exit()
                        break
                else:
                    continue
                break
        except UnicodeDecodeError:
            print(f"Error in opening {filename}, make sure it is encoded in UTF-8, skipping it")
            continue
else:
    print("Your password is all good")

print("========== End Program ============")

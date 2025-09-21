import random
import string

def get_password(length):
    characters = string.ascii_letters + string.digits  # a-z, A-Z, 0-9
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    length = int(input("Enter the length of the Password :: "))
    password = get_password(length)
    print("Generated Password ::", password)

if __name__ == "__main__":
    main()

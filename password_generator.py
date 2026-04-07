import secrets
import string

def generate_random_password(length):
    if length < 8:
        raise ValueError('Password Length should be at least 8 characters.')
    password=[]
    characters=string.ascii_uppercase+string.ascii_lowercase+string.digits+string.punctuation
    for _ in range(length):
        password.append(secrets.choice(characters))
    secrets.SystemRandom().shuffle(password)
    return "".join(password)
    
input_length=int(input('Enter the desired password length (minimum 8 characters): '))
try:
    password=generate_random_password(input_length)
    print('Generated Password:',password)
except ValueError as e:
    print(e)
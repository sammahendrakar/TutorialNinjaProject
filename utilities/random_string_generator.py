import random
import string

def randomstring(size=5,char=string.ascii_uppercase+string.digits):
    return ''.join(random.choice(char) for x in range(size))



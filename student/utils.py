import random
import string
import hashlib

## salt generating function
def salt_genration(l=8):
    c=string.ascii_letters + string.digits + string.punctuation ## lower case aplhabets and upper case alphabets digits and punctuaions storing in a variable
    salt=''.join(random.choice(c) for i in range(l))    ## randomlypicking one character from the 'c' with help of comprehension and using join method combining into a string
    return salt

## hasing the password 
def hashed_password(password,salt):
    new=salt+password
    return hashlib.sha256(new.encode('utf-8')).hexdigest()  ## encoding the password into bytes then giving it for hashlib to get hash object and using hexdigest conveting into 64 character string

## token generation
def session_token_genreation(l=16):
    c=string.ascii_letters+string.digits        ## combining alphabets and digits into variable
    return ''.join(random.choice(c) for i in range(l))  ## randomly picking character and joing it into string using glue character



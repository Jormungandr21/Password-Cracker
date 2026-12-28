import hashlib

password="welcome"
hash = hashlib.sha256(password.encode('utf-8'))
print(hash.hexdigest())





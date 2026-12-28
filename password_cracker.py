import hashlib
import time

user_dict = {}

start_time = time.time()

with open('password.txt','r') as file:
	common_pass=file.read().splitlines()
# print(common_pass)

with open('Account_Creds.txt','r') as hash_file:
	hashes = hash_file.read().splitlines()
	for user_hash in hashes:
		username = user_hash.split(":")[0]
		# print(username)
		hash = user_hash.split(":")[1]
		# print(hash)
		user_dict[username] = hash

# for user,hash in user_dict.items():
	# print(user,hash)

for passwords in common_pass:
	hash_password = hashlib.sha256(passwords.encode('utf-8')).hexdigest()
	for user,hash in user_dict.items():
		if(hash_password==hash):
			print(f'Hash Found\n{user}:{passwords}')
end_time = time.time()
print(f'Took {end_time-start_time:.2f} seconds to crack the passwords!')
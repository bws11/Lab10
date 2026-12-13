import hashlib
# Ask user for input
message = input("Enter a message: ")
# Compute SHA-256 hash
hash_object = hashlib.sha256(message.encode())
hash_hex = hash_object.hexdigest()
print("SHA-256 hash:", hash_hex)
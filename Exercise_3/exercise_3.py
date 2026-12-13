import hashlib

user_input: str = "Hello, world!"

hash_object: hashlib._Hash = hashlib.sha256(user_input.encode())
hash_hex: str = hash_object.hexdigest()

print("SHA-256 hash:", hash_hex)

def has_changed(message: str, given_hash: str) -> bool:
    # Uses != so that the response makes more sense
    # True = Changed
    # False = Un-changed
    return hashlib.sha256(message.encode()).hexdigest() != given_hash

fake_user_input: str = "hello, world"
fake_hash = hashlib.sha256(fake_user_input.encode()).hexdigest()

print(has_changed(user_input, fake_hash))


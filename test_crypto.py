from crypto import encrypt_message, decrypt_message

message = "Hello Hamse"

encrypted = encrypt_message(message)
print("Encrypted:", encrypted)

decrypted = decrypt_message(encrypted)
print("Decrypted:", decrypted)

import os
from cryptography.fernet import Fernet

# Configuração
arquivos_alvo = ["segredo.txt"]
key = Fernet.generate_key()

with open("chave.key", "wb") as chave_arquivo:
    chave_arquivo.write(key)

for file_name in arquivos_alvo:
    try:
        with open(file_name, "rb") as file:
            file_data = file.read()
        fernet = Fernet(key)
        encrypted_data = fernet.encrypt(file_data)
        with open(file_name, "wb") as file:
            file.write(encrypted_data)
        print(f"{file_name} criptografado com sucesso!")
    except FileNotFoundError:
        print(f"{file_name} não encontrado (modo simulação).")

import os
from cryptography.fernet import Fernet

arquivos_alvo = ["segredo.txt"]

try:
    with open("chave.key", "rb") as chave_arquivo:
        key = chave_arquivo.read()

    for file_name in arquivos_alvo:
        try:
            with open(file_name, "rb") as file:
                encrypted_data = file.read()
            fernet = Fernet(key)
            decrypted_data = fernet.decrypt(encrypted_data)
            with open(file_name, "wb") as file:
                file.write(decrypted_data)
            print(f"{file_name} restaurado com sucesso!")
        except Exception as e:
            print(f"Erro ao descriptografar: {e}")
except FileNotFoundError:
    print("Chave não encontrada.")

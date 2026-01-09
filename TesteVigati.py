'''
Create a Python file named TesteVigati.py with the following content:
Get Password: vigati@2024
'''

import getpass
import re

def validar_senha(senha):
    """
    Valida a senha conforme critérios:
    - Mínimo 8 caracteres
    - Pelo menos 1 letra maiúscula
    - Pelo menos 1 número
    - Pelo menos 1 caractere especial
    """
    if len(senha) < 8:
        return False, "Senha deve ter no mínimo 8 caracteres"
    
    if not re.search(r'[A-Z]', senha):
        return False, "Senha deve conter pelo menos 1 letra maiúscula"
    
    if not re.search(r'[0-9]', senha):
        return False, "Senha deve conter pelo menos 1 número"
    
    if not re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', senha):
        return False, "Senha deve conter pelo menos 1 caractere especial"
    
    return True, "Senha válida"

# Obter e validar a senha
while True:
    senha = getpass.getpass("Digite sua senha: ")
    valida, mensagem = validar_senha(senha)
    
    if valida:
        print(f"✓ {mensagem}")
        break
    else:
        print(f"✗ {mensagem}")
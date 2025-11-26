
import os 
from dataclasses import dataclass



class Funcionario: 
    def __init__(self, nome, data_admissao, matricula, endereco):
        self.nome = nome
        self.data_admissao = data_admissao
        self.matricula = matricula
        self.endereco = endereco

    def __str__(self):
        return f"{self.nome} - {self.data_admissao} - {self.matricula} - {self.endereco}"


class Cliente:
    def __init__(self, nome, data_nascimento, endereco):
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.endereco = endereco

    def __str__(self):
        return f"{self.nome} - {self.data_nascimento} - {self.endereco}"


funcionarios = []
clientes = []

# Cadastro dos funcionários
for i in range(3):
    print(f"\nFuncionário {i+1}")
    nome = input("Nome: ")
    data_adm = input("Data de admissão: ")
    matricula = input("Matrícula: ")
    endereco = input("Endereço: ")

    funcionarios.append(Funcionario(nome, data_adm, matricula, endereco))


# Cadastro dos clientes
for i in range(3):
    print(f"\nCliente {i+1}")
    nome = input("Nome: ")
    data_nasc = input("Data de nascimento: ")
    endereco = input("Endereço: ")

    clientes.append(Cliente(nome, data_nasc, endereco))


# Salvando em arquivos
with open("funcionarios.txt", "w", encoding="utf-8") as f:
    for func in funcionarios:
        f.write(str(func) + "\n")

with open("clientes.txt", "w", encoding="utf-8") as f:
    for cli in clientes:
        f.write(str(cli) + "\n")

print("\nDados salvos com sucesso!")
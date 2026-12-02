
import os

class Lista:
    count = 0
    coisas = []
    def __init__ (self,nome):
        self.nome = nome
        Lista.count += 1

    @classmethod
    def create(cls,nome):
        if cls.count == 0:
            return cls(nome) 
        else:
            print("Já existe uma lista")
            return None

    def insert(self,coisa):
        _saida = ""
        if coisa in self.coisas:
            _saida = "Esse elemeto já existe na lista"
        else:
            self.coisas.append(coisa)
            _saida = f"{coisa} foi adicionado com sucesso\n"
        print (_saida)

    def remove(self,coisa):
        _saida = ""
        if coisa in self.coisas:
            self.coisas.remove(coisa)
            _saida = f"{coisa} foi removido com sucesso"
        else:
            _saida = f"{coisa} não existe na lista"

        print(_saida)

    def view(self):
        clean()
        if len(self.coisas) != 0:
            for i, coisa in enumerate(self.coisas,start=1):
                print( f"{i} - {coisa}")
        else:
            print("A lista esta vazia")


def clean():
    os.system("cls")


def main():
    userList = Lista.create("UserList")
    _exit = False
    while _exit == False:
        print(f"O que Deseja fazer")
        print(f"1 - Ver a lista")
        print(f"2 - Adicionar algo a lista")
        print(f"3 - Excluir algo da lista")
        print(f"4 - Finalizar programa")
        _resposta = input("\n")

        match _resposta:
        
            case "1":
                clean()
                userList.view()
                input("\nAperte enter para voltar ao menu inicial")
                clean()
            case "2":
                _certeza = False
                while _certeza == False:
                    userList.view()
                    _adcionar = input(f"O que deseja adicionar a lista? \n")
                    clean()
                    _confirmação = input(f"Tem certeza que deseja adicionar {_adcionar}? \n 1 - Sim \n 2 - Não \n")
                    match _confirmação:
                        case "1":
                            clean()
                            userList.insert(_adcionar)
                            input("Aperte enter para voltar ao menu inicial")
                            _certeza = True
                
                        case "2":
                            None
                clean()
            case "3":
                _certeza = False
                while _certeza == False:
                    clean()
                    userList.view()
                    _resposta = input("Qual elemento deseja excluir? (Escreva exatamente como esta na lista) \n")
                    clean()
                    _confirmação = input(f"Tem certeza que deseja apagar o elemento {_resposta}? \n1-Sim \n2-Não\n" )
                    match _confirmação:
                        case "1":
                            clean()
                            userList.remove(_resposta)
                            input("Aperte Enter para voltar ao menu")
                            _certeza = True

                        case "2":
                            None
                clean()
            case "4":
                clean()
                quit()
                

            case _:
                clean()
                print("Essa opçãop nãe é valida, tente novamente \n")
main()
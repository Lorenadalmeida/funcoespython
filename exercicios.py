#questao 1
def saudacao():
    print("Olá, bem-vindo ao Python!")
saudacao()



#questao 2
def dobro(numero):
    return numero * 2

print(dobro(5))
print(dobro(10))



#questao 3 
def soma(a, b):
    return a + b



print(soma(10, 20))



#questao 4
def mensagem(nome="visitante"):
    print(f"Olá, {nome}!")

mensagem("Lorena")
mensagem()


#questao 5 
def operacoes(a, b):
    soma = a + b
    subtracao = a - b
    multiplicacao = a * b
    return soma, subtracao, multiplicacao

print(operacoes(10, 5)) 


#questao 6 
def media(*numeros):
    return sum(numeros) / len(numeros) if numeros else 0

print(media(10, 20, 30))  
print(media(5, 10, 15, 20, 25))  
print(media(1, 2, 3, 4, 5, 6, 7)) 


#questao 7 
def dados_pessoais(**kwargs):
    for chave, valor in kwargs.items():
        print(f"{chave}: {valor}")

dados_pessoais(nome="Ana", idade=25, cidade="Recife")



#questao 8 
def calculadora(a, b, operacao):
    def somar(x, y): return x + y
    def subtrair(x, y): return x - y 
    def multiplicar(x, y): return x * y
    def dividir(x, y): return x / y if y != 0 else "erro: divisão por zero"

    if operacao == "soma":
        return somar(a, b)
    elif operacao == "subtracao":
        return subtrair(a, b)
    elif operacao == "multiplicacao":
        return multiplicar(a, b)
    elif operacao == "divisao":
        return dividir(a, b)
    else:
        return "Operação inválida"
    
print(calculadora(10, 5, "soma"))
print(calculadora(10, 5, "divisao"))

#questão 9 
def aplicar_operacao(a, b, funcao):
    return funcao(a, b)

def soma_op(a, b): return a + b
def mult_op(a, b): return a * b

print(aplicar_operacao(3, 4, soma_op))  
print(aplicar_operacao(3, 4, mult_op)) 



    
    
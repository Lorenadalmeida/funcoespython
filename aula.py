# 1Criando uma Função
#Para definir uma função, usamos a palavra-chave def seguida pelo nome da função e parênteses. Dentro dos parênteses, podemos incluir parâmetros (opcionais).
def saudacao(nome):
    print(f"Olá, {nome}!")

#2. Funções com Retorno
Se você quiser que a função devolva um valor, use a palavra-chave return.
def soma(a, b):
    return a + b

#3. Parâmetros Padrão
Você pode definir valores padrão para os parâmetros.
def apresentar(nome, idade=18):
    print(f"Meu nome é {nome} e tenho {idade} anos.")

#4. Funções Lambda
Funções anônimas (ou lambdas) são úteis para operações simples.
quadrado = lambda x: x ** 2

#5. Funções de Ordem Superior
Funções podem receber outras funções como argumentos ou retorná-las.
def aplicar_funcao(func, valor):
    return func(valor)
dobro = lambda x: x * 2
print(aplicar_funcao(dobro, 5)) 
def somar(numero_a, numero_b):
    return numero_a + numero_b

def subtrair(numero_a, numero_b):
    return numero_a - numero_b

def multiplicar(numero_a, numero_b):
    return numero_a * numero_b

def dividir(numero_a, numero_b):
    if numero_b == 0:
        raise ZeroDivisionError
    return numero_a / numero_b

def calculadora():
    try:
        numero_a = float(input('Digite o primeiro número: '))
        operacao = input('Digite a operação desejada (+, -, *, /): ')  
        numero_b = float(input('Digite o segundo número: '))

        if operacao == "+":
            resultado = somar(numero_a, numero_b)
            
        elif operacao == '-':
            resultado = subtrair(numero_a, numero_b)
            
        elif operacao == '*':
            resultado = multiplicar(numero_a, numero_b)
            
        elif operacao == '/':
            resultado = dividir(numero_a, numero_b)

        else:
            print('Operação inválida!')
            return
        
        print(f'Resultado: {resultado:.2f}')
        
    except ValueError:
        print('Erro: Entrada inválida. Digite apenas números!')

    except ZeroDivisionError:
        print('Erro: Divisão por zero não é permitida!')

calculadora()
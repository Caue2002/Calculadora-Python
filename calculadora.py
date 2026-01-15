# calculadora.py

def main():
    print('=== CALCULADORA ===')
    print('+ Adição')
    print('- Subtração')
    print('* Multiplicação')
    print('/ Divisão')
    print('Pressione qualquer outra tecla para sair.\n')

    op = input('Qual operação deseja realizar? ')

    if op not in ['+', '-', '*', '/']:
        print('Encerrando o programa...')
        return

    try:
        x = float(input('Digite o primeiro valor: '))
        y = float(input('Digite o segundo valor: '))
    except ValueError:
        print('Erro: digite apenas números.')
        return

    if op == '+':
        res = x + y
        print(f'Resultado: {x} + {y} = {res}')
    elif op == '-':
        res = x - y
        print(f'Resultado: {x} - {y} = {res}')
    elif op == '*':
        res = x * y
        print(f'Resultado: {x} x {y} = {res}')
    elif op == '/':
        if y == 0:
            print('Erro: divisão por zero não é permitida.')
            return
        res = x / y
        print(f'Resultado: {x} / {y} = {res}')


if __name__ == "__main__":
    main()

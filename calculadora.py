selecao = 16
while selecao != 5 :
    print("Calculadora simples de 2 digitos")
    try:
            selecao = int(input("digite qual operação você quer 1-soma 2-divisao 3- multiplicacao 4-potencia 5- sair do sistema"))                  
            match selecao:
                case 1:
                    num1 = int(input("digite o primeiro valor "))
                    num2 = int(input("digite o segundo valor "))
                    resultado = num1 + num2
                    print(f"o resultado da soma {num1} + {num2} = {resultado}")
                case 2:
                    num1 = int(input("digite o primeiro valor "))
                    num2 = int(input("digite o segundo valor "))
                    if num2 == 0: 
                        print("divisão por zero nao existe")
                        break
                    resultado = num1 / num2
                    print(f"o resultado da soma {num1} / {num2} = {resultado}")
                case 3:
                    num1 = int(input("digite o primeiro valor "))
                    num2 = int(input("digite o segundo valor "))
                    resultado = num1 * num2
                    print(f"o resultado da soma {num1} X {num2} = {resultado}")
                case 4:
                    num1 = int(input("digite o primeiro valor "))
                    num2 = int(input("digite o segundo valor "))
                    resultado = pow(num1,num2)
                    print(f"o resultado da soma {num1} elevado a {num2} = {resultado}")
                case 5:
                    print("Obrigado por utilizar o sistema")
                    selecao = 5
                case _:
                    print("digite um valor válido")
    except ValueError:
        print("Digite um valor válido!!")
  


    
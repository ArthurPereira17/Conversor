def converter_temperatura(valor, de_unidade, para_unidade):
    """Converte entre Celsius, Fahrenheit e Kelvin"""
    if de_unidade == "C" and para_unidade == "F":
        return (valor * 9/5) + 32
    elif de_unidade == "F" and para_unidade == "C":
        return (valor - 32) * 5/9
    elif de_unidade == "C" and para_unidade == "K":
        return valor + 273.15
    elif de_unidade == "K" and para_unidade == "C":
        return valor - 273.15
    elif de_unidade == "F" and para_unidade == "K":
        return (valor - 32) * 5/9 + 273.15
    elif de_unidade == "K" and para_unidade == "F":
        return (valor - 273.15) * 9/5 + 32
    else:
        return valor

def converter_comprimento(valor, de_unidade, para_unidade):
    """Converte unidades de comprimento"""
    unidades = {
        "m": 1,
        "km": 1000,
        "cm": 0.01,
        "mm": 0.001,
        "mi": 1609.34,
        "ft": 0.3048
    }
    
    metros = valor * unidades[de_unidade]
    return metros / unidades[para_unidade]

def main():
    print("=== CONVERSOR DE UNIDADES ===")
    
    while True:
        print("\nEscolha o tipo de conversão:")
        print("1. Temperatura")
        print("2. Comprimento")
        print("3. Sair")
        
        opcao = input("\nOpção: ")
        
        if opcao == "1":
            print("\nUnidades: C (Celsius), F (Fahrenheit), K (Kelvin)")
            valor = float(input("Valor: "))
            de_unidade = input("De: ").upper()
            para_unidade = input("Para: ").upper()
            
            resultado = converter_temperatura(valor, de_unidade, para_unidade)
            print(f"Resultado: {resultado:.2f}°{para_unidade}")
            
        elif opcao == "2":
            print("\nUnidades: m (metros), km (quilômetros), cm (centímetros)")
            print("          mm (milímetros), mi (milhas), ft (pés)")
            valor = float(input("Valor: "))
            de_unidade = input("De: ").lower()
            para_unidade = input("Para: ").lower()
            
            resultado = converter_comprimento(valor, de_unidade, para_unidade)
            print(f"Resultado: {resultado:.2f} {para_unidade}")
            
        elif opcao == "3":
            print("Até logo!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
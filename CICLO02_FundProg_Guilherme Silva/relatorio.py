#  EXERCÍCIO 04

def calcular_imc_medio(lista_imcs: list[float]) -> float:

    soma = 0.0
    quantidade = 0

    for imc in lista_imcs:
        soma += imc
        quantidade += 1

    if quantidade == 0:
        return 0.0   

    media = soma / quantidade
    return round(media,1)


def contar_classificacoes(lista_imcs: list[float]):
    abaixo = 0
    normal = 0
    sobrepeso = 0
    obesidade = 0

    for imc in lista_imcs:
        if imc < 18.5:
            abaixo += 1
        elif imc < 25.0:
            normal += 1
        elif imc < 30.0:
            sobrepeso += 1
        else:
            obesidade += 1

    return abaixo, normal, sobrepeso, obesidade                    


def relatorio_diaria_clinica(nome_unidade: str, lista_imcs: list[float]) -> None:

    print("====================================")  
    print(f"RELATÓRIO - TURNO: {nome_unidade.upper()}")
    print("====================================")  

    quantidade = 0
    for _ in lista_imcs:
        quantidade += 1

    if quantidade == 0:
        print("Nenhum paciente triado ainda.") 
        print("====================================")
        return   

    imc_medio = calcular_imc_medio(lista_imcs)
    abaixo, normal, sobrepeso, obesidade = contar_classificacoes(lista_imcs)

    print(f"Pacientes triados : {quantidade}")
    print(f"IMC médio         : {imc_medio}")
    print("------------------------------------")
    print(f"Abaixo do peso    : {abaixo}")
    print(f"Peso normal       : {normal}")
    print(f"Sobrepeso         : {sobrepeso}")
    print(f"Obesidade         : {obesidade}")
    print("====================================")

# Uso esperado
imcs_manha = [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0]
relatorio_diaria_clinica("Manhã", imcs_manha)

print()

relatorio_diaria_clinica("Tarde", [])
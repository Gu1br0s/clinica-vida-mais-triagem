# TERCEIRO EXERCÍCIO



#  EXERCÍCIO 01

def calcular_imc(peso_kg: float, altura_m: float) -> float:
    if peso_kg <= 0 or altura_m <= 0:
        return -1.0

    imc = peso_kg / (altura_m) ** 2 
    return round(imc,1)


# Uso esperado
# imc = calcular_imc(70, 1.75)
# print(f"IMC: {imc}")

# imc2 = calcular_imc(95, 1.70)
# print(f"IMC: {imc2}")

# invalido = calcular_imc(-5, 1.70)
# print(f"IMC: {invalido}")




# EXERCÍCIO 02

def classificar_imc(imc, verificar_risco=True):

    if imc < 18.5:
        classificacao = "Abaixo do peso"

    elif imc < 25.0:
        classificacao = "Peso normal ✅"    

    elif imc < 30.0:
        classificacao = "Sobrepeso ⚠️"

    else:
        classificacao = "Obesidade ❌"        


    if verificar_risco and imc >= 30.0:
        alerta = "Risco cardiovascular elevado"   

    else:
        alerta = ""     

    return classificacao, alerta

# Uso esperado
# classif, alerta = classificar_imc(22.9)
# print(f"{classif} {alerta}")

# classif2, alerta2 = classificar_imc(32.9)
# print(f"{classif2} {alerta2}")

# classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
# print(f"{classif3} {alerta3}")




# EXERCÍCIO 03
def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None:
    imc = calcular_imc(peso,altura)
    classificacao, alerta = classificar_imc(imc) 

    if alerta:
        linha_classif = f"{classificacao} {alerta}"
    else:
        linha_classif = classificacao     


    print("====================================")    
    print("      CLÍNICA VIDA+ - TRIAGEM")
    print("====================================")  
    print(f"Paciente : {nome}")
    print(f"Idade    : {idade} anos")
    print(f"Peso/Alt : {peso} kg / {altura} m")
    print("------------------------------------")
    print(f"IMC      : {imc}")
    print(f"Classificação : {linha_classif}")
    print("====================================") 


# Uso esperado
emitir_ficha("Maria Souza", 34, 70, 1.75)
print()
emitir_ficha("João Pedro", 45, 95, 1.70)    
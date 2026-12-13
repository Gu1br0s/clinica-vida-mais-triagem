# QUINTO EXERCÍCIO

#  EXERCÍCIO 01

def calcular_imc(peso_kg: float, altura_m: float) -> float:
    if peso_kg <= 0 or altura_m <= 0:
        return -1.0

    imc = peso_kg / (altura_m) ** 2 
    return round(imc,1)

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


#  EXERCÍCIO 05
def verificar_pressao(sistolica: int,diastolica: int) -> str:
    if sistolica >= 180 or diastolica >= 120:
        return "Crise Hipertensiva"
    elif sistolica >= 140 or diastolica >= 90:
        return "Hipertensão"
    elif sistolica >= 130 or diastolica >= 90:
        return "Pressão Elevada"
    else:
        return "Normal"

def definir_prioridade(classif_imc: str, classif_pressao: str) -> str:
    if classif_pressao == "Crise Hipertensiva":
        return "URGENTE"
    elif classif_imc == "Obesidade" or classif_pressao == "Hipertensão":
        return "Prioritário"
    else:
        return "Normal"

def emitir_ficha_completa(nome: str, idade: int, peso: float, altura: float, sistolica: int, diastolica: int) -> None:
    imc = calcular_imc(peso,altura)
    classif_imc, alerta = classificar_imc(imc)
    classif_pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classif_imc, classif_pressao)

    print("====================================")
    print("   CLÍNICA VIDA+ - FICHA COMPLETA")
    print("====================================")
    print(f"Paciente : {nome}")
    print(f"Idade    : {idade} anos")
    print(f"IMC      : {imc} - {classif_imc}")
    if alerta:
        print(f"Alerta IMC : {alerta}")
    print(f"Pressão    : {sistolica}/{diastolica} mmHg - {classif_pressao}")
    print("------------------------------------")
    print(f"PRIORIDADE : {prioridade}")  
    print("====================================")

# Uso esperado

# Paciente com obesidade e pressão em crise
emitir_ficha_completa(nome="Carlos Andrade", idade = 58, peso = 95, altura = 1.70, sistolica = 185, diastolica = 110)

print()

# Paciente com indicadores normais
emitir_ficha_completa(nome="Beatriz Lima", idade = 29, peso = 60, altura = 1.65, sistolica = 118, diastolica = 76)



    
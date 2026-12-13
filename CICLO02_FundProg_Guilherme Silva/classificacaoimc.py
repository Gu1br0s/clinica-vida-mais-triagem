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
classif, alerta = classificar_imc(22.9)
print(f"{classif} {alerta}")

classif2, alerta2 = classificar_imc(32.9)
print(f"{classif2} {alerta2}")

classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
print(f"{classif3} {alerta3}")
          
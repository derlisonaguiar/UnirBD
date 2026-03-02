import pandas as pd
from difflib import SequenceMatcher # IMPORTA A BIBLIOTECA SEQUENCEMATCHER PARA CALCULAR A SIMILARIDADE ENTRE STRINGS ##


## ========================================= ##
## FUNÇÃO: CALCULAR SIMILARIDADE ENTRE NOMES ##
## ========================================= ##
## ESTA FUNÇÃO RECEBE DOIS NOMES COMO ENTRADA E RETORNA UM VALOR DE SIMILARIDADE ENTRE 0 E 1, ONDE 1 SIGNIFICA QUE OS NOMES SÃO IDÊNTICOS E 0 SIGNIFICA QUE SÃO COMPLETAMENTE DIFERENTES. O VALOR DE SIMILARIDADE É CALCULADO USANDO A BIBLIOTECA SEQUENCEMATCHER, QUE COMPARA AS DUAS STRINGS E CALCULA A PROPORÇÃO DE CARACTERES IGUAIS ENTRE ELAS. #
def similaridade(nome1, nome2):
    return SequenceMatcher(None, nome1, nome2).ratio()


## ========================================= ##
## FUNÇÃO: IDENTIFICAR NOMES PARECIDOS       ##
## ========================================= ##

## ESTA FUNÇÃO LÊ O BANCO DE DADOS SEM DUPLICADOS POR CPF, COMPARA TODOS OS NOMES ENTRE SI USANDO A FUNÇÃO DE SIMILARIDADE, E SALVA UM NOVO ARQUIVO CSV COM OS PARES DE NOMES QUE POSSUEM SIMILARIDADE ACIMA DE UM LIMITE DEFINIDO (POR EXEMPLO, 0.85). O RESULTADO INCLUI OS DOIS NOMES E O VALOR DE SIMILARIDADE ENTRE ELES. #
def identificar_nomes_parecidos(limite=0.85):
    
    ## LER BANCO SEM DUPLICADOS POR CPF ##
    ## O PARAMETRO dtype=str GARANTE QUE A COLUNA NOME SEJA LIDA COMO STRING, O QUE É IMPORTANTE PARA MANTER OS NOMES VAZIOS COMO STRING VAZIA, EM VEZ DE NULO (NA). ##
    df = pd.read_csv("05_banco_sem_duplicados.csv", sep=",", dtype=str)
    
    ## GARANTIR QUE NÃO TENHA VALORES NULOS ##

    df["NOME"] = df["NOME"].fillna("")
    
    nomes = df["NOME"].tolist()
    
    resultado = []
    
    ## COMPARAR TODOS CONTRA TODOS ##
    ## ESSA ETAPA COMPARA CADA NOME COM TODOS OS OUTROS NOMES NA LISTA, CALCULANDO A SIMILARIDADE ENTRE ELES USANDO A FUNÇÃO DE SIMILARIDADE DEFINIDA ANTERIORMENTE. O LOOP É CONFIGURADO PARA EVITAR COMPARAR O MESMO NOME CONSIGO MESMO E PARA NÃO REPETIR AS COMPARAÇÕES (OU SEJA, SE O NOME A FOR COMPARADO COM O NOME B, NÃO VAI COMPARAR O NOME B COM O NOME A NOVAMENTE). ##
    for i in range(len(nomes)):
        for j in range(i + 1, len(nomes)):
            
            nome1 = nomes[i]
            nome2 = nomes[j]
            
            ## IGNORAR NOMES VAZIOS ##
            if nome1 == "" or nome2 == "":
                continue
            
            score = similaridade(nome1, nome2)
            
            ## FILTRO DE SIMILARIDADE ##
            if score >= limite and nome1 != nome2:
                resultado.append({
                    "NOME_1": nome1,
                    "NOME_2": nome2,
                    "SIMILARIDADE": round(score, 2)
                })
    
    ## CRIAR DATAFRAME ##
    df_parecidos = pd.DataFrame(resultado)
    
    ## SALVAR CSV FINAL ##
    df_parecidos.to_csv("06_nomes_parecidos.csv", index=False)
    
    print("ARQUIVO COM NOMES PARECIDOS GERADO COM SUCESSO.")


## ========================================= ##
## EXECUÇÃO DO PROGRAMA                      ##
## ========================================= ##
if __name__ == "__main__":
    identificar_nomes_parecidos(limite=0.85) ## VOCÊ PODE AJUSTAR O LIMITE DE SIMILARIDADE CONFORME NECESSÁRIO, POR EXEMPLO, 0.90 PARA SER MAIS RIGOROSO OU 0.80 PARA SER MAIS FLEXÍVEL. #
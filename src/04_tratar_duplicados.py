import pandas as pd


## ========================================= ##
## FUNÇÃO: TRATAR DUPLICADOS POR CPF         ##
## ========================================= ##

## ESTA FUNÇÃO LÊ O BANCO DE DADOS COM OS CPFS PADRONIZADOS, IDENTIFICA OS REGISTROS QUE POSSUEM CPFS DUPLICADOS, SALVA UM RELATÓRIO COM ESSES REGISTROS DUPLICADOS E, EM SEGUIDA, REMOVE OS DUPLICADOS MANTENDO APENAS O PRIMEIRO REGISTRO DE CADA CPF, SALVANDO UM NOVO ARQUIVO COM O BANCO DE DADOS SEM DUPLICADOS. #
def tratar_duplicados():
    
    ## LER ARQUIVO ANTERIOR ##
    ## O PARAMETRO dtype=str GARANTE QUE A COLUNA CPF SEJA LIDA COMO STRING, O QUE É IMPORTANTE PARA MANTER OS CPFS VAZIOS COMO STRING VAZIA, EM VEZ DE NULO (NA). ##
    df = pd.read_csv("03_banco_cpf_padronizado.csv", sep=",", dtype=str)
    
    ## GARANTIR QUE CPF VAZIO SEJA STRING ##
    ## ESSA ETAPA É IMPORTANTE PARA MANTER OS CPFS VAZIOS COMO STRING VAZIA, EM VEZ DE NULO (NA), O QUE FACILITA A IDENTIFICAÇÃO DE DUPLICADOS APENAS ENTRE OS CPFS PREENCHIDOS. ##
    df["CPF"] = df["CPF"].fillna("")
    
    ## ========================================= ##
    ## 1️⃣ IDENTIFICAR POSSÍVEIS DUPLICADOS       ##
    ## ========================================= ##
    
    ## SELECIONAR APENAS CPFS NÃO VAZIOS ##
    ## ESSA ETAPA GARANTE QUE A IDENTIFICAÇÃO DE DUPLICADOS SEJA FEITA APENAS ENTRE OS REGISTROS QUE POSSUEM CPFS PREENCHIDOS, IGNORANDO OS REGISTROS COM CPF VAZIO. ##
    df_com_cpf = df[df["CPF"] != ""]
    
    ## ENCONTRAR CPFS DUPLICADOS ##
    ## O PARÂMETRO keep=False FAZ COM QUE TODOS OS REGISTROS DUPLICADOS SEJAM MARCADOS COMO DUPLICADOS, EM VEZ DE MANTER APENAS O PRIMEIRO OU O ÚLTIMO. ##
    duplicados = df_com_cpf[
        df_com_cpf.duplicated(subset=["CPF"], keep=False)
    ]
    
    ## SALVAR RELATÓRIO DE DUPLICADOS ##
    ## ESSA ETAPA GERA UM ARQUIVO CSV CHAMADO "04_cpfs_duplicados.csv" QUE CONTÉM TODOS OS REGISTROS QUE POSSUEM CPFS DUPLICADOS, O QUE PERMITE ANALISAR QUAIS REGISTROS ESTÃO REPETIDOS ANTES DE REALIZAR A REMOÇÃO DOS DUPLICADOS. #
    duplicados.to_csv("04_cpfs_duplicados.csv", index=False)
    
    ## ========================================= ##
    ## 2️⃣ REMOVER DUPLICADOS                    ##
    ## ========================================= ##
    
    ## MANTER APENAS O PRIMEIRO REGISTRO ##
    ## O PARÂMETRO keep="first" FAZ COM QUE APENAS O PRIMEIRO REGISTRO DE CADA CPF DUPLICADO SEJA MANTIDO, E OS REGISTROS SUBSEQUENTES SEJAM REMOVIDOS. ##
    df_sem_duplicados = df.drop_duplicates(
        subset=["CPF"],
        keep="first"
    )
    
    ## SALVAR BANCO FINAL TRATADO ##
    ## ESSA ETAPA GERA UM ARQUIVO CSV CHAMADO "05_banco_sem_duplicados.csv" QUE CONTÉM O BANCO DE DADOS FINAL APÓS A REMOÇÃO DOS REGISTROS DUPLICADOS, MANTENDO APENAS O PRIMEIRO REGISTRO DE CADA CPF. #
    df_sem_duplicados.to_csv("05_banco_sem_duplicados.csv", index=False)
    
    print("PROCESSO CONCLUÍDO:")
    print("- ARQUIVO COM CPFS DUPLICADOS GERADO.")
    print("- BANCO FINAL SEM DUPLICADOS GERADO.")


## ========================================= ##
## EXECUÇÃO DO PROGRAMA                      ##
## ========================================= ##
if __name__ == "__main__":
    tratar_duplicados()
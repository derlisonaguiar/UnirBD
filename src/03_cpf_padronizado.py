import pandas as pd
import re


## ========================================= ##
## FUNÇÃO: PADRONIZAR CPF                    ##
## ========================================= ##]

## ESTA FUNÇÃO RECEBE UM VALOR DE CPF, VERIFICA SE ELE É VAZIO OU NULO, CONVERTE PARA STRING, REMOVE QUALQUER CARACTERE QUE NÃO SEJA NÚMERO E RETORNA O CPF LIMPO E PADRONIZADO. SE O CPF FOR VAZIO OU NULO, A FUNÇÃO RETORNA UMA STRING VAZIA, MANTENDO O CAMPO VAZIO NO BANCO DE DADOS. ##
def padronizar_cpf(cpf):
    
    ## VERIFICA SE ESTÁ VAZIO OU NULO ##
    ## SE O VALOR FOR NULO (NA) OU VAZIO, A FUNÇÃO VAI RETORNAR UMA STRING VAZIA, MANTENDO O CAMPO VAZIO NO BANCO DE DADOS. ##
    if pd.isna(cpf) or str(cpf).strip() == "":
        return ""  # MANTÉM VAZIO
    
    ## CONVERTE PARA STRING ##
    ## ESSA ETAPA GARANTE QUE O VALOR SEJA TRATADO COMO TEXTO, O QUE É IMPORTANTE PARA A REMOÇÃO DE CARACTERES NÃO NUMÉRICOS. ##
    cpf = str(cpf)
    
    ## REMOVE TUDO QUE NÃO FOR NÚMERO ##
    ## ESSA ETAPA GARANTE QUE O CPF ESTEJA LIMPO, REMOVENDO PONTOS, HÍFENS, ESPAÇOS OU QUALQUER OUTRO CARACTERE QUE NÃO SEJA UM NÚMERO. ##
    cpf_limpo = re.sub(r'\D', '', cpf)
    
    return cpf_limpo


## ========================================= ##
## FUNÇÃO PRINCIPAL                          ##
## ========================================= ##
def main():
    
    ## LER ARQUIVO PADRONIZADO ANTERIOR ##
    df = pd.read_csv("02_banco_padronizado.csv", sep=",", dtype=str)
    
    ## VERIFICA SE A COLUNA CPF EXISTE ##
    if "CPF" in df.columns:
        
        ## APLICAR PADRONIZAÇÃO ##
        df["CPF"] = df["CPF"].apply(padronizar_cpf)
        
        ## SALVAR NOVO ARQUIVO ##
        df.to_csv("03_banco_cpf_padronizado.csv", index=False)
        
        print("CPF PADRONIZADO COM SUCESSO.")
    
    else:
        print("COLUNA 'CPF' NÃO ENCONTRADA.")


## EXECUÇÃO DO PROGRAMA ##
if __name__ == "__main__":
    main()
import pandas as pd # IMPORTA A BIBLIOTECA PANDAS PARA MANIPULAÇÃO DE DADOS EM DATAFRAMES ##
import os # IMPORTA A BIBLIOTECA OS PARA VERIFICAÇÃO DE EXISTÊNCIA DE ARQUIVOS E 
#MANIPULAÇÃO DE CAMINHOS ##


## ========================================= ##
## FUNÇÃO: LER CSV SE EXISTIR                ##
## ========================================= ##

## EXEMPLO: SE O SEPARADOR FOR PONTO E VÍRGULA, CORRIGIR PARA sep=";" ##
## SEPARAR POR VIRGULA É O MAIS COMUM, MAS DEPENDE DO FORMATO DO SEU ARQUIVO CSV ##
## SEPARAR POR VIRGULA SE TIVER MAIS DE UM BANCO DADOS, POIS É O MAIS COMUM PARA ARQUIVOS CSV ##
##  SE ARQUIVO DEVE ESTAR NA MESMA PASTA DO PROGRAMA, CASO CONTRÁRIO,
#  INFORMAR O CAMINHO COMPLETO DO ARQUIVO ##
## SEU NOME DO ARQUIVO DEVE ESTÁ "EXEMPLO.CSV" ##
def ler_csv(nome_arquivo): ##SE O NOME DO ARQUIVO FOR DIFERENTE, CORRIGIR AQUI##
    
    ## VERIFICA SE O ARQUIVO EXISTE ##
    if os.path.exists(nome_arquivo):
        
        print(f"{nome_arquivo} CARREGADO COM SUCESSO.")
        
        ## LEITURA DO CSV ##
        df = pd.read_csv(nome_arquivo, sep=",")
        
        ## REMOVER COLUNA DESNECESSÁRIA (SE EXISTIR) ##
        ## PONHA AQUI O NOME DA COLUNA QUE VOCÊ QUER REMOVER,
        # SE HOUVER ALGUMA QUE NÃO SEJA NECESSÁRIA PARA A ANÁLISE ##
        ## "nome da coluna" É APENAS UM EXEMPLO, CORRIGIR PARA O NOME REAL
        # DA COLUNA QUE VOCÊ QUER REMOVER ##
         # se eu nao quiser remover nenhuma coluna,
        # APENAS COMENTE ESSA LINHA OU REMOVA-A COMPLETAMENTE ##
        ## ERROS="IGNORE" SIGNIFICA QUE SE A COLUNA NÃO EXISTIR,
        #  O PROGRAMA VAI IGNORAR E CONTINUAR SEM GERAR ERRO ##
        df = df.drop(columns=["nome da coluna"], errors="ignore") ## AQUI EU SÓ REMOVI ESSA COLUNA, POIS SÃO USEI TRES BANCO DA DADOS
        # DIFERENTES E TEM UMA COLUNA QUE EXISTE NOS TRÊS BANCOS DADOS E PODEM SER PARECIDAS, ONDE É RELEVANTE
        # PARA A ANÁLISE, ENTÃO EU DECIDI REMOVER ESSA COLUNA PARA EVITAR CONFUSÃO, MAS SE VOCÊ QUISER MANTER, APENAS COMENTE ESSA LINHA OU REMOVA-A COMPLETAMENTE ##
        ## CLARO DEPOIS DE TUDO FEITO, COM MEU DATAFRAME JA UNIFICADO, EU VOU POR ESSA CLUNA COM NOVOS "IDS".
        return df ## RETORNA O DATAFRAME LIDO ##
    
    else:
        print(f"{nome_arquivo} NÃO ENCONTRADO. IGNORANDO.") ## SE O ARQUIVO NÃO EXISTIR,
        #O PROGRAMA VAI IMPRIMIR UMA MENSAGEM E IGNORAR ESSE ARQUIVO, CONTINUANDO COM OS OUTROS ##
        return None


## ========================================= ##
## FUNÇÃO: UNIFICAR BANCOS                   ##
## ========================================= ##
def unificar_bancos(lista_de_dataframes):
    
    ## REMOVE VALORES NULOS ##
    dataframes_validos = [df for df in lista_de_dataframes if df is not None]## ESSA LINHA FILTRA 
    #APENAS OS DATAFRAMES QUE FORAM LIDOS COM SUCESSO, IGNORANDO OS NULOS 
    ##(QUE SÃO OS ARQUIVOS NÃO ENCONTRADOS) ##
    
    ## SE EXISTIR PELO MENOS UM BANCO ##
    if dataframes_validos:
        
        ## CONCATENA OS DADOS ##
        banco_unificado = pd.concat(dataframes_validos, ignore_index=True)
        
        ## SALVA O ARQUIVO FINAL ##
        ## O NOME DO ARQUIVO DE SAÍDA É "01_banco_unificado.csv",
        # MAS VOCÊ PODE MUDAR SE QUISER ##
        banco_unificado.to_csv("01_banco_unificado.csv", index=False)
        
        print("BANCO DE DADOS UNIFICADO CRIADO COM SUCESSO!")
    
    else:
        print("NENHUM ARQUIVO ENCONTRADO. NADA FOI CRIADO.")


## ========================================= ##
## FUNÇÃO PRINCIPAL                          ##
## ========================================= ##
def main():
    
    ## NOMES CORRETOS DOS ARQUIVOS ##
    arquivos = ["fcc.csv", "esclusive.csv", "prime.csv"] ## SE OS NOMES DOS ARQUIVOS
    #FOREM DIFERENTES, CORRIGIR AQUI ## 
    ## EXEMPLO: SE O NOME DO ARQUIVO FOR "banco1_1.csv", CORRIGIR PARA "banco1_1.csv" ##
    
    dataframes = [] ## LISTA PARA ARMAZENAR OS DATAFRAMES LIDOS ##
    
    ## LÊ CADA ARQUIVO ##
    for arquivo in arquivos:
        df = ler_csv(arquivo)
        dataframes.append(df) ## ADICIONA O DATAFRAME LIDO À LISTA #
        #MESMO SE FOR NULO (CASO O ARQUIVO NÃO EXISTA) ##
    
    ## UNIFICA OS QUE EXISTIREM ##
    unificar_bancos(dataframes)


## EXECUÇÃO DO PROGRAMA ##
## SE VOCÊ ESTIVER USANDO UM AMBIENTE DE DESENVOLVIMENTO COMO O JUPYTER NOTEBOOK,
#  VOCÊ PODE CHAMAR A FUNÇÃO main() DIRETAMENTE, SEM PRECISAR DESTA LINHA.
# SE ESTIVER USANDO UM AMBIENTE DE DESENVOLVIMENTO COMO O PYTHON SCRIPT,
# MANTENHA ESTA LINHA PARA GARANTIR QUE O PROGRAMA SEJA EXECUTADO CORRETAMENTE. ##
## ESSA LINHA VERIFICA SE O PROGRAMA ESTÁ SENDO EXECUTADO DIRETAMENTE
# (EM VEZ DE IMPORTADO COMO MÓDULO) E CHAMA A FUNÇÃO main() PARA INICIAR O PROCESSO. ##
if __name__ == "__main__":
    main()
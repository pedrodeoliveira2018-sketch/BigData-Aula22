# import pandas as pd 
import polars as pl
from datetime import datetime

ENDERECO_DADOS = './../DADOS/'



try: 
    inicio = datetime.now()
    print('Obtendo dados ....')
    
    df_bolsa_familia = None
    lista_arquivos = ['202501_NovoBolsaFamilia.csv', '202502_NovoBolsaFamilia.csv']

    for arquivo in lista_arquivos:

        df = pl.read_csv(ENDERECO_DADOS + arquivo, separator=';',encoding='iso-8859-1')
        print(df.head())

        if df_bolsa_familia is None:
            df_bolsa_familia=df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])

    del df 


    print(df_bolsa_familia())
    print(df_bolsa_familia.shape())
    print(df_bolsa_familia())       
    
    
    
    fim= datetime.now()
    print(f'Tempo total de execução : {fim - inicio}')

except  Exception as e:
    print('Erro oa obter dados', e)
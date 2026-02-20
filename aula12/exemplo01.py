import pandas as pd 
import polars as pl
from datetime import datetime

ENDERECO_DADOS = './../DADOS/202501_NovoBolsaFamilia.csv'



try: 
    inicio = datetime.now()
    print('Obtendo dados ....')
    # df_bolsa_familia = pd.read_csv(ENDERECO_DADOS, sep=';',encoding='iso-8859-1')


    
    
    df_bolsa_familia = pl.read_csv(ENDERECO_DADOS, separator=';',encoding='iso-8859-1')
    print(df_bolsa_familia.head())



    fim= datetime.now()
    print(f'Tempo total de execução : {fim - inicio}')  # 0:00:28.441889





except  Exception as e:
    print('Erro oa obter dados', e)
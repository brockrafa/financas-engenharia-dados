import pandas as pd
from sqlalchemy import create_engine, text

pessoa = 'Rafael'

def stocks():
    df = pd.read_csv("./silver/stock.csv",sep=';')

    df['Quantidade'] = df['Quantidade'].str.replace(',','.')
    df['Quantidade'] = df['Quantidade'].astype(float)
    df['Preço unitário'] = df['Preço unitário'].astype(float)

    df.reset_index(drop=True,inplace=True)
    df.drop(columns=['Fonte','Opções'],inplace=True)
    remover = df[df['Quantidade Total'] == 0]['Ativo'].unique()
    df = df[~df['Ativo'].isin(remover)]


    df.to_excel('./gold/movimentacoes_stocks.xlsx')

    usuario = 'automacao'
    senha = 'automacao'
    host = 'localhost'
    porta = '3306'
    banco = 'financas'

    engine = create_engine(f'mysql+pymysql://{usuario}:{senha}@{host}:{porta}/{banco}')

    with engine.connect() as conn:
        conn.execute(text(f"DELETE FROM movimentacoes_stocks where usuario = '{pessoa.capitalize()}'"))
        conn.commit()    

    df.to_sql('movimentacoes_stocks',engine,if_exists='append',index=False)

def fiis():
    df_fii = pd.read_csv("./silver/fiis.csv",sep=';')
    desdobramento_filter = df_fii['Tipo de ordem'] == 'Desdobramento'
    desdobramento = df_fii[desdobramento_filter][['Ativo','Data','Quantidade']].copy()
    df_fii = df_fii[~desdobramento_filter]
    df_fii['Quantidade'] = df_fii['Quantidade'].astype(int)
    df_fii['Preço unitário'] = df_fii['Preço unitário'].astype(float)

    for index,row in desdobramento.iterrows():
        ativo = row['Ativo']
        data = row['Data']
        qtd = row['Quantidade']
        qtd_de = qtd.split("para")[0].split("De")[1]
        qtd_para = qtd.split("para")[1]
        filtro = (df_fii['Ativo'] == ativo) & (df_fii['Data'] <= data)
        df_fii.loc[filtro, 'Quantidade'] = df_fii.loc[filtro, 'Quantidade'] * int(qtd_para)
        df_fii.loc[filtro, 'Preço unitário'] = round(df_fii.loc[filtro, 'Preço unitário'] / int(qtd_para),2)

    df_fii.reset_index(drop=True,inplace=True)
    df_fii.drop(columns=['Fonte','Opções'],inplace=True)
    remover = df_fii[df_fii['Quantidade Total'] == 0]['Ativo'].unique()
    df_fii = df_fii[~df_fii['Ativo'].isin(remover)]

    df_fii.to_excel('./gold/movimentacoes_fiis.xlsx')

    usuario = 'automacao'
    senha = 'automacao'
    host = 'localhost'
    porta = '3306'
    banco = 'financas'

    engine = create_engine(f'mysql+pymysql://{usuario}:{senha}@{host}:{porta}/{banco}')
    
    with engine.connect() as conn:
        conn.execute(text(f"DELETE FROM movimentacoes_fiis where usuario = '{pessoa.capitalize()}'"))
        conn.commit()

    df_fii.to_sql('movimentacoes_fiis',engine,if_exists='append',index=False)

def bdr():
    df = pd.read_csv("./silver/bdr.csv",sep=';')
    df['Quantidade'] = df['Quantidade'].astype(int)
    df['Preço unitário'] = df['Preço unitário'].astype(float)

    df.reset_index(drop=True,inplace=True)
    df.drop(columns=['Fonte','Opções'],inplace=True)
    remover = df[df['Quantidade Total'] == 0]['Ativo'].unique()
    df = df[~df['Ativo'].isin(remover)]


    df.to_excel('./gold/movimentacoes_bdrs.xlsx')

    usuario = 'automacao'
    senha = 'automacao'
    host = 'localhost'
    porta = '3306'
    banco = 'financas'

    engine = create_engine(f'mysql+pymysql://{usuario}:{senha}@{host}:{porta}/{banco}')

    with engine.connect() as conn:
        conn.execute(text(f"DELETE FROM movimentacoes_bdrs where usuario = '{pessoa.capitalize()}'"))
        conn.commit()

    df.to_sql('movimentacoes_bdrs',engine,if_exists='append',index=False)

def acoes():
    df = pd.read_csv("./silver/acao.csv",sep=';')
    desdobramento_filter = df['Tipo de ordem'] == 'Grupamento'
    desdobramento = df[desdobramento_filter][['Ativo','Data','Quantidade']].copy()
    df = df[~desdobramento_filter]

    desdobramento_filter = df['Tipo de ordem'] == 'Agrupamento'
    desdobramento = df[desdobramento_filter][['Ativo','Data','Quantidade']].copy()
    df = df[~desdobramento_filter]

    desdobramento_filter = df['Tipo de ordem'] == 'Desdobramento'
    desdobramento = df[desdobramento_filter][['Ativo','Data','Quantidade']].copy()
    df = df[~desdobramento_filter]

    df['Quantidade'] = df['Quantidade'].astype(int)
    df['Preço unitário'] = df['Preço unitário'].astype(float)

    for index,row in desdobramento.iterrows():
        ativo = row['Ativo']
        data = row['Data']
        qtd = row['Quantidade']
        qtd_de = qtd.split("para")[0].split("De")[1]
        qtd_para = qtd.split("para")[1]
        filtro = (df['Ativo'] == ativo) & (df['Data'] <= data)
        df.loc[filtro, 'Quantidade'] = df.loc[filtro, 'Quantidade'] * int(qtd_para)
        df.loc[filtro, 'Preço unitário'] = round(df.loc[filtro, 'Preço unitário'] / int(qtd_para),2)

    df.reset_index(drop=True,inplace=True)
    df.drop(columns=['Fonte','Opções'],inplace=True)
    remover = df[df['Quantidade Total'] == 0]['Ativo'].unique()
    df = df[~df['Ativo'].isin(remover)]

    df.to_excel('./gold/movimentacoes_acoes.xlsx')

    usuario = 'automacao'
    senha = 'automacao'
    host = 'localhost'
    porta = '3306'
    banco = 'financas'

    engine = create_engine(f'mysql+pymysql://{usuario}:{senha}@{host}:{porta}/{banco}')

    with engine.connect() as conn:
        conn.execute(text(f"DELETE FROM movimentacoes_acoes where usuario = '{pessoa.capitalize()}'"))
        conn.commit()

    df.to_sql('movimentacoes_acoes',engine,if_exists='append',index=False)

def corrige_valores(valor):
    if valor.startswith('R$'):
        valor = valor.replace('R$', '').replace('.', '').replace(',', '.')
        return round(float(valor), 2)
    elif valor.startswith("US$"):
        valor = valor.replace('US$', '').replace('.', '').replace(',', '.')
        return round(float(valor) * 5.5, 2) 
    return valor


df = pd.read_parquet(f"./raw/dados_brutos_{pessoa}.parquet")
df['Data'] = pd.to_datetime(df['Data do lançamento'], format='%d/%m/%Y')

valores_din = ['Preço unitário', 'Total']

for coluna in valores_din:
    df[coluna] = df[coluna].apply(corrige_valores)

df['Usuario'] = pessoa.capitalize()
df_fii = df[df['Tipo de investimento'] == 'FIIs']
df_acao = df[df['Tipo de investimento'] == 'Ações']
df_stock = df[df['Tipo de investimento'] == 'Stocks']
df_bdr= df[df['Tipo de investimento'] == 'BDRs']

df_fii.to_csv('./silver/fiis.csv',sep=';',index=False)
df_acao.to_csv('./silver/acao.csv',sep=';',index=False)
df_stock.to_csv('./silver/stock.csv',sep=';',index=False)
df_bdr.to_csv('./silver/bdr.csv',sep=';',index=False)

acoes()
fiis()
bdr()
stocks()
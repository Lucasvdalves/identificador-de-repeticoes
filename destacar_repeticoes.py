import pandas as pd

def identificar_repeticoes(arquivo, sheet_name):

    df = pd.read_excel(arquivo, sheet_name=sheet_name)
    
    df_split = df.iloc[:, 0].str.split("|", expand=True)
    
    df_split.columns = [f"Col_{i}" for i in range(df_split.shape[1])]
    
    df_split["Col_0"] = df_split["Col_0"].astype(str)
    
    contagem = df_split["Col_0"].value_counts()
    
    ids_acima_12 = contagem[contagem > 12]
    
    if not ids_acima_12.empty:
        pd.set_option("display.max_rows", None)  
        print("ATENÇÃO: Os seguintes identificadores têm mais de 12 repetições:")
        print(ids_acima_12.to_string())
    else:
        print("Nenhum identificador ultrapassa 12 repetições.")
    
    return ids_acima_12

# Exemplo de uso
identificar_repeticoes(r"xpto", 
                        "new sheet")

import pandas as pd
def clean_data(input_path,output_path):
    df=pd.read_csv(input_path)
    df=df.drop_duplicates()
    df['age']=df['age'].fillna(df['age'].median())
    df['billing_amount']=df['billing_amount'].fillna(0)
    df.to_csv(output_path,index='False')
    print('Data Cleaned')





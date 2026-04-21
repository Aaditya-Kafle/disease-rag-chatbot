import pandas as pd

def load_diseases():
    df = pd.read_csv('data/diseases.csv')
    #cleaning the data
    df = df.dropna()
    df['symptoms']=df['symptoms'].str.lower().str.strip()
    df['disease_name'] = df['disease_name'].str.lower().str.strip()

    #combine all info into one searchable content string
    df['content'] = (
        'Disease: ' +df['disease_name'] + '.' +
        'Symptoms:' +df['symptoms'] + '.' +
        df['description'] + ' ' +
        'Severity: ' +df['severity'] + '. '+
        'See: ' +df['specialist'] 
    )
    return df
if __name__ =="__main__":
    df = load_diseases()
    print(f"Loaded {len(df)} diseases")
    print("\nSample content string:")
    print(df['content'][0])
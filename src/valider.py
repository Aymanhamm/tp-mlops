import sys, pandas as pd

fichier = sys.argv[1] if len(sys.argv) > 1 else 'data/transactions.csv'
df = pd.read_csv(fichier)
erreurs = []

COLONNES = ['montant', 'anciennete', 'freq_24h', 'nuit', 'fraude']
absentes = [c for c in COLONNES if c not in df.columns]
if absentes:                                       # inutile d'aller plus loin
    print('VALIDATION ECHOUEE\n - colonnes absentes :', ', '.join(absentes)); sys.exit(1)

if df[COLONNES].isna().any().any():
    erreurs.append(f"valeurs manquantes : {int(df[COLONNES].isna().sum().sum())}")
if (df['montant'] <= 0).any():
    erreurs.append(f"montants <= 0 : {int((df['montant'] <= 0).sum())} lignes")
if not df['nuit'].dropna().isin([0, 1]).all():
    erreurs.append('nuit doit valoir 0 ou 1')
if (df['freq_24h'] < 1).any():
    erreurs.append(f"freq_24h < 1 : {int((df['freq_24h'] < 1).sum())} lignes")
if not 0.01 <= df['fraude'].mean() <= 0.50:
    erreurs.append(f"taux de fraude anormal : {df['fraude'].mean():.1%}")

if erreurs:
    print('VALIDATION ECHOUEE')
    for e in erreurs:
        print(' -', e)
    sys.exit(1)
print(f'validation OK : {len(df)} lignes, taux de fraude {df.fraude.mean():.1%}')

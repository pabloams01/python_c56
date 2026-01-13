#crear un programa que calcule la media, mediana y desviacion


import pandas as pd
#argparse
import argparse

#generador sintatico
parser = argparse.ArgumentParser()
parser.add_argument('file', type = str)

#traducir variables python
args = parser.parse_args()

datos = pd.read_csv(args.file, header = None)
resumen = datos.describe().loc[['mean','std','50%]]
resumen.index = ['media' , 'desv. estandar', 'mediana']
resumen.columns = ['valores']
print(resumen)
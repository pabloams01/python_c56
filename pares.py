import argparse

#crear un generador sintactico (puente de comunicaciòn con python)
parser = argparse.ArgumentParser()
parser.add_argument('n', type = int) #argumento tipo de variable

#traducir de lo que reciba la terminal a python
#que python entienda que lo que esta recibiendo lo va a utilizar en mi còdigo de pyuthon
args = parser.parse_args()

#còdigo de càlculo
n = args.n

for i in range(1,n *2+1):
    if i % 2 == 0:
        print(i)
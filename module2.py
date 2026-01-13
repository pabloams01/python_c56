import module1 #importar el mòdulo 1 no se escribe el .py

def double_check():
    print('llamando a useful_function dos veces:')
    module1.useful_function()
    module1.useful_function()

if __name__ == '__main__':
    print('Ejecutando module 2...')
    double_check()
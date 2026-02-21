from usurario import usuario
from nuemros import numero
from calculadora import calculadora

obj_usuario= usuario("Estefan","234")
num1= numero(12)
num2= numero(4)
calculo=calculadora("23/06/2025")

calculo.operar("sumar",12, 4)
calculo.guardar_info(obj_usuario, calculo)
calculo.mostar_info()
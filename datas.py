import os
os.system("cls")

from datetime import date, datetime

#Apenas a data de hoje
hoje = date.today()
print("Data de hoje: ", hoje)

#Now nos dá a data e a hora
agora = datetime.now() 
print("Agora: ", agora)

#Formatando datas
# .strftime transforma datas em strings

print(agora.strftime("%d/%m/%y")) #Data normal -> Dia, mes e ano
print(agora.strftime("%H:%M:%S")) #Horas -> Hora, minutos, segundos
print(agora.strftime("%A, %d de %B")) #Extenso

#Formatando datas - Converter String em uma data
os.system("cls")
texto = "02/10/2025 11:06"
dt = datetime.strptime(texto, "%d/%m/%Y %H:%M")
print("Convertido: ", dt)

#Operações com datas e horas - timedelta
os.system("cls")

from datetime import timedelta

amanha = hoje + timedelta(days=1, weeks = 2)
ontem = hoje - timedelta (days=1)

print("Ontem: ", ontem)
print("Amanhã: ", amanha)

#Diferença entre datas 
os.system("cls")

d1 = date(2025,10,2)
d2 = date(2026,1,15)
diferenca = d2 - d1
print("A diferença em dias: ", diferenca.days)
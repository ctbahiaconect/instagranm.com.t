from colorama import init, Fore, Style
from colorama import init, Fore, Style
import os


#functions
def reset():
  print("...")
  os.system("clear")

def login():
  print(Fore.BLUE + Style.BRIGHT + "LOGIN" + Style.RESET_ALL)
  user = "tutor_8080"
  password = "8080"
  login_user = input(Fore.RESET + Style.BRIGHT + "username: " + Style.RESET_ALL)
  login_pass = input(Fore.RESET + Style.BRIGHT + "password: " + Style.RESET_ALL)
  if login_user == user and login_pass== password:
    print("sucessful!!!")
    reset()
  else:
    print("access danied!")
    reset()
    
#functions_loics
def option_1():
  reset()
  print(Fore.RESET + "Options\n")
  print(Fore.RESET + Style.BRIGHT + "[1] Instagram" + Style.RESET_ALL)
  print(Fore.RESET + Style.BRIGHT + "[2] Facebook" + Style.RESET_ALL)
  print(Fore.RESET + Style.BRIGHT + "[3] Google" + Style.RESET_ALL)
  print(Fore.RESET + Style.BRIGHT + "[4] Roblox" + Style.RESET_ALL)
  print(Fore.RESET + Style.BRIGHT + "[5] Free Fire" + Style.RESET_ALL)
  print(Fore.RED + Style.BRIGHT + "[i] install cloudflared" + Style.RESET_ALL)
  chosse = input(Fore.MAGENTA + "Which ?: ")
  if chosse == "1":
    print(Fore.YELLOW + "starting instagram...")
    os.system("python3 phishing/insta/indrex.py")
  elif chosse == "2":
    print(Fore.YELLOW + "starting Facebook...")
    os.system("python3 phishing/face/app.py")
  elif chosse == "4":
    print(Fore.YELLOW + "starting Roblox...")
    os.system("python3 phishing/roblox/app.py")
  elif chosse == "5":
    print(Fore.YELLOW + "starting Free Fire...")
    os.system("python3 phishing/app.py")
  elif chosse == "i":
    print(Fore.RED + "install cloudflared...")
    os.system("pkg install cloudflared")
  else:
    print(Fore.RED + "option invalid!")
                 
  
def option_2():
  chosse = input("q/d: ")
  if chosse == "d":
    print(Fore.RESET + "open terms of service...")
    os.system("termux-open-url 'https://www.github.com.br'")
  elif chosse == "q":
    link = ("https://www.github.com.br")
    qr = qrcode.QRCode()
    

def option_3():
  print("starting terms of service")
  chosse = input("q/d: ")
  if chosse == "q":
    print("Qrcode...")
    link = ("https://www.github.com.br")
    qr = qrcode.QRCode()
  elif chosse == "d":
    print("open direct")
  os.system("terms/link")

def option_4():
  print(Fore.RESET + Style.BRIGHT + "comprovate nubank" + Style.RESET_ALL)
  os.system("python3 compro/app.py")

login()
while True:
  print(Fore.RESET + "INDREX/TERMUX", Fore.RESET + "                   @agente_x64")
  print(Fore.BLUE + Style.BRIGHT +"""


  [1] phishing          [2] terms of service
  
  [3] github repository [4] credits
  
  [4] comprova nubank   [r] resetm
  
  \n\n\n\n""" + Style.RESET_ALL)

  option = input(Fore.RESET + "select opiton: ")

  if option == "1":
    option_1()

  elif option == "2":
    option_2()

  elif option == "3":
    option_3()

  elif option == "4":
    option_4()

  elif option == "r":
    reset()

import os, sys,time, platform
os.system('clear') 
print('\033[0m [💸] \033[92m Follow Our WhatsApp Group For More Updates 🥰✨') 
time.sleep(3)
os.system('xdg-open https://chat.whatsapp.com/L1zpmWnOD9NFV4zVPQu560?mode=ems_copy_t')
print('\n\033[0m [\033[92m✓\033[97m] \033[92m Checking For Updates ....\n') 

bit = platform.architecture()[0]
if bit == '64bit':
    import Safeum
elif bit == '32bit':
    print("\033[0m\033[91m Sorry Your Device Is 32bit, This Tool 32bit Not Sported, Only For \033[92m64Bit\033[0m ]");exit() 


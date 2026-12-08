from microbit import *
import radio
import random
import music
import time
import speech


#Can be used to filter the communication, only the ones with the same parameters will receive messages
#radio.config(group=23, channel=2, address=0x11111111)
#default : channel=7 (0-83), address = 0x75626974, group = 0 (0-255)

#Initialisation des variables du micro:bit
radio.config(group=1)
radio.on()
key = "LARP"
connexion_key = None
msg = radio.receive()
baby_state = 0

nonce_list = []

def hashing(string):
	"""
	Hachage d'une chaîne de caractères fournie en paramètre.
	Le résultat est une chaîne de caractères.
	Attention : cette technique de hachage n'est pas suffisante (hachage dit cryptographique) pour une utilisation en dehors du cours.

	:param (str) string: la chaîne de caractères à hacher
	:return (str): le résultat du hachage
	"""
	def to_32(value):
		"""
		Fonction interne utilisée par hashing.
		Convertit une valeur en un entier signé de 32 bits.
		Si 'value' est un entier plus grand que 2 ** 31, il sera tronqué.

		:param (int) value: valeur du caractère transformé par la valeur de hachage de cette itération
		:return (int): entier signé de 32 bits représentant 'value'
		"""
		value = value % (2 ** 32)
		if value >= 2**31:
			value = value - 2 ** 32
		value = int(value)
		return value

	if string:
		x = ord(string[0]) << 7
		m = 1000003
		for c in string:
			x = to_32((x*m) ^ ord(c))
		x ^= len(string)
		if x == -1:
			x = -2
		return str(x)
	return ""
    
def vigenere(message, key, decryption=False):
    text = ""
    key_length = len(key)
    key_as_int = [ord(k) for k in key]

    for i, char in enumerate(str(message)):
        #Letters encryption/decryption
        if char.isalpha():
            key_index = i % key_length
            if decryption:
                modified_char = chr((ord(char.upper()) - key_as_int[key_index] + 26) % 26 + ord('A'))
            else : 
                modified_char = chr((ord(char.upper()) + key_as_int[key_index] - 26) % 26 + ord('A'))
            #Put back in lower case if it was
            if char.islower():
                modified_char = modified_char.lower()
            text += modified_char
        #Digits encryption/decryption
        elif char.isdigit():
            key_index = i % key_length
            if decryption:
                modified_char = str((int(char) - key_as_int[key_index]) % 10)
            else:  
                modified_char = str((int(char) + key_as_int[key_index]) % 10)
            text += modified_char
        else:
            text += char
    return text

def send_packet(key, type, content):
    """
    Envoi de données fournies en paramètres
    Cette fonction permet de construire, de chiffrer puis d'envoyer un paquet via l'interface radio du micro:bit

    :param (str) key:       Clé de chiffrement
           (str) type:      Type du paquet à envoyer
           (str) content:   Données à envoyer
	:return none
    """
    
    nonce = random.randint(1000,9999)
    while nonce in nonce_list: 
        nonce = random.randint(1000,9999)
    nonce_list.append(nonce)
    content = content + ':' + str(nonce)
    packet_to_send = str(type) + "|" + str(len(content)) + "|" + str(content)
    encrypted_packet = vigenere(packet_to_send, key, False)
    radio.send(encrypted_packet)

#Unpack the packet, check the validity and return the type, length and content
def unpack_data(encrypted_packet, key):
    """
    Déballe et déchiffre les paquets reçus via l'interface radio du micro:bit
    Cette fonction renvoit les différents champs du message passé en paramètre

    :param (str) encrypted_packet: Paquet reçu
           (str) key:              Clé de chiffrement
	:return (srt)type:             Type de paquet
            (int)length:           Longueur de la donnée en caractères
            (str) message:         Données reçue
    """    
    decrypted_packet = vigenere(encrypted_packet, key ,True)
    tab = decrypted_packet.split("|")
    type = tab[0]
    length = tab[1]
    msg = tab[2].split(":")
    if msg[1] not in nonce_list :
        nonce_list.append(msg[1])
        message = msg[0]
        return (str(type), int(length), str(message))
    return ('', 0, '0')
def receive_packet(packet_received, key):


    """
    Traite les paquets reçus via l'interface radio du micro:bit
    Cette fonction utilise la fonction unpack_data pour renvoyer les différents champs du message passé en paramètre
    Si une erreur survient, les 3 champs sont retournés vides

    :param (str) packet_received: Paquet reçue
           (str) key:              Clé de chiffrement
	:return (srt)type:             Type de paquet
            (int)lenght:           Longueur de la donnée en caractère
            (str) message:         Données reçue
    """
    try :
        return unpack_data(packet_received, key)
    except:
         type = ''
         lenght = 0
         message = '0'
         return (str(type), int(lenght), str(message))
    
#Calculate the challenge response
def calculate_challenge_response(challenge):
    """
    Calcule la réponse au challenge initial de connection envoyé par l'autre micro:bit

    :param (str) challenge:            Challenge reçu
	:return (srt)challenge_response:   Réponse au challenge
    """
    random.seed(int(challenge))
    challenge_response = random.randint(1000, 9999)
    return str(challenge_response)


#Respond to a connexion request by sending the hash value of the number received
def respond_to_connexion_request(new_challenge):
    """
    Réponse au challenge initial de connection avec l'autre micro:bit
    Si il y a une erreur, la valeur de retour est vide

    :param (str) key:                   Clé de chiffrement
	:return (srt) challenge_response:   Réponse au challenge
    """
        
    hash = hashing(new_challenge)
    nonce = random.randint(1000,9999)
    while nonce in nonce_list: 
        nonce = random.randint(1000,9999)
    content = str(hash) + ':' + str(nonce)
    return content


def connexion() :
    global connexion_key
    while True :    
            
            
            
            while connexion_key is None :
                    msg = radio.receive()
                
                    if msg :
                        display.show('aa')
                        
                        t, l, m = receive_packet(msg,key)                                        
                        new_challenge = calculate_challenge_response(m)         
                        connexion_key = str(str(key) + str(new_challenge))
                        send_packet(key, 0x01, respond_to_connexion_request(new_challenge))
            while connexion_key is  not None :
                new_msg = radio.receive()
                if new_msg :
                    a, b, c = receive_packet(new_msg,connexion_key)    
                    if c == 'ok' :
                        return True 
                    else :
                        connexion_key = None 
                        return False


def main() : 

    global connexion_key
    menuOpen = False
    resetOption = False
    count = 0
    amountOfMilk = 0

    
                        

    if connexion() is True  : 
                                    
            
        
        
                                display.show('bb')
                                
                                
                                
                                        
                            
                                #CONNEXION ENTRE LES DEUX BE:BI
                                
                                message = radio.receive()
                                if message :
                                        display.show('cc')
                                        tt, ll, mm = receive_packet(message, connexion_key)
                                        ll 
                                
                                        if tt == '0x03' :
                                
                                            for i  in range(5) :
                                                
                                                music.play(music.DADADADUM)
                                                display.show(Image( '50905:'
                                                                    '50905:'
                                                                    '50905:'
                                                                    '00000:'
                                                                    '50905'))
                                                sleep(400)
                                                display.clear()
                                                sleep(400)
                                
                                
                                                if mm == "DuBruit":   #CODE EVEIL SON (PARENT) par Sam LEMAIRE.  
                                
                                                    display.show(" Pleures ")
                                
                                                if mm == 'Lumière' :    #DETECTION DE LUMINOSITEE (ENFANT) par Sam LEMAIRE.
                                
                                                    display.show(Image( '99999:'
                                                                    '09990:'
                                                                    '00000:'
                                                                    '09990:'
                                                                    '90909' ))
                                                    sleep(400)
                                                    display.clear()
                                                    sleep(400)
                                                    display.show(' LAMPE ')               
                                
                                
                                
                                        if tt == '0x02' :
                                
                                            for j in range(3) :
                                
                                                music.play(music.DADADADUM)                
                                                display.show(Image( '50905:'
                                                            '50905:'
                                                            '50905:'
                                                            '00000:'
                                                            '50905'))
                                                sleep(400)
                                                display.clear()
                                                sleep(400)
                                
                                
                                                if mm == "PeuDeBruit" :  #CODE EVEIL SON (PARENT) par Sam LEMAIRE.
                                
                                                    display.show(" Agiter ")
                                
                                                if mm == 'shake':   #CODE EVEIL MOUVEMENT (PARENT) par Sam LEMAIRE.
                                                    display.show(' bebe agite ')
                                
                                                if mm == 'shake_x2' :   #CODE EVEIL MOUVEMENT (PARENT) par Sam LEMAIRE.
                                                    display.show(' eveil ')
                                        if tt == 0x01 :
                                
                                            if mm == "freefall" :   #CODE EVEIL MOUVEMENT (PARENT) par Sam LEMAIRE.
                                                    while not pin_logo.is_touched():
                                                        
                                                        for i  in range(5) :
                                                                display.show(Image.SKULL)
                                                                            
                                                                sleep(400)
                                                                display.clear()
                                                                sleep(400)
                                                        display.show(' BEBI mort ')           
                                            
                                
                                
                                
                                
                                
                                
                                    #CODE PARTIE INTERFACE POUR COMPTEUR DE LAIT / DE ANDRADE GABRIEL    
                                
                                        menuOpen = False
                                        resetOption = False
                                        count = 0
                                        amountOfMilk = 0
                                
                                        if button_a.is_pressed() and resetOption == False:
                                            display.clear()
                                            count = 1
                                            display.show(count)
                                            menuOpen = True
                                
                                        while menuOpen == True:
                                            if button_a.is_pressed():
                                                display.clear()
                                                count -= 1
                                                display.show(count)
                                                sleep(500)
                                                print(count)
                                                    
                                            elif button_b.is_pressed():
                                                display.clear()
                                                count += 1
                                                display.show(count)
                                                sleep(500)
                                                print(count)
                                        
                                            elif pin_logo.is_touched():
                                                start_time = time.ticks_ms()
                                                while pin_logo.is_touched():
                                                    if time.ticks_ms() >= 2000:
                                                        display.clear()
                                                        amountOfMilk += count
                                                        break
                                                sleep(1000)
                                                display.scroll("Value :")
                                                display.scroll(amountOfMilk)
                                                menuOpen = False
                                                break
                                
                                        if button_b.is_pressed() and menuOpen == False:
                                            display.scroll("Reset?")
                                            resetOption = True
                                            
                                        while resetOption == True:
                                            if button_a.is_pressed():
                                                display.clear()
                                                display.scroll("Cancelled")
                                                resetOption = False
                                                break
                                                    
                                            elif button_b.is_pressed():
                                                display.clear()
                                                amountOfMilk = 0
                                                display.scroll("Count reset")
                                                resetOption = False
                                                break
                                
                                        if pin_logo.is_touched():
                                            display.clear()
                                            display.scroll("Value is ")
                                            display.show(amountOfMilk)
                                                                                #CODE TEMPERATURE (PARENT)par Lee Suminguit

                                

                                        if mm == "WARNING":
                                            display.scroll("CHAUD!")
                                            display.show(Image.ANGRY)
                                            sleep(2000)
                                            
                                       
                        

                        

main()

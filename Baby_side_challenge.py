from microbit import *
import radio
import random
import music
import speech
#Can be used to filter the communication, only the ones with the same parameters will receive messages
#radio.config(group=23, channel=2, address=0x11111111)
#default : channel=7 (0-83), address = 0x75626974, group = 0 (0-255)

radio.on()
radio.config(group=1)
connexion_established = False
key = "LARP"
connexion_key = None
baby_state = 0



#CREATION DU NONCE

nonce_list = []

challenge = random.randint(1000,9999)




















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
        key_index = i % key_length
        #Letters encryption/decryption
        if char.isalpha():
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
    content = str(content) + ':' + str(nonce)
    packet_to_send = str(type) + "|" + str(len(content)) + "|" + str(content)
    encrypted_packet = vigenere(packet_to_send, key, False)
    radio.send(encrypted_packet)
#Decrypt and unpack the packet received and return the fields value
def unpack_data(encrypted_packet, key):
    """
    Déballe et déchiffre les paquets reçus via l'interface radio du micro:bit
    Cette fonction renvoit les différents champs du message passé en paramètre

    :param (str) encrypted_packet: Paquet reçu
           (str) key:              Clé de chiffrement
	:return (srt)type:             Type de paquet
            (int)lenght:           Longueur de la donnée en caractères
            (str) message:         Données reçues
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
    return ('', 0, '')
    



#Unpack the packet, check the validity and return the type, length and content
def receive_packet(packet_received, key):
    """
    Traite les paquets reçue via l'interface radio du micro:bit
    Cette fonction permet de construire, de chiffrer puis d'envoyer un paquet via l'interface radio du micro:bit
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
         message = ''
         return (str(type), int(lenght), str(message))
    
#Calculate the challenge response
def calculate_challenge_response(challenge):
    """
    Calcule la réponse au challenge initial de connection avec l'autre micro:bit

    :param (str) challenge:            Challenge reçu
	:return (srt)challenge_response:   Réponse au challenge
    """
    random.seed(int(challenge))
    challenge_response = random.randint(1000, 9999)
    return str(challenge_response)

    
#Ask for a new connection with a micro:bit of the same group
def establish_connexion(key):
    """
    Etablissement de la connexion avec l'autre micro:bit
    Si il y a une erreur, la valeur de retour est vide

    :param (str) key:                  Clé de chiffrement
	:return (srt)challenge_response:   Réponse au challenge
    """

'''
def vérification():
    global connexion_key
    if hash == m :
        connexion_key = (str(key) + str(new_chall))
        return True
    else :
        return False
'''    

        


def connexion() :
    challenge = random.randint(1000,9999)
    global connexion_key

    while True :   
        if pin_logo.is_touched():
            send_packet(key, 0x01, challenge)
            break
    while True :
        msg = radio.receive()        
        if msg :
                
                type, length, challenge_response = receive_packet(msg,key) 
                new_chall = calculate_challenge_response(challenge)
                chall_hash = hashing(new_chall) 
                print(chall_hash)
                print(challenge_response)
                if str(chall_hash) == str(challenge_response) :
                    
                    connexion_key = (str(key) + str(new_chall)) 
                    send_packet(connexion_key, 0x01, 'ok')
                    return True   
        

def main():
    if connexion() is True :
        while True :
                TEMP_MIN = 12
                TEMP_MAX = 30
                display.show(Image.YES)
                lumiere = display.read_light_level()
                gesture = accelerometer.current_gesture()
                microphone.set_threshold(SoundEvent.QUIET, 225)
                microphone.set_threshold(SoundEvent.LOUD, 150)
                temp = temperature()
    
            
    #CODE EVEIL SON (ENFANT) par Sam LEMAIRE.
    
    

                if microphone.current_event() == SoundEvent.LOUD :
                    send_packet(connexion_key, 0x03, 'DuBruit')
    
    
    #CODE EVEIL MOUVEMENT (ENFANT) par Sam LEMAIRE.
            
    
                if gesture == 'shake':
                    send_packet(connexion_key, 0x03, 'shake')
                    display.show('shake')

                    if gesture == 'shake':
                        send_packet(connexion_key, 0x03, 'shake_x2')
                        display.show('shake_x2')

                if gesture == 'freefall':
                    send_packet(connexion_key, 0x01, 'freefall')
                    display.show('freefall')
    
    
    #DETECTION DE LUMINOSITEE (ENFANT) par Sam LEMAIRE.
        
            
                if lumiere >= 100 :
                    send_packet(connexion_key, 0x03, 'Lumière')
                if temp < TEMP_MIN:
                
                                    send_packet(
                                        connexion_key,
                                        0x04,
                                        "FROID:"
                                    )
                
                        # temperature trop haut!!!
                
                elif temp > TEMP_MAX:
                
                                    send_packet(
                                        connexion_key,
                                        0x05,
                                        "CHAUD"
                                    )
    #CODE TEMPERATURE (ENFANT) par Lee Suminguit

while True :
    main()
"""
Author: Daniel Waiss Jospe
Date: 17/10/2025
Description: decryption and encryption summery exe.
"""
import sys
import logging
import os
os.makedirs("logs", exist_ok=True)
logging.basicConfig(filename = "logs/program.log", filemode = 'w',level=logging.INFO)
format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

#first dictionary - letters and punctuation marks to numbers
dictenc = {
    'a': 12, 'b': 13, 'c': 14, 'd': 15, 'e': 16, 'f': 17, 'g': 18, 'h': 19,
    'i': 30, 'j': 31, 'k': 32, 'l': 33, 'm': 34, 'n': 35, 'o': 36, 'p': 37, 'q': 38, 'r': 39,
    's': 90, 't': 91, 'u': 92, 'v': 93, 'w': 94, 'x': 95, 'y': 96, 'z': 97,
    'A': 56, 'B': 57, 'C': 58, 'D': 59, 'E': 40, 'F': 41, 'G': 42, 'H': 43, 'I': 44,
    'J': 45, 'K': 46, 'L': 47, 'M': 48, 'N': 49, 'O': 60, 'P': 61, 'Q': 62, 'R': 63,
    'S': 64, 'T': 65, 'U': 66, 'V': 67, 'W': 68, 'X': 69, 'Y': 10, 'Z': 11,
    ' ': 98, ',': 99, '.': 100, "'": 101, '!': 102, '-': 103,
}
#second dictionary - numbers to letters and punctuation marks
dictdec = {
    12: 'a', 13: 'b', 14: 'c', 15: 'd', 16: 'e', 17: 'f', 18: 'g', 19: 'h',
    30: 'i', 31: 'j', 32: 'k', 33: 'l', 34: 'm', 35: 'n', 36: 'o', 37: 'p', 38: 'q', 39: 'r',
    90: 's', 91: 't', 92: 'u', 93: 'v', 94: 'w', 95: 'x', 96: 'y', 97: 'z',
    56: 'A', 57: 'B', 58: 'C', 59: 'D',
    40: 'E', 41: 'F', 42: 'G', 43: 'H', 44: 'I', 45: 'J', 46: 'K', 47: 'L', 48: 'M', 49: 'N',
    60: 'O', 61: 'P', 62: 'Q', 63: 'R',64: 'S', 65: 'T', 66: 'U', 67: 'V', 68: 'W', 69: 'X',
    10: 'Y', 11: 'Z',
    98: ' ', 99: ',', 100: '.', 101: "'", 102: '!', 103: '-'
}

# function that receives a string - sentence or paragraph and converts it into a list of chars and then into numbers according to the first dictionary. Returns a string - series of numbers or an empty string if the list was empty[None].
def encrypt (sentence: str ) -> str:
    logging.info("encrypting message")
    sentolet = list(sentence)
    list_clear = [None] * len(sentolet)
    for i in range (len(sentolet)):
        list_clear[i] = dictenc.get(sentolet[i], '?')
    if list_clear is not None:
        sentence_lettonum = ','.join(str(n) for n in list_clear)
        return sentence_lettonum
    else:
        return ''

#function that receives a string of numbers and converts it into a list of chars and then into sentences according to the second dictionary. returns a string - new sentence or paragraph or an empty string if the list was empty[None].
def decrypt (numss: str ) -> str:
    logging.info("decrypting message")
    if numss != '':
        try:
            list_splitnums = [int (x) for x in numss.split(',')]
            list_numtolet = [None] * len(list_splitnums)
            for i in range (len(list_splitnums)):
                list_numtolet[i] = dictdec.get(list_splitnums[i], '?')
            if list_numtolet is not None:
                sentence_new = ''.join(str(x) for x in list_numtolet)
                return sentence_new
            else:
                return ''
        except FileNotFoundError:
            return 'msg not found'
    else :
        return ''

# main function - uses the other functions to encrypt and decrypt - depends on the argument it receives when you run it.
def main():
    logging.info("Program started")
    if len(sys.argv) < 2:
        print("Run again and add 'encrypt' or 'decrypt'")
        return

    encordec = sys.argv[1].lower()

    if encordec == 'encrypt':
        sentence = input("enter a sentence or text please")
        with open("msg_encrypted.txt", "w") as file:
            file.write(encrypt(sentence))
        print("Message encrypted. Saved as file named 'msg_encrypted.txt'")
        logging.info("Message encrypted and saved to 'msg_encrypted.txt'")

    elif encordec == 'decrypt':
        try:
            with open("msg_encrypted.txt", "r") as file:
                print("Decrypted message:\n", decrypt(file.read()))
                logging.info("Message decrypted")
        except FileNotFoundError:
            print("Encrypted file not found.")
            logging.error("Encrypted file not found.")

    else:
        print("Invalid argument. Run again and add 'encrypt' or 'decrypt'")
        logging.error("Invalid argument.")


if __name__ == '__main__':
    #asserts
    logging.info("***ASSERTS***\n")
    msg = ""
    assert msg == decrypt(encrypt(msg))
    msg1 = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMONPQRSTUVWXYZ ,.-!'"
    assert msg1 == decrypt(encrypt(msg1))
    logging.info("all asserts passed")
    logging.info("***ASSERTS***\n")
    logging.info("***MAIN***\n")
    main()
    logging.info("***MAIN***\n")

BLUE = "\033[34m"
RESET = "\033[0m"
BRIGHT_BLACK = "\033[90m"
BOLD = "\033[1m"

class Enkripsi:
    def __init__(self):
        self.alphabet = "abcdefghijklmnopqrstuvwxyz"
        
        
          
    def get_key(self):
        while True:
            try:
                plain_text = input(BLUE+"[>] Input key: "+ RESET)
                
                if not plain_text.replace(" ","").isalpha():
                    raise ValueError("Key only contain letters.")
                return plain_text.lower()
            except ValueError as error:
                print(f"[-] error: {error}")
 
 
 
    def get_text(self):
        while True:
            try:
                plain_text = input(BLUE+"[>] Input text: "+RESET)
                
                if not plain_text.replace(" ","").isalpha():
                    raise ValueError("Text only contain letters ans spaces.")
                return plain_text.lower()
            except ValueError as error:
                print(f"[-] error: {error}")
       
        

    def encrypt(self, plain_text: str, key: str) -> str:
        result = ""

        for i, char in enumerate(plain_text):
            if char in self.alphabet:
                key_char = key[i % len(key)]

                text_index = self.alphabet.index(char)
                key_index = self.alphabet.index(key_char)

                new_index = (text_index + key_index) % len(self.alphabet)

                result += self.alphabet[new_index]
            else:
                result += char

        return result
    
    def decrypt(self,text_encrypt: str, key: str) -> str:
        result = ""

        for i, char in enumerate(text_encrypt):
            if char in self.alphabet:
                
                key_char = key[i % len(key)]

                text_index = self.alphabet.index(char)
                key_index = self.alphabet.index(key_char)

                new_index = (text_index - key_index) % len(self.alphabet)

                result += self.alphabet[new_index]
            else:
                result += char

        return result
    
    def help(self):
        print("""
    ============================================================
                        VIGENERE CIPHER
                            HELP
    ============================================================

    [+] ABOUT
        Vigenere Cipher is a classical encryption algorithm
        that uses a keyword to encrypt and decrypt text.

    [+] MENU

        [1] Encrypt
            Encrypt plaintext using a keyword.

        [2] Decrypt
            Decrypt encrypted text using the same keyword.

        [3] Help
            Display this help information.

        [4] Exit
            Exit the program.


    [+] HOW TO ENCRYPT

        Step 1: Choose Encrypt.
        Step 2: Enter the plaintext.
        Step 3: Enter a keyword.
        Step 4: The program will generate the ciphertext.

        Example:

            Input text : hello
            Input key  : key
            Result     : rijvs


    [+] HOW TO DECRYPT

        Step 1: Choose Decrypt.
        Step 2: Enter the encrypted text.
        Step 3: Enter the same keyword used for encryption.
        Step 4: The program will decrypt the message.

        Example:

            Encrypted text : rijvs
            Input key      : key
            Result         : hello


    [+] KEY RULES

        - The key must contain letters only.
        - Spaces are allowed in the input.
        - Use the same key for encryption and decryption.
        - The key is case-insensitive.


    [+] IMPORTANT

        Vigenere Cipher is a classical cipher and is NOT
        considered secure for protecting sensitive information.

        This tool is intended for educational purposes and
        learning basic cryptography concepts.


    ============================================================
                        END OF HELP
    ============================================================
    """)
        
        
    def main(self)-> str:
        
    
        
        
        print(BLUE + """ 
              _   ___               __            ______      __          
 | | / (_)__ ____ ___  _\_\_______   / ___(_)__  / /  ___ ____
 | |/ / / _ `/ -_) _ \/ -_) __/ -_) / /__/ / _ \/ _ \/ -_) __/
 |___/_/\_, /\__/_//_/\__/_/  \__/  \___/_/ .__/_//_/\__/_/   
       /___/                             /_/                  """+ RESET)
        
        
        while True:
            print(BLUE +"\n[+]> choice program: ")
            print("\t\t [1]> Encrypt")
            print("\t\t [2]> Decrypt")
            print("\t\t [3]> Help")
            print("\t\t [4]> Exit"+ RESET)
            
            user_choice = int(input(BLUE +"[>] input choice: "+RESET))
            
            if user_choice == 1:
                plain_text = self.get_text()
                key = self.get_key()
                result = self.encrypt(plain_text,key)
                print(BLUE +f"[>] Result: {result}" + RESET)                
            elif user_choice == 2:
                text_encrypt = self.get_text()
                key = self.get_key()
            
                result = self.decrypt(text_encrypt,key)
                print(BLUE+"[>] Result: "+ RESET + result )
            
            elif user_choice == 3:
                self.help()
                
            elif user_choice == 4:
                print(BLUE + BOLD + "[+] Thanks for coming" + RESET)
                
                break
                
        
    
    

program = Enkripsi()

program.main()

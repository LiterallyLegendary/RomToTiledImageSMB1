import math
import sys
import copy
from PIL import Image

def main():
    with open("Super Mario Bros. (World).nes",'rb') as file:
        choice=int(input("Choose your palette 1-11"))
        choice2=input("Would you like to alter tiles 0x43 and 0xd8 to be\n"
                      "distinguishable from 0xbb and 0xe7 respectively?\n"
                      "y=yes, n=no")
        byte_array = bytearray(file.read())
        if byte_array[0]==0x4E:
            byte_array = byte_array[0x10:]
        
        byte_array_2 = copy.deepcopy(byte_array)[0x9000:]

        if choice2=="y" or choice2=="Y":
            byte_array_2[0xd81] = 0x7f
            byte_array_2[0xd83] = 0x7f
            byte_array_2[0xd84] = 0x7e
            byte_array_2[0xd86] = 0x7e
            
            byte_array_2[0x438] = 0x00
            byte_array_2[0x43A] = 0x00
            byte_array_2[0x43C] = 0x00
            byte_array_2[0x43E] = 0x00

        palette = tuple([(onecolor//65536,onecolor//256%256,onecolor%256) for onecolor in
                         ((0x8795ff, 0x7fbe00, 0x007700, 0x000000),
                          (0x8795ff, 0xffd5c5, 0x8f4c00, 0x000000),
                          (0x8795ff, 0xffffff, 0x4dadff, 0x000000),
                          (0x000000, 0x7fbe00, 0x007700, 0x003900),
                          (0x000000, 0xafeeed, 0x006d99, 0x666666),
                          (0x000000, 0xffffff, 0x4dadff, 0x006d99),
                          (0x8795ff, 0xbd2a64, 0x473dff, 0xff7ad3),
                          (0x8795ff, 0xb9f0a6, 0x007700, 0x000000),
                          (0x8795ff, 0xffffff, 0x473dff, 0x000000),
                          (0x000000, 0xffffff, 0xb1b1b1, 0x666666),
                          (0x000000, 0xffffff, 0xb53a00, 0x666666))[(choice-1)%11]])
        renderImg = Image.new('RGB', (1600, 1600), color=(255, 0, 255))
        for r in range(200):
            for sr in range(8):
                for c in range(200):
                    for sc in range(8):
                        renderImg.putpixel((r*8+sr,c*8+sc),palette[((byte_array_2[8 + 0x10*byte_array[200*c+r] + sc]>>(7-sr))&1)*2+((byte_array_2[0x10*byte_array[200*c+r] + sc]>>(7-sr))&1)])
        renderImg.save(f"Super Mario Bros. (World) {('22 29 1a 0f','22 36 17 0f','22 30 21 0f','0f 29 1a 09','0f 3c 1c 00','0f 30 21 1c','22 15 12 25','22 3a 1a 0f','22 30 12 0f','0f 30 10 00','0f 30 16 00')[choice-1]}.png")
    print("Image saved successfully")
    if choice2=="y" or choice2=="Y":
            print("0x43 and 0xd8 tiles altered")

if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError:
        print('Your file will need to be named "Super Mario Bros. (World).nes"')
    except ValueError:
        print('Invalid input, please try again and type a number 1 to 11')

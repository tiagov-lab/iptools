from enum import Enum

class AddressType(Enum):
    PRIVATE = 1
    PUBLIC = 2
    SPECIAL = 3

class IP():
    address = []
    addressType = AddressType()

    def __init__(address):
        address = address

    def setAdressType(address):
        specialList = [ 
            [0,0,0,0],
            [255,255,255,255],
            [224,0,0,1]
        ]

        # Private range
        ## 192.168.X.X range
        if address[0] == 192 and address[1] == 168:
            return AddressType.PRIVATE
        
        ## 10.X.X.X range
        if address[0] == 10:
            return AddressType.PRIVATE
        
        ## 172.16-31.X.X range
        if address[0] == 172:
            if address[1] >= 16 and address[1] <= 31:
                return AddressType.PRIVATE
            
        # Special range:
        ## Preset IPs
        if address in specialList:
            return AddressType.SPECIAL
        
        

                


        return AddressType.PUBLIC

    

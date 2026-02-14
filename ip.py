from enum import Enum

class AddressType(Enum):
    PRIVATE = 1
    PUBLIC = 2
    SPECIAL = 3

def setAdressType(address):
        ## Assumes input is a valid IP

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
        
        if address[0] == 127:
            return AddressType.SPECIAL

        ## All other IPs are public:
        return AddressType.PUBLIC

class IP():
    @property
    def address(self):
        return self._address
    
    @address.setter
    def address(self,value):
        if self._is_valid(value):
            self.address = value
    
    def _is_valid(self, value):
        ## Check if adress has 4 bytes
        if len(value) != 4:
            raise ValueError(f"Invalid Byte Count: {value}")

        ## Check if each byte is in between 0 and 255
        for i in value:
            if i < 0 or i > 255:
                raise ValueError(f"Invalid range, outside of 0 and 255: {value}")
            
        return True
    
    @property
    def addressType(self):
        return self._addressType
    
    def 


    def __init__(self, address):
        self.address = address
        self.addressType = setAdressType(address)

    



    

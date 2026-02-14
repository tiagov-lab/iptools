from enum import Enum

class AddressType(Enum):
    PRIVATE = "Private"
    PUBLIC = "Public"
    SPECIAL = "Special"


class IP():
    @property
    def address(self):
        return self._address
    
    @address.setter
    def address(self,value):
        if isinstance(value, str):
            value = self._parse_string(value)

        if self._is_valid(value):
            self._address = value

    def _parse_string(self, address_str):
        parts = address_str.split('.')
        return [int(part) for part in parts]
    
    def _is_valid(self, value):
        ## Check if adress has 4 bytes
        if len(value) != 4:
            raise ValueError(f"Invalid Byte Count: {len(value)}, it should be 4")

        ## Check if each byte is in between 0 and 255
        for i in value:
            if i < 0 or i > 255:
                raise ValueError(f"Invalid range, outside of 0 and 255: {i}")
            
        return True
    
    @property
    def addressType(self):
        ## Assumes input is a valid IP

        specialList = [ 
            [0,0,0,0],
            [255,255,255,255],
            [224,0,0,1]
        ]

        # Private range
        ## 192.168.X.X range
        if self._address[0] == 192 and self._address[1] == 168:
            return AddressType.PRIVATE
        
        ## 10.X.X.X range
        if self._address[0] == 10:
            return AddressType.PRIVATE
        
        ## 172.16-31.X.X range
        if self._address[0] == 172:
            if self._address[1] >= 16 and self._address[1] <= 31:
                return AddressType.PRIVATE
            
        # Special range:
        ## Preset IPs
        if self._address in specialList:
            return AddressType.SPECIAL
        
        if self._address[0] == 127:
            return AddressType.SPECIAL

        ## All other IPs are public:
        return AddressType.PUBLIC
    
    def __init__(self, address):
        self.address = address

    def __repr__(self):
        return f"Address: {'.'.join(map(str, self.address))},\tType: {self.addressType.name}"

        

    



    

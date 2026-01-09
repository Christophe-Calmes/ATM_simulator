class Security:
    def __init__(self):
        # test basique
        self.secret_pin = "1234"
    def checkPinFormat (self, code):
        if len(code) == 4 and code.isdigit():
            return True
        return False
    
    def checkCodePinOk(self, code):
        return code == self.secret_pin
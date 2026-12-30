class Criteria:
    def __init__(self, password):
        self.password = password

    def checkAll(self):
        result = list()
        result.append(self.checklen())
        result.append(self.checknumber())
        result.append(self.checkuppercase())
        result.append(self.checklowercase())
        result.append(self.checkSymbol())
        return result

    def checklen(self):
        if len(self.password) < 16:
            return "Your password is too short, it should be longer than 16"
        else:
            return True

    def checknumber(self):
        if not any(char.isdigit() for char in self.password):
            return "There is no number inside your password"
        else:
            return True

    def checkuppercase(self):
        if not any(char.isupper() for char in self.password):
            return "There is no uppercase in your password"
        else:
            return True

    def checklowercase(self):
        if not any(char.islower() for char in self.password):
            return "There is no lowercase in your password"
        else:
            return True

    def checkSymbol(self):
        if not any(not char.isalnum() for char in self.password):
            return "There is no symbol in your password"
        else:
            return True
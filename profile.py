class Profile:

    def __init__(self, login, password, nickname = None, age = None ):
        self._login = login
        self._password = password
        self.age = None
        if nickname == None:
            self.nickname = login
        else:
            self.nickname = nickname

        if age != None and 0 < age < 126:
            self.age = age

    def __str__(self):
        s = f"{self.nickname} age: {self.age}"
        return s


if __name__ == "__main__":
    d = Profile("StasTop", "tel123456", "stas", "55")
    f = Profile("dimaMust", "123qwe123qwe", age=34)


    print(d)
    print(f)
    print(d)
    print(f)
    print(d)
    print(f)

from profile import Profile

class ProgrammManager:

    def __init__(self, root):
        self._root = root
        self.list_profile = []

    def Add(self):
        login = input("Введите логин: ")
        password = input("Введите пароль: ")
        nickname = input("Ввидите имя пользователя: ")
        age = input("Введите возраст: ")
        

        # if nickname == "" and age == "":
        #     profile = Profile(login, password)
        # elif nickname == "":
        #     profile = Profile(login, password, age = age)
        # elif  age == "":
        #     profile = Profile(login, password, nickname = nickname)
        # else:
        #     profile = Profile(login, password, nickname = nickname, age = age)

        profile = Profile(login,
                          password,
                          nickname = ( None if nickname == "" else nickname ),
                          age = ( None if age == "" else int(age) )) 

        self.list_profile.append(profile)

    def Show_profils(self):
        for i in self.list_profile:
            print(i)
            print("-" * 15)

    def Show_profile(self, nickname):      
        for i in self.list_profile:
            if i.nickname == nickname:
                print("◘" * 20)
                print(i)
                print("◘" * 20)
                break

    def get_count(self):
        return len(self.list_profile)

    def Remove(self, login):
        self.list_profile = list(filter(lambda x: x._login != login,self.list_profile))


if __name__ == "__main__":

    p = ProgrammManager("admin")

    p.Add()

    p.Show_profils()

    p.Remove("111")
    
    p.Show_profils()
    
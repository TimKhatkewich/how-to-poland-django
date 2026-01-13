correct_password = 'super_password'
correct_login = 'user'

def brute_force_protection(typed_login=input("Type login: "), typed_password=input("Type password: ")):
    first_login_attempt = True
    while first_login_attempt:
        if typed_login == correct_login:
            if typed_password == correct_password and first_login_attempt == True:
                print("ERROR. Wrong login or password")
                first_login_attempt = False


brute_force_protection(correct_login, correct_password)

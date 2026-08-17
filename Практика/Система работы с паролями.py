import string, random, math


def validate_password(password: str) -> list[str]:
    error : list[str]= []
    if len(password) < 8:
        error.append(f"Пароль должен состоять минимум из 8 символов")
    if " " in password:
        error.append(f"В пароле не должно быть пробелов")
    for simbol in password:
        if simbol not in string.ascii_letters and simbol not in string.punctuation and simbol not in "1234567890":
            error.append(f"Пароль должен состоять только из латинских букв")
    return error


def get_password_strength(password: str) -> str:
    validate_password(password)
    power: dict[str, int] = {
        "a-z": 0,
        "A-Z": 0,
        "0-9": 0,
        "!@#$...": 0
    }
    for simbol in password:
        if power["a-z"] != 1 and simbol in string.ascii_lowercase:
            power["a-z"] = 1
        if power["A-Z"] != 1 and simbol in string.ascii_uppercase:
            power["A-Z"] = 1
        if power["0-9"] != 1 and simbol in "1234567890":
            power["0-9"] = 1
        if power["!@#$..."] != 1 and simbol in string.punctuation:
            power["!@#$..."] = 1
    if sum(power.values()) < 2:
        return "weak"
    elif 4 > sum(power.values()) >= 2:
        return "medium"
    elif sum(power.values()) == 4:
        return "strong"


def generate_password(length: int,
                      use_uppercase: bool = True,
                      use_digits: bool = True,
                      use_special: bool = True) -> str:
    if length < 8:
        raise ValueError("Пароль должен быть больше 8")
    character_set: str = string.ascii_lowercase
    char_set_ = ""
    use_unique = 0
    if use_uppercase:
        character_set += string.ascii_uppercase
        char_set_ += random.choice(string.ascii_uppercase)
        use_unique += 1
    if use_digits:
        character_set += "1234567890"
        char_set_ += random.choice("1234567890")
        use_unique += 1
    if use_special:
        character_set += string.punctuation
        char_set_ += random.choice(string.punctuation)
        use_unique += 1
    character_set_ = [i for i in character_set]
    random.shuffle(character_set_)
    char_set_ = [i for i in char_set_]
    random.shuffle(char_set_)
    random_password: str = ''.join(random.sample(character_set, math.floor((length - use_unique) / 2))) + ''.join(
        char_set_) + ''.join(random.sample(character_set, math.ceil((length - use_unique) / 2)))
    return random_password


def generate_passwords(count: int, length: int, **kwargs) -> list[str]:
    if count < 1:
        raise ValueError("Должен быть хотя-бы 1 пароль")
    passwords = [generate_password(length, **kwargs) for _ in range(count)]
    return passwords


print(generate_password(50))
print(get_password_strength("12345678aA!"))
print(generate_passwords(4, 15))

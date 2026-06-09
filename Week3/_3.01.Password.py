def checkPassword(s):
    return (
        8 <= len(s) <= 100 and
        any([i.isupper() for i in s]) and
        any([i.islower() for i in s]) and
        any([i.isdigit() for i in s]) and
        any([i in "~!@#$%^&*" for i in s])
    )
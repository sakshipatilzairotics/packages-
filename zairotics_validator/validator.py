def is_email_valid(email):                #EMAIL VALIDATION
    return "@" in email and "." in email


def is_phone_valid(phone):                  # PHONE NUMBER VALIDATION
    return len(phone) == 10 and phone.isdigit()


def is_numeric(value):                 # NUMBERIC VALIDATION
    return str(value).isdigit()


def is_string(value):                  # STRING VALIDATION
    return value.isalpha()
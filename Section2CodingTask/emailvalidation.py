# email validation function


def is_valid_email(email):
    # basic check for presence of @ and . in the email string
    # must contain domain 
    # no spaces allowed
    # Should handle null/empty string

    if not email or "@" not in email or "." not in email:
        return False
    if " " in email:
        return False
    return True


email = print(is_valid_email(input("Enter your email: ")))
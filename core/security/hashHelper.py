from bcrypt import checkpw, gensalt, hashpw


class hashhelper:

    @staticmethod
    def verify_password(plain_password : str, hashed_password : str )-> bool:

        return bool(checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8")))

    @staticmethod
    def get_password_hash(plain_password : str):
        return hashpw(
            plain_password.encode("utf-8"),
            gensalt()
        ).decode("utf-8")
    
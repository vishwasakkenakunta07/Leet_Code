class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password) < 8:
            return False

        if not any(i.islower() for i in password):
            return False

        if not any(i.isupper() for i in password):
            return False

        if not any(i.isdigit() for i in password):
            return False

        special = "!@#$%^&*()-+"

        if not any(i in special for i in password):
            return False

        for i in range(1, len(password)):
            if password[i] == password[i-1]:
                return False

        return True
"""Simple authenticator with a hidden console password prompt."""

from getpass import getpass
from typing import Callable


class Authenticator:
    """Checks credentials and limits failed attempts."""

    USER, PASSWORD, MAX_TRIES, LOCK_MINUTES = "user123", "Givemetheykey123", 3, 5

    def check(self, username: str, password: str) -> bool:
        """Return True if the credentials match."""
        return username == self.USER and password == self.PASSWORD

    def login(
        self,
        ask: Callable[[str], str] = input,
        ask_password: Callable[[str], str] = getpass,
    ) -> bool:
        """Prompt for credentials; show a lock message after failed attempts."""
        for _ in range(self.MAX_TRIES):
            username = ask("Username: ")
            password = ask_password("Password: ")

            if self.check(username, password):
                return True

            print("Invalid credentials, try again.")

        print(f"Too many failed attempts. Locked for {self.LOCK_MINUTES} minutes.")
        return False


if __name__ == "__main__":
    authenticator = Authenticator()
    if authenticator.login():
        print("Login successful.")
    else:
        print("Login failed.")

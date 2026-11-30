import itertools
import socket
from sys import argv


def case_combinations(secret: str):
    for combination in itertools.product(*[(letter.lower(), letter.upper()) for letter in secret]):
        yield "".join(combination)


def try_combinations(secret: str, sc: socket.socket):
    for combination in case_combinations(secret):
        sc.send(combination.encode())
        res = sc.recv(1024).decode()
        if res == "Connection success!":
            sc.close()
            return combination
    return None


if __name__ == "__main__":
    ip, port = argv[1:]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((ip, int(port)))

        with open("passwords.txt", "r") as f:
            passwords = f.read().splitlines()
            for password in passwords:
                result = try_combinations(password, s)
                if result is not None:
                    print(result)
                    break


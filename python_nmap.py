import socket 
from colored import fg

main = fg('blue')
green = fg('green')
closed = fg('red')

print(main + "  ____        _   _                   _   _                       ")
print(main + " |  _ \ _   _| |_| |__   ___  _ __   | \ | |_ __ ___   __ _ _ __  ")
print(main + " | |_) | | | | __| '_ \ / _ \| '_ \  |  \| | '_ ` _ \ / _` | '_ \ ")
print(main + " |  __/| |_| | |_| | | | (_) | | | | | |\  | | | | | | (_| | |_) |")
print(main + " |_|    \__, |\__|_| |_|\___/|_| |_| |_| \_|_| |_| |_|\__,_| .__/ ")
print(main + "        |___/                                              |_|    ")
print("")
print(main + "Coded by shawty1 (github.com/sh4wty1)")
print("")

target = input('URL or IP: ')
print("Timeout is the response time of the website or url port, so the longer the timeout is, more accurate the result will be.")
print("Larger timeouts may take longer.")
timeout = float(input('Set timeout(0.1, 0.2, 0.3...) => '))
ports = open("ports.txt")
lines = ports.readlines()
for port in lines:
    port = int(port)
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(timeout)
    code = client.connect_ex((target, port))
    if code == 0:
        print(green + "#######")
        print(green + "OPEN", port)
        print(green + "#######")
    if code != 0:
        print(closed + "CLOSED", port)

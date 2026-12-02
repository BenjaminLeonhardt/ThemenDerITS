def decryptmessage(param):
    local_14 = 0x7b1
    retString = ""
    for char in param:
        local_14 = (local_14 * 7) % 0x10000;
        char = ord(char) - ((local_14%256) + (int(local_14//10)%256)  * -10)
        retString += chr(char%256)
    return retString

print(decryptmessage("Gtu.}’uj{fq!p{$"))
print(decryptmessage("%64[^ ]"))
print(decryptmessage("fhz4yhx|~g=5"))
print(decryptmessage("Ftyynjy*"))
print(decryptmessage("Zwvup("))

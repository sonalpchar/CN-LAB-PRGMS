# Error detecting code using CRC-CCITT (16-bit)
# Generator polynomial: x^16 + x^12 + x^5 + 1  ->  1 0001 0000 0010 0001
GENERATOR = "10001000000100001"

def xor(a, b):
    return ''.join('0' if a[i] == b[i] else '1' for i in range(1, len(b)))

def mod2div(dividend, divisor):
    n = len(divisor)
    temp = dividend[:n]
    pos = n
    while pos < len(dividend):
        if temp[0] == '1':
            temp = xor(divisor, temp) + dividend[pos]
        else:
            temp = xor('0' * n, temp) + dividend[pos]
        pos += 1
    temp = xor(divisor, temp) if temp[0] == '1' else xor('0' * n, temp)
    return temp                                   # 16-bit remainder

# ---------- Sender ----------
data = input("Enter the data bits to be transmitted: ")
padded = data + '0' * 16                          # append 16 zeros
crc = mod2div(padded, GENERATOR)
codeword = data + crc
print("CRC (16 bits)      :", crc)
print("Transmitted frame  :", codeword)

# ---------- Receiver ----------
received = input("\nEnter the received frame (press Enter if no error): ") or codeword
remainder = mod2div(received, GENERATOR)
print("Remainder at receiver:", remainder)
if '1' in remainder:
    print("Error detected in the received frame")
else:
    print("No error detected. Data accepted")

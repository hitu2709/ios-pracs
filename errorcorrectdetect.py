def generate_parity_bit(data):
    ones = data.count('1')
    return '0' if ones % 2 == 0 else '1'

def parity_check():
    sent = input("Enter sent data (binary): ")
    parity = generate_parity_bit(sent)
    print("Parity Bit:", parity)

    received = input("Enter received data (binary): ")
    if generate_parity_bit(sent) != generate_parity_bit(received):
        print("Error Detected!")
    else:
        print("No Error Detected.")

def crc_division(data, divisor):
    padded_data = data + '0' * (len(divisor) - 1)
    data_bits = list(padded_data)

    for i in range(len(data) ):
        if data_bits[i] == '1':
            for j in range(len(divisor)):
                data_bits[i + j] = str(int(data_bits[i + j]) ^ int(divisor[j]))

    return ''.join(data_bits[-(len(divisor) - 1):])

def crc_check():
    data = input("Enter sent data (binary): ")
    divisor = input("Enter generator polynomial (binary): ")

    crc = crc_division(data, divisor)
    print("CRC Code:", crc)

    received = input("Enter received data (binary): ")
    if received != data + crc:
        print("Error Detected!")
    else:
        print("No Error Detected.")

def hamming_check():
    code = input("Enter received Hamming Code: ")
    code = list(code)
    n = len(code)
    error_position = 0

    i = 0
    while 2 ** i < n + 1:
        pos = 2 ** i
        count = 0
        for j in range(pos - 1, n, 2 * pos):
            for k in range(j, min(j + pos, n)):
                if code[k] == '1':
                    count += 1
        if count % 2 != 0:
            error_position += pos
        i += 1

    if error_position != 0:
        print("Error at position:", error_position)
        code[error_position - 1] = '0' if code[error_position - 1] == '1' else '1'
        print("Corrected Code:", ''.join(code))
    else:
        print("No Error Detected.")

def main():
    while True:
        print("\n--- Error Detection and Correction Menu ---")
        print("1. Parity Check")
        print("2. CRC Check")
        print("3. Hamming Code Correction")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == '1':
            parity_check()
        elif choice == '2':
            crc_check()
        elif choice == '3':
            hamming_check()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

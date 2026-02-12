def is_valid_part(part):
    return check_int(part) and check_size(part) and check_leading_zero(part)

def check_int(number):
    try:
        int(number)
        return len(number)==3 or (len(number)==1)
    except ValueError:
        return False

def check_size(number):
    return 0<=int(number)<=255

def check_leading_zero(number):
    return len(number) == len( number.lstrip('0')) or int(number) == 0

def split_ip(ip):
    return ip.split('.')

def verify_part_count(part):
    if len(split_ip(part))==4:
        return True
    else:
        return False

def check_ip(ip):
    if verify_part_count(ip):
        for ip in split_ip(ip):
            if is_valid_part(ip) == False:
                print("Invalid ip address part: " + ip)
                return False
        return True

def decimal_to_binary(decimal):
    if decimal!=0:
        return (decimal_to_binary(decimal//2) + str(decimal%2))
    return ''


def binary_to_decimal(bin):
    if len(bin)!=0:
        return ( (2**( len(bin)-1 ) * int(bin[0]) ) + binary_to_decimal(bin[1:]) )
    else:
        return 0

def ip_to_binary(ip):
    if(check_ip(ip) == True):
        temp=''
        for p in split_ip(ip):
            temp+=ip_to_binary_addZero(p)+'.'
        return temp[:-1]
    else:
        return ip

def ip_to_binary_addZero(ip):
    temp=decimal_to_binary(int(ip))
    for i in range(8-len(temp)):
        temp='0'+temp
    return temp
def binary_to_ip(bin):
    temp=''
    for b in split_ip(bin):
        temp+=str(binary_to_decimal(b)) + '.'
    return temp[:-1]
def ip_convert(ip):
    try:
        check_ip(binary_to_ip(ip))
        return binary_to_ip(ip)
    except ValueError:
        return ip_to_binary()
    except TypeError:
        print("not valid ip address: " + ip)





# main()



print("end 10: ",decimal_to_binary(10) )
print("end 255: " , decimal_to_binary(255 ) )
print("emd 1: " , decimal_to_binary(1) )

print("end 10: ",binary_to_decimal("1010"))      # 10
print("end 255: " , binary_to_decimal("11111111"))  # 255
print("emd 1: " ,binary_to_decimal("1"))

print("1: " , ip_convert("192.168.1.1"))  # "11000000.10101000.00000001.00000001"
print("2: " , ip_to_binary("255.255.255.0"))  # "11111111.11111111.11111111.00000000"
print("3: " , ip_to_binary("256.1.1.1"))  # "Invalid IP address"

print("4: " , ip_convert("11000000.10101000.00000001.00000001"))
print("5: " , ip_to_binary("255.255.255.255"))

"""
temp=("192.168.1.1")

if verify_part_count(temp):
    for ip in split_ip(temp):
        if is_valid_part(ip)== False:
            print(ip + " is not a valid part")
        else:
            print(ip + " is valid")
"""

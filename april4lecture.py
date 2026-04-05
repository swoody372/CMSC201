"""
    little different than most cf our coding lectures

    three different number systems. Binary, hexadecimal, decimal
    really Binary <-> hex kind of the same thing
    decimal is the weird one

    how do we encode numbers inside of a computer?
        memory cell can be either on or off.
        distinguish 3.3V from 5 (on) V vs 1.67 vs 0 (off)
        bits are 0 or 1 they are modeled by the on/off state of a circuit
        we make everything out of bits
        eight bits in a row = byte

        0011 0111 1 byte = 8 bits (normally put a space between each 4 bit nibble)
        0101 0001 0101 0010 1001 1010 (24 bits)

    in decimal we have numbers like this:
    decimal = base 10 system, every digit is one more power of 10

    472 = 4 * 100 +7 * 10 + 2 * (10^0 = 1)
`   3855 = 3 * 10^3 + 8 *10^2 + 5 *10^1 + 5 *10^0

    notice that in decimal how many digits do we have? 10 digits 0-9
    no such thing as a 10 digit, what is this really? 1 digit 0 digit

    all the same in binary except base = 2
    binary digit = bit
    how many bits are there? 0 , 1, no such thing as 2

    1001b = 1 * 2^3 + 2^2 + 0 * 2^1 + 1 *2^0
    = 8 + 1 = 9d

    1001 (ambiguous)

    0101 = 1 * 2^0 + 0 * 2^1 + 1 * 2^2 + 0 * 2^3
    = 1 + 4 +0 = 5d

 128 64 32 16     8 4 2 1
    0 1 1 0      1 1 1 0

    64 + 32 + 8 + 4 + 2 = 110d

1001 1101
128 + 16 + 8 + 4 + 1 = 157

2048 1024 512 256
1     1    0   0     0111 1000
2048 + 1024 + 64 + 32 + 16 + 8 = 3072 + 96 + 24 = 3192

one last comment about binary.
    OS's are in 64 bits, what does that mean?
    1st meaning is that the registers in the processor contain 64 bit numbers
    2nd meaning is the address width is 64 bits

    we've done binary to decimal

    let's talk about converting from decimal to binary

    73

    go until the number is 0
        if the number is odd we add a 1 to the left side of the number
        if the number is even we add a 0 to the left side of the number

        number //= 2

        73 is odd == > 36 even == > 18 ==> 9 ==> 4 ==> 2 ==> 1
        0100 1001
        64 + 8 + 1 = 73 checks out

        182 into binary
        182 => 91=> 45 => 22 => 11 => 5 => 2 => 1
        1011 0110
        128 + 32 + 16 + 4 + 2

        3273 into binary
        3273 => 1636 => 818 => 409 => 204 => 102 => 51 => 25 => 12 => 6 => 3 => 1
        1100 1100 1001
        2048 + 1024 + 128 + 64 + 8 + 1

        477 to binary
        477 => 238 => 119 => 59 => 29 => 14 => 7 => 3 => 1
        0001 1101 1101
        256+128+64+16+8+4+1
"""
# always stores in binary
x = 57  # even though we wrote this number in decimal the computer doesn't know that


"""
what the fuck is hex

arent binary numbers long? yes
wouldnt it be nice to write in a compact form? hex will do it yes

hexadecimal is base 16
0,1,2,3,4,5,6,7,8,9,a,b,c,d,e,f

0000 0  1000 8 
0001 1  1001 9 
0010 2  1010 10 a 
0011 3  1011 11 b
0100 4  1100 12 c
0101 5  1101 13 d
0110 6  1110 14 e
0111 7  1111 15 f
rule for adding in binary is 1 + 1 = 0 and carry a 1

0xfffff <- programmer is setting every bit to 1
1111 1111 1111 1111 1111

0xaf53b -> binary
1010 1111 0101 0011 1011

binary <--> hex
1100 0110 0011 1010 0011 0000 1111
0xc63a30f
(the 0x are not really part of the number, they're a symbol that says
I am a hex)

0xc64
0xC64   capitalization does not matter
1100 0110 0100

converting from hex <-> dec
16's 1's
a4 convert that into decimal
10*16+4*1 = 164

256 16 1
3   f    2 into decimal
3 * 256 + 15 * 16 + 1 = 768 + 240 + 2 = 1010dec

4096 256 16 1
5    7   f  3 
5 * 4096 + 7 * 256 + 15 * 16 + 3 = 22515 

"""
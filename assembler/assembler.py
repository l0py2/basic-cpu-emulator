#!/usr/bin/env python3

from itertools import tee
from ctypes import c_uint16, c_int8
from sys import argv

from tokenizer import tokenize
from generator import Generator

def read_file(path):
    with open(path, 'r') as file:
        return file.read()

    return ''

def write_program_file(path, program):
    with open(path, 'wb') as file:
        for value in program:
            file.write(c_uint16(value))

if len(argv) < 3:
    print(f'Usage: {argv[0]} [input path] [output path]')
    exit(1)

# name: value
instructions = {
	'NOP' : 0b0000000 << 9,
	'LDI' : 0b0000001 << 9,
	'ADD' : 0b0000011 << 9,
	'SUB' : 0b0000100 << 9,
	'NEG' : 0b0000101 << 9,
	'MULT': 0b0000110 << 9,
	'DIV' : 0b0000111 << 9,
	'REM' : 0b0001000 << 9,
	'NOT' : 0b0001001 << 9,
	'AND' : 0b0001010 << 9,
	'OR'  : 0b0001011 << 9,
	'XOR' : 0b0001100 << 9,
	'SL'  : 0b0001101 << 9,
	'SR'  : 0b0001110 << 9,
	'JUMP': 0b0001111 << 9,
	'BREQ': 0b0010000 << 9,
	'BRNE': 0b0010001 << 9,
	'BRGT': 0b0010010 << 9,
	'BRLT': 0b0010011 << 9,
	'LDM' : 0b0010100 << 9,
	'SVM' : 0b0010101 << 9,
	'PUSH': 0b0010110 << 9,
	'POP' : 0b0010111 << 9,
	'CALL': 0b0011000 << 9,
	'RET' : 0b0011001 << 9
}

# name: instruction count
instruction_word_count = {
    'LDI': 2
}

# name: value
registers = {
    'R1': 0b000,
    'R2': 0b001,
    'R3': 0b010,
    'R4': 0b011,
    'R5': 0b100,
    'R6': 0b101,
    'R7': 0b110,
    'R8': 0b111
}

src = read_file(argv[1])

tokens = tokenize(src, instructions, registers)
generator = Generator(tokens, instructions, instruction_word_count, registers)
write_program_file(argv[2], generator.program)

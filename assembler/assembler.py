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
	'LDI' :         1 << 9,
	'ADD' :         2 << 9,
	'SUB' :         3 << 9,
	'NEG' :         4 << 9,
	'MULT':         5 << 9,
	'DIV' :         6 << 9,
	'REM' :         7 << 9,
	'NOT' :         8 << 9,
	'AND' :         9 << 9,
	'OR'  :        10 << 9,
	'XOR' :        11 << 9,
	'SL'  :        12 << 9,
	'SR'  :        13 << 9,
	'JUMP':        14 << 9,
	'BREQ':        15 << 9,
	'BRNE':        16 << 9,
	'BRGT':        17 << 9,
	'BRGE':        18 << 9,
	'BRLT':        19 << 9,
	'BRLE':        20 << 9,
	'LDM' :        21 << 9,
	'SVM' :        22 << 9,
	'PUSH':        23 << 9,
	'POP' :        24 << 9,
	'CALL':        25 << 9,
	'RET' :        26 << 9
}

# name: instruction count
instruction_word_count = {
    'LDI' : 2,
    'JUMP': 2,
    'BREQ': 2,
    'BRNE': 2,
    'BRGT': 2,
    'BRGE': 2,
    'BRLT': 2,
    'BRLE': 2,
    'CALL': 2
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

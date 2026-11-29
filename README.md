# Basic CPU ~~Emulator~~

## Thanks to

- [https://docs.python.org/3/library/re.html#writing-a-tokenizer](https://docs.python.org/3/library/re.html#writing-a-tokenizer)

## Single word instructions

### Format

**\[opcode 7 bits\] \[register Z 3 bits\] \[register Y 3 bits\] \[register X 3 bits\]**

### Other

| mnemonic | description  | result      | word count |
| -------- | ------------ | ----------- | ---------- |
| NOP      | no operation | PC = PC + 1 | 1          |

### Basic

| mnemonic | description                          | result   | word count |
| -------- | ------------------------------------ | -------- | ---------- |
| LDI      | load immediate to register           | RX = imm | 2          |

### Arithmetic

| mnemonic | description           | result       | word count |
| -------- | --------------------- | ------------ | ---------- |
| ADD      | add registers         | RX = RY + RZ | 1          |
| SUB      | subtract registers    | RX = RY - RZ | 1          |
| NEG      | unary negate register | RX = -RY     | 1          |
| MULT     | multiply registers    | RX = RY * RZ | 1          |
| DIV      | divide registers      | RX = RY / RZ | 1          |
| REM      | registers remainder   | RX = RY % RZ | 1          |

#### Bitwise

| mnemonic | description | result         | word count |
| -------- | ----------- | -------------- | ---------- |
| NOT      |             | RX = ~RY       | 1          |
| AND      |             | RX = RY & RZ   | 1          |
| OR       |             | RX = RY \| RZ  | 1          |
| XOR      |             | RX = RY ^ RZ   | 1          |
| SL       |             | RX = RY << RZ  | 1          |
| SR       |             | RX = RY >> RZ  | 1          |

### Branching

| mnemonic | description | result              | word count |
| -------- | ----------- | ------------------- | ---------- |
| JUMP     |             | PC = imm            | 2          |
| BREQ     |             | RX == RY ? PC = imm | 2          |
| BRNE     |             | RX != RY ? PC = imm | 2          |
| BRGT     |             | RX > RY ? PC = imm  | 2          |
| BRGE     |             | RX >= RY ? PC = imm | 2          |
| BRLT     |             | RX < RY ? PC = imm  | 2          |
| BRLE     |             | RX <= RY ? PC = imm | 2          |

### Memory

| mnemonic | description | result          | word count |
| -------- | ----------- | --------------- | ---------- |
| LDM      |             | RX = mem\[RY\]  | 1          |
| SVM      |             | mem\[RY\] = RX  | 1          |

### Stack

| mnemonic | description | result                                    | word count |
| -------- | ----------- | ----------------------------------------- | ---------- |
| PUSH     |             | mem\[SP\] = RX, SP = SP - 1               | 1          |
| POP      |             | SP = SP + 1, RX = mem\[SP\]               | 1          |
| CALL     |             | mem\[SP\] = PC + 1, SP = SP - 1, PC = imm | 2          |
| RET      |             | SP = SP + 1, PC = mem\[SP\]               | 1          |

## Assembler directives

| mnemonic | description                              |
| -------- | ---------------------------------------- |
| .DEF     | define a symbol                          |
| .RESERVE | create a block of memory filled with NOP |

## Registers

- R1
- R2
- R3
- R4
- R5
- R6
- R7
- R8

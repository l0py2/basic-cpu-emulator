#ifndef IS_H
#define IS_H

#include <stdint.h>
#include <unistd.h>

#define MEMORY_SIZE 65536 // 2^16 addresses
#define REGISTER_COUNT 8

typedef uint16_t word;

typedef enum {
	NOP  = 0b0000000 << 9,
	LDI  =         1 << 9,
	ADD  =         2 << 9,
	SUB  =         3 << 9,
	NEG  =         4 << 9,
	MULT =         5 << 9,
	DIV  =         6 << 9,
	REM  =         7 << 9,
	NOT  =         8 << 9,
	AND  =         9 << 9,
	OR   =        10 << 9,
	XOR  =        11 << 9,
	SL   =        12 << 9,
	SR   =        13 << 9,
	JUMP =        14 << 9,
	BREQ =        15 << 9,
	BRNE =        16 << 9,
	BRGT =        17 << 9,
	BRGE =        18 << 9,
	BRLT =        19 << 9,
	BRLE =        20 << 9,
	LDM  =        21 << 9,
	SVM  =        22 << 9,
	PUSH =        23 << 9,
	POP  =        24 << 9,
	CALL =        25 << 9,
	RET  =        26 << 9
} instruction;

typedef enum {
	R1 = 0b000,
	R2 = 1,
	R3 = 2,
	R4 = 3,
	R5 = 4,
	R6 = 5,
	R7 = 6,
	R8 = 7
} rx;

typedef struct {
	pid_t cpu_pid;
	word pc;
	word sp;
	word memory[MEMORY_SIZE];
	word registers[REGISTER_COUNT];
	int cycle_signal;
	int instructions_per_cycle;
} cpu_t;

#endif

#ifndef IS_H
#define IS_H

#include <stdint.h>
#include <unistd.h>

#define MEMORY_SIZE 65536 // 2^16 addresses
#define REGISTER_COUNT 8

typedef uint16_t word;

typedef enum {
	NOP  = 0b0000000 << 9,
	LDI  = 0b0000001 << 9,
	ADD  = 0b0000011 << 9,
	SUB  = 0b0000100 << 9,
	NEG  = 0b0000101 << 9,
	MULT = 0b0000110 << 9,
	DIV  = 0b0000111 << 9,
	REM  = 0b0001000 << 9,
	NOT  = 0b0001001 << 9,
	AND  = 0b0001010 << 9,
	OR   = 0b0001011 << 9,
	XOR  = 0b0001100 << 9,
	SL   = 0b0001101 << 9,
	SR   = 0b0001110 << 9,
	JUMP = 0b0001111 << 9,
	BREQ = 0b0010000 << 9,
	BRNE = 0b0010001 << 9,
	BRGT = 0b0010010 << 9,
	BRLT = 0b0010011 << 9,
	LDM  = 0b0010100 << 9,
	SVM  = 0b0010101 << 9,
	PUSH = 0b0010110 << 9,
	POP  = 0b0010111 << 9,
	CALL = 0b0011000 << 9,
	RET  = 0b0011001 << 9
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

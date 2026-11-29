.DEF TERMINAL_SIZE  1600

terminal:
	.RESERVE 1600 # 80x20 terminal
keyboard:
	.RESERVE 1

terminal_pointer:
	.RESERVE 1

start:
	CALL reset_terminal
main_loop:
	CALL get_key
	LDI R8 0
	BREQ R1 R8 skip
	CALL put_char
	CALL reset_keyboard
skip:
	JUMP main_loop

reset_terminal:
	CALL reset_keyboard

		LDI R1 32 # ' '
		LDI R4 1

		LDI R2 terminal
		LDI R3 TERMINAL_SIZE
		ADD R3 R3 R2
	clear_loop:
		SVM R1 R2
		ADD R2 R2 R4
		BRNE R2 R3 clear_loop

	RET

reset_keyboard:
	LDI R7 0
	LDI R8 keyboard
	SVM R7 R8

	RET

get_key:
	LDI R8 keyboard
	LDM R1 R8

	RET

put_char:
	LDI R8 terminal_pointer
	LDM R2 R8

	SVM R1 R2

	LDI R3 1
	ADD R2 R2 R3
	SVM R2 R8

	RET

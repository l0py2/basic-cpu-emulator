.DEF TERMINAL_SIZE  1600
.DEF DELAY 20000

terminal:
	.RESERVE 1600 # 80x20 terminal
keyboard:
	.RESERVE 1
terminal_pointer:
	.RESERVE 1
box_x:
	.RESERVE 1
box_y:
	.RESERVE 1

start:
	CALL reset_terminal

wait:
	CALL get_key
	LDI R8 0
	BREQ R1 R8 wait

main_loop:
	LDI R1 DELAY
	LDI R2 0
	LDI R3 -1

		JUMP dec_check
	dec_loop:
		ADD R1 R1 R3
	dec_check:
		BRNE R1 R2 dec_loop

	LDI R1 65
	CALL move_down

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

# (char: R1, x: R2, y: R3)
put_char_adv:
	LDI R8 terminal

	ADD R8 R8 R2

	LDI R7 80
	MULT R7 R7 R3

	ADD R8 R8 R7

	SVM R1 R8

	RET

move_down:
	LDI R1 32 # ' '

	LDI R2 box_x
	LDM R2 R2

	LDI R3 box_y
	LDM R3 R3

	CALL put_char_adv

	LDI R1 48 # '0'

	LDI R8 2
	ADD R2 R2 R8
	LDI R7 box_x
	SVM R2 R7

	LDI R8 1
	ADD R3 R3 R8
	LDI R7 box_y
	SVM R3 R7

	CALL put_char_adv

	RET

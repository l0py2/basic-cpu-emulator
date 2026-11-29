#include <stdio.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#include <ncurses.h>

#include "../cpu/is.h"

#define TERM_LINES 20
#define TERM_COLS 80
#define REFRESH_RATE_MS 100

static cpu_t *cpu = NULL;

static int term_max_lines = 0;
static int term_max_cols = 0;

void update_terminal();

int main(void) {
	int cpu_fd = shm_open("/basic-cpu-emu", O_RDWR, 0);

	if(cpu_fd < 0) {
		printf("Failed to open shared memory object\n");
		return 1;
	}

	cpu = mmap(NULL, sizeof(cpu_t), PROT_READ | PROT_WRITE, MAP_SHARED, cpu_fd, 0);
	close(cpu_fd);

	if(cpu == MAP_FAILED) {
		printf("Failed to map shared memory\n");
		return 1;
	}

	cpu->instructions_per_cycle = REFRESH_RATE_MS * 1000;
	cpu->cycle_signal = 1;

	initscr();

	cbreak();
	noecho();
	keypad(stdscr, TRUE);
	curs_set(0);
	timeout(REFRESH_RATE_MS);

	getmaxyx(stdscr, term_max_lines, term_max_cols);

	if(term_max_lines < TERM_LINES) {
		endwin();
		printf("Not enough lines in the terminal\n");
		return 1;
	}

	if(term_max_cols < TERM_COLS) {
		endwin();
		printf("Not enough columns in the terminal\n");
		return 1;
	}

	int key;

	for(;;) {
		cpu->cycle_signal = 1;

		update_terminal();

		key = getch();

		if(key != ERR) {
			cpu->memory[TERM_COLS * TERM_LINES] = (char) key;
		}
	}

	return 0;
}

void update_terminal() {
	for(int i = 0; i < TERM_COLS; i++) {
		for(int j = 0; j < TERM_LINES; j++) {
			mvprintw(j, i, "%c", (char) (0x00ff & cpu->memory[i + (TERM_COLS * j)]));
		}
	}
}

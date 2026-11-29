ASSEMBLER := assembler/assembler.py
OUT_DIR := out
OUT := debug-cpu auto-cpu display terminal

CFLAGS := -Wall

all: $(OUT)

clean:
	$(RM) -r $(OUT_DIR) $(OUT)

view-%: $(OUT_DIR)/%.bin
	hexdump -x $<

run-%: $(OUT_DIR)/%.bin auto-cpu
	./auto-cpu $<

debug-%: $(OUT_DIR)/%.bin debug-cpu
	./debug-cpu $<

debug-cpu: $(OUT_DIR)/debug-cpu.o $(OUT_DIR)/cpu-ui.o $(OUT_DIR)/cpu-core.o
	$(CC) `pkg-config --libs ncurses` -o $@ $^

auto-cpu: $(OUT_DIR)/auto-cpu.o $(OUT_DIR)/cpu-core.o
	$(CC) -o $@ $^

display: $(OUT_DIR)/display.o
	$(CC) `pkg-config --libs raylib` -o $@ $^

terminal: $(OUT_DIR)/terminal.o
	$(CC) `pkg-config --libs ncurses` -o $@ $^

$(OUT_DIR)/debug-cpu.o: cpu/debug-cpu.c cpu/is.h cpu/cpu-ui.h cpu/cpu-core.h
$(OUT_DIR)/auto-cpu.o: cpu/auto-cpu.c cpu/is.h cpu/cpu-core.h

$(OUT_DIR)/cpu-core.o: cpu/cpu-core.c cpu/is.h
$(OUT_DIR)/cpu-ui.o: cpu/cpu-ui.c cpu/is.h

$(OUT_DIR)/display.o: devices/display.c cpu/is.h
$(OUT_DIR)/terminal.o: devices/terminal.c cpu/is.h

$(OUT_DIR)/%.o: */%.c | $(OUT_DIR)
	$(CC) $(CFLAGS) -c -o $@ $<

$(OUT_DIR)/%.bin: examples/%.s assembler/assembler.py | $(OUT_DIR)
	./assembler/assembler.py $< $@

$(OUT_DIR):
	mkdir -p $(OUT_DIR)

.NOTINTERMEDIATE: $(OUT_DIR)/%.bin
.PHONY: all clean run run-example view-example

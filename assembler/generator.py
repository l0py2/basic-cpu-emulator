class Generator:
    def __init__(self, tokens, instructions, instruction_word_count, registers):
        self.tokens = tokens
        self.instructions = instructions
        self.instruction_word_count = instruction_word_count
        self.registers = registers

        self.iterator = 0
        self.symbols = {}
        self.program = []

        self.generate_symbol_table()
        self.generate_program()

    def peek_token(self):
        return self.tokens[self.iterator]

    def consume_token(self):
        return_token = self.tokens[self.iterator]
        self.iterator += 1
        return return_token

    def consume_n_tokens(self, n):
        self.iterator += n - 1
        return_token = self.tokens[self.iterator]
        self.iterator += 1
        return return_token

    def consume_value(self):
        value_token = self.consume_token()

        match value_token.type:
            case 'ID':
                value = self.symbols[value_token.value]
            case 'NUMBER':
                value = value_token.value
            case _:
                value = 0

        return value

    def consume_register(self):
        register_token = self.consume_token()

        return self.registers[register_token.value]

    def generate_symbol_table(self):
        self.iterator = 0
        current_address = 0

        current_token = self.consume_token()
        while current_token.type != 'END':
            match current_token.type:
                case 'LABEL':
                    self.symbols[current_token.value] = current_address
                    current_token = self.consume_token()
                case 'INSTRUCTION':
                    current_address += self.instruction_word_count.get(current_token.value, 1)
                    current_token = self.consume_token()
                case 'DIRECTIVE':
                    match current_token.value:
                        case 'DEF':
                            symbol_id = self.consume_token().value
                            symbol_value = self.consume_token().value
                            self.symbols[symbol_id] = symbol_value
                            current_token = self.consume_token()
                        case 'RESERVE':
                            current_address += self.consume_value()
                            current_token = self.consume_token()
                        case _:
                            current_token = self.consume_token()
                case _:
                    current_token = self.consume_token()

    def generate_program(self):
        self.iterator = 0
        current_address = 0

        current_token = self.consume_token()
        while current_token.type != 'END':
            match current_token.type:
                case 'LABEL':
                    current_token = self.consume_token()
                case 'DIRECTIVE':
                    match current_token.value:
                        case 'DEF':
                            current_token = self.consume_n_tokens(3)
                        case 'RESERVE':
                            for i in range(self.consume_token().value):
                                self.program.append(self.instructions['NOP'])
                                current_address += 1

                            current_token = self.consume_token()
                        case _:
                            raise RuntimeError(
                                f'"{current_token.value}({current_token.type})"'
                                + f' invalid directive on line {current_token.line}'
                            )
                case 'INSTRUCTION':
                    mnemonic = current_token.value

                    match mnemonic:
                        case 'NOP':
                            self.program.append(self.instructions['NOP'])
                        case 'LDI':
                            self.program.append(
                                self.instructions['LDI']
                                | self.consume_register()
                            )

                            self.program.append(self.consume_value())
                        case 'ADD':
                            self.program.append(
                                self.instructions['ADD']
                                | self.consume_register()
                                | self.consume_register() << 3
                                | self.consume_register() << 6
                            )
                        case 'SUB':
                            self.program.append(
                                self.instructions['SUB']
                                | self.consume_register()
                                | self.consume_register() << 3
                                | self.consume_register() << 6
                            )
                        case 'MULT':
                            self.program.append(
                                self.instructions['MULT']
                                | self.consume_register()
                                | self.consume_register() << 3
                                | self.consume_register() << 6
                            )
                        case 'DIV':
                            self.program.append(
                                self.instructions['DIV']
                                | self.consume_register()
                                | self.consume_register() << 3
                                | self.consume_register() << 6
                            )
                        case 'JUMP':
                            self.program.append(self.instructions['JUMP'])
                            self.program.append(self.consume_value())
                        case 'BREQ':
                            self.program.append(
                                self.instructions['BREQ']
                                | self.consume_register()
                                | self.consume_register() << 3
                            )
                            self.program.append(self.consume_value())
                        case 'BRNE':
                            self.program.append(
                                self.instructions['BRNE']
                                | self.consume_register()
                                | self.consume_register() << 3
                            )
                            self.program.append(self.consume_value())
                        case 'BRGE':
                            self.program.append(
                                self.instructions['BRGE']
                                | self.consume_register()
                                | self.consume_register() << 3
                            )
                            self.program.append(self.consume_value())
                        case 'LDM':
                            self.program.append(
                                self.instructions['LDM']
                                | self.consume_register()
                                | self.consume_register() << 3
                            )
                        case 'SVM':
                            self.program.append(
                                self.instructions['SVM']
                                | self.consume_register()
                                | self.consume_register() << 3
                            )
                        case 'CALL':
                            self.program.append(self.instructions['CALL'])
                            self.program.append(self.consume_value())
                        case 'RET':
                            self.program.append(self.instructions['RET'])
                        case _:
                            raise RuntimeError(f'Unknown instruction "{current_token.value}"')

                    current_address += self.instruction_word_count.get(mnemonic, 1)
                    current_token = self.consume_token()
                case _:
                    raise RuntimeError(
                        f'"{current_token.value}({current_token.type})"'
                        + f' invalid token on line {current_token.line}'
                    )


def get_register(register):
    return int(register.strip().upper()[1:])


def assemble_instruction(line):
    parts = line.replace(",", "").split()
    instruction = parts[0].upper()

    if instruction == "ADD":
        rd = get_register(parts[1])
        rs1 = get_register(parts[2])
        rs2 = get_register(parts[3])
        machine_code = rs1 | (rs2 << 2) | (rd << 4)

    elif instruction == "SUB":
        rd = get_register(parts[1])
        rs1 = get_register(parts[2])
        rs2 = get_register(parts[3])
        machine_code = rs1 | (rs2 << 2) | (rd << 4) | (1 << 6)

    elif instruction == "LD":
        rd = get_register(parts[1])
        base = get_register(parts[2])
        offset = int(parts[3])
        machine_code = base | (rd << 4) | (1 << 7) | ((offset & 0x7F) << 9)

    elif instruction == "ST":
        rs = get_register(parts[1])
        base = get_register(parts[2])
        offset = int(parts[3])
        machine_code = base | (rs << 2) | (1 << 8) | ((offset & 0x7F) << 9)

    else:
        raise ValueError("Unknown instruction: " + instruction)

    return machine_code


def main():
    with open("demo.asm", "r") as file:
        instructions = file.readlines()

    with open("demo.hex", "w") as file:
        file.write("v2.0 raw\n")

        for line in instructions:
            if line.strip() == "":
                continue

            machine_code = assemble_instruction(line)
            file.write(format(machine_code, "04X") + "\n")

    print("Assembly completed!")
    print("Output saved to demo.hex")


if __name__ == "__main__":
    main()

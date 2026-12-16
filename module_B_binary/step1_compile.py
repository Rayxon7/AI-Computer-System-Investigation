# STEP 1: compile each C program and save the machine instructions as text.
# You need gcc and objdump (Linux). The finished files are already in the
# "assembly" folder, so on Windows or Mac you can skip this step.
#
# O0 = no optimization (code stays close to the C source)
# O2 = optimization (the compiler rewrites the code to be faster)
import os
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def get_assembly(c_file, level):
    """Compile one program and return only the part called 'target'."""
    with tempfile.TemporaryDirectory() as folder:
        binary = os.path.join(folder, "program")
        subprocess.run(["gcc", "-" + level, "-fcf-protection=none", c_file, "-o", binary], check=True)
        text = subprocess.run(["objdump", "-d", "--no-show-raw-insn", binary],
                              check=True, capture_output=True, text=True).stdout
    lines = []
    inside = False
    for line in text.splitlines():
        if line.endswith("<target>:"):
            inside = True
        elif inside and line.strip() == "":
            break
        if inside:
            lines.append(line)
    return "\n".join(lines) + "\n"


def main():
    for name in sorted(os.listdir(os.path.join(HERE, "programs"))):
        for level in ["O0", "O2"]:
            assembly = get_assembly(os.path.join(HERE, "programs", name), level)
            new_name = name.replace(".c", "") + "_" + level + ".txt"
            with open(os.path.join(HERE, "assembly", new_name), "w") as file:
                file.write(assembly)
    print("Saved assembly files")


if __name__ == "__main__":
    main()

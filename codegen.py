class CodeGenerator:
    def __init__(self, tree):
        self.tree = tree
        self.data = []
        self.text = []
        self.variables = {}
        self.arrays = {}
        self.functions = {}
        self.temp = 0
        self.label = 0
        self.current_function = None
        self.return_label = None

    def emit(self, line): self.text.append("    " + line)
    def new_temp(self):
        r = f"$t{self.temp % 10}"
        self.temp += 1
        return r
    def new_label(self, prefix="L"):
        self.label += 1
        return f"{prefix}{self.label}"

    def generate(self):
        top = []
        for item in self.tree.children:
            if item.kind == "function":
                self.functions[item.value] = item
            else:
                top.append(item)
        self.data = [".data"]
        self.text = [".text", ".globl main", "main:"]
        self.variables = {}
        self.arrays = {}
        for stmt in top: self.statement(stmt)
        self.emit("li $v0, 10")
        self.emit("syscall")
        for name, fn in self.functions.items():
            self.current_function = name
            self.variables = {}
            params, body = fn.children
            self.return_label = self.new_label("RET")
            self.text.append(f"{name}:")
            for i, p in enumerate(params):
                self.variables[p] = p
                self.data.append(f"{p}: .word 0")
                self.emit(f"sw $a{i}, {p}")
            self.statement(body)
            self.emit("li $v0, 0")
            self.text.append(f"{self.return_label}:")
            self.emit("jr $ra")
        return "\n".join(self.data + [""] + self.text) + "\n"

    def declare(self, name):
        if name not in self.variables and name not in self.arrays:
            self.variables[name] = name
            self.data.append(f"{name}: .word 0")

    def expression(self, n):
        if n.kind == "number":
            r = self.new_temp(); self.emit(f"li {r}, {n.value}"); return r
        if n.kind == "var":
            if n.value not in self.variables: raise ValueError(f"Line {n.line}: undeclared variable '{n.value}'")
            r = self.new_temp(); self.emit(f"lw {r}, {n.value}"); return r
        if n.kind == "index":
            if n.value not in self.arrays: raise ValueError(f"Line {n.line}: '{n.value}' is not a declared array")
            idx = self.expression(n.children[0]); off = self.new_temp(); self.emit(f"sll {off}, {idx}, 2")
            addr = self.new_temp(); self.emit(f"la {addr}, {n.value}"); self.emit(f"add {addr}, {addr}, {off}")
            r = self.new_temp(); self.emit(f"lw {r}, 0({addr})"); return r
        if n.kind == "unary":
            a = self.expression(n.children[0]); r = self.new_temp()
            self.emit(f"sub {r}, $zero, {a}" if n.value == "-" else f"sltiu {r}, {a}, 1")
            return r
        if n.kind == "binary":
            a = self.expression(n.children[0]); b = self.expression(n.children[1]); r = self.new_temp()
            ops = {"+":"add", "-":"sub", "*":"mul", "<":"slt", ">":"sgt",
                   "<=":"sle", ">=":"sge", "==":"seq", "!=":"sne",
                   "&&":"and", "||":"or"}
            op = ops[n.value]
            if op in ("sgt", "sle", "sge", "seq", "sne"):
                self.emit(f"{op} {r}, {a}, {b}")
            else: self.emit(f"{op} {r}, {a}, {b}")
            return r
        if n.kind == "ternary":
            cond = self.expression(n.children[0]); otherwise = self.new_label()
            end = self.new_label(); result = self.new_temp()
            self.emit(f"beq {cond}, $zero, {otherwise}")
            yes = self.expression(n.children[1]); self.emit(f"move {result}, {yes}"); self.emit(f"j {end}")
            self.text.append(f"{otherwise}:")
            no = self.expression(n.children[2]); self.emit(f"move {result}, {no}")
            self.text.append(f"{end}:"); return result
        if n.kind == "call":
            if n.value not in self.functions: raise ValueError(f"Line {n.line}: unknown function '{n.value}'")
            args = [self.expression(a) for a in n.children]
            if len(args) > 4: raise ValueError("At most four function arguments are supported")
            for i, a in enumerate(args): self.emit(f"move $a{i}, {a}")
            self.emit(f"jal {n.value}")
            r = self.new_temp(); self.emit(f"move {r}, $v0"); return r
        raise ValueError(f"Line {n.line}: unsupported expression {n.kind}")

    def condition_branch_false(self, n, target):
        v = self.expression(n); self.emit(f"beq {v}, $zero, {target}")

    def statement(self, n):
        if n is None: return
        if n.kind == "block":
            for s in n.children: self.statement(s)
        elif n.kind == "decl":
            self.declare(n.value)
            if n.children:
                v = self.expression(n.children[0]); self.emit(f"sw {v}, {n.value}")
        elif n.kind == "array_decl":
            size_node = n.children[0]
            if size_node.kind != "number" or size_node.value <= 0:
                raise ValueError(f"Line {n.line}: array size must be a positive integer constant")
            if n.value in self.variables or n.value in self.arrays:
                raise ValueError(f"Line {n.line}: duplicate declaration '{n.value}'")
            self.arrays[n.value] = size_node.value
            self.data.append(f"{n.value}: .space {size_node.value * 4}")
        elif n.kind == "assign":
            target, rhs = n.children; v = self.expression(rhs)
            if target.kind == "var":
                if target.value not in self.variables: raise ValueError(f"Line {n.line}: undeclared variable '{target.value}'")
                self.emit(f"sw {v}, {target.value}")
            elif target.kind == "index":
                if target.value not in self.arrays: raise ValueError(f"Line {n.line}: undeclared array '{target.value}'")
                idx = self.expression(target.children[0]); off = self.new_temp(); self.emit(f"sll {off}, {idx}, 2")
                addr = self.new_temp(); self.emit(f"la {addr}, {target.value}"); self.emit(f"add {addr}, {addr}, {off}")
                self.emit(f"sw {v}, 0({addr})")
        elif n.kind == "print":
            v = self.expression(n.children[0]); self.emit(f"move $a0, {v}")
            self.emit("li $v0, 1"); self.emit("syscall")
            self.emit("li $a0, 10"); self.emit("li $v0, 11"); self.emit("syscall")
        elif n.kind == "if":
            cond, yes, no = n.children; otherwise = self.new_label(); end = self.new_label()
            self.condition_branch_false(cond, otherwise); self.statement(yes); self.emit(f"j {end}")
            self.text.append(f"{otherwise}:")
            if no: self.statement(no)
            self.text.append(f"{end}:")
        elif n.kind == "while":
            start = self.new_label(); end = self.new_label()
            self.text.append(f"{start}:"); self.condition_branch_false(n.children[0], end)
            self.statement(n.children[1]); self.emit(f"j {start}"); self.text.append(f"{end}:")
        elif n.kind == "for":
            init, cond, update, body = n.children
            self.statement(init)
            start = self.new_label(); end = self.new_label()
            self.text.append(f"{start}:"); self.condition_branch_false(cond, end)
            self.statement(body); self.statement(update); self.emit(f"j {start}"); self.text.append(f"{end}:")
        elif n.kind == "return":
            if not self.current_function: raise ValueError(f"Line {n.line}: return outside a function")
            v = self.expression(n.children[0]); self.emit(f"move $v0, {v}"); self.emit(f"j {self.return_label}")
        else:
            raise ValueError(f"Line {n.line}: unsupported statement {n.kind}")

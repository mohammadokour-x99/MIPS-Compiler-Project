from dataclasses import dataclass
from lexer import tokenize

@dataclass
class Node:
    kind: str
    line: int
    value: object = None
    children: list = None

class Parser:
    def __init__(self, source):
        self.tokens = tokenize(source)
        self.pos = 0

    @property
    def t(self):
        return self.tokens[self.pos]

    def take(self, kind=None, value=None):
        tok = self.t
        if kind and tok.kind != kind:
            self.error(f"expected {kind}, found {tok.value or tok.kind}")
        if value and tok.value != value:
            self.error(f"expected {value!r}, found {tok.value!r}")
        self.pos += 1
        return tok

    def accept(self, kind=None, value=None):
        if (kind is None or self.t.kind == kind) and (value is None or self.t.value == value):
            return self.take()
        return None

    def error(self, message):
        raise SyntaxError(f"Line {self.t.line}: {message}")

    def parse(self):
        items = []
        while self.t.kind != "EOF":
            if self.t.kind == "INT" and self.tokens[self.pos + 1].kind == "ID" and self.tokens[self.pos + 2].value == "(":
                items.append(self.function())
            else:
                items.append(self.statement())
        return Node("program", 1, children=items)

    def function(self):
        line = self.take("INT").line
        name = self.take("ID").value
        self.take(value="(")
        params = []
        if not self.accept(value=")"):
            while True:
                self.take("INT")
                params.append(self.take("ID").value)
                if self.accept(value=")"): break
                self.take(value=",")
        body = self.block()
        return Node("function", line, name, [params, body])

    def block(self):
        line = self.take(value="{").line
        statements = []
        while self.t.value != "}":
            if self.t.kind == "EOF": self.error("missing '}'")
            statements.append(self.statement())
        self.take(value="}")
        return Node("block", line, children=statements)

    def statement(self):
        tok = self.t
        if tok.kind == "INT":
            self.take("INT")
            name = self.take("ID").value
            if self.accept(value="["):
                size = self.expression()
                self.take(value="]")
                self.take(value=";")
                return Node("array_decl", tok.line, name, [size])
            init = self.expression() if self.accept(value="=") else None
            self.take(value=";")
            return Node("decl", tok.line, name, [init] if init else [])
        if self.accept("IF"):
            self.take(value="("); cond = self.expression(); self.take(value=")")
            yes = self.block()
            no = self.block() if self.accept("ELSE") else None
            return Node("if", tok.line, children=[cond, yes, no])
        if self.accept("WHILE"):
            self.take(value="("); cond = self.expression(); self.take(value=")")
            return Node("while", tok.line, children=[cond, self.block()])
        if self.accept("FOR"):
            self.take(value="(")
            init = self.simple_for_part(";")
            self.take(value=";")
            cond = self.expression()
            self.take(value=";")
            update = self.simple_for_part(")")
            self.take(value=")")
            return Node("for", tok.line, children=[init, cond, update, self.block()])
        if self.accept("RETURN"):
            expr = self.expression(); self.take(value=";")
            return Node("return", tok.line, children=[expr])
        if self.accept("PRINT"):
            self.take(value="("); expr = self.expression(); self.take(value=")")
            self.take(value=";")
            return Node("print", tok.line, children=[expr])
        if tok.value == "{":
            return self.block()
        expr = self.expression()
        if isinstance(expr, Node) and expr.kind in ("var", "index") and self.accept(value="="):
            rhs = self.expression()
            self.take(value=";")
            return Node("assign", tok.line, children=[expr, rhs])
        self.error("expected an assignment or statement")

    def simple_for_part(self, end):
        if self.t.value == end:
            return None
        if self.t.kind == "INT":
            self.take("INT")
            name = self.take("ID").value
            init = self.expression() if self.accept(value="=") else None
            return Node("decl", self.t.line, name, [init] if init else [])
        target = self.expression()
        if self.accept(value="="):
            return Node("assign", target.line, children=[target, self.expression()])
        return target

    PRECEDENCE = {"||":1, "&&":2, "==":3, "!=":3, "<":3, ">":3, "<=":3, ">=":3,
                  "+":4, "-":4, "*":5}

    def expression(self, min_prec=1):
        tok = self.t
        if self.accept(value="-"):
            left = Node("unary", tok.line, "-", [self.expression(6)])
        elif self.accept(value="!"):
            left = Node("unary", tok.line, "!", [self.expression(6)])
        elif self.accept(value="("):
            left = self.expression()
            self.take(value=")")
        elif tok.kind == "NUMBER":
            self.take("NUMBER"); left = Node("number", tok.line, int(tok.value))
        elif tok.kind == "ID":
            self.take("ID")
            if self.accept(value="("):
                args = []
                if not self.accept(value=")"):
                    while True:
                        args.append(self.expression())
                        if self.accept(value=")"): break
                        self.take(value=",")
                left = Node("call", tok.line, tok.value, args)
            elif self.accept(value="["):
                index = self.expression(); self.take(value="]")
                left = Node("index", tok.line, tok.value, [index])
            else:
                left = Node("var", tok.line, tok.value)
        else:
            self.error("expected expression")

        while self.t.value in self.PRECEDENCE and self.PRECEDENCE[self.t.value] >= min_prec:
            op = self.take().value
            prec = self.PRECEDENCE[op]
            right = self.expression(prec + 1)
            left = Node("binary", tok.line, op, [left, right])
        if min_prec == 1 and self.accept(value="?"):
            yes = self.expression()
            self.take(value=":")
            no = self.expression()
            left = Node("ternary", tok.line, children=[left, yes, no])
        return left

def parse(source):
    return Parser(source).parse()

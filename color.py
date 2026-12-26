class Color:
    def __init__(self, r, g, b):
        self.r = int(r)
        self.g = int(g)
        self.b = int(b)

    def to_hex(self):
        return f"#{self.r:02x}{self.g:02x}{self.b:02x}"

    def to_lua(self, name):
        return f'{name}="{self.to_hex()}"'

    def to_rasi(self, name):
        return f"{name}: {self.to_hex()};"

    def to_css(self, name):
        return f"@define-color {name} {self.to_hex()};"

class TokenType:
    def __init__(self, name: str, regex: str) -> None:
        self.name: str = name
        self.regex: str = regex


class Token:
    def __init__(self, tokenType: TokenType, value: any) -> None:
        self.tokenType: TokenType = tokenType
        self.value: any = value

Очередное ископаемое с Google диска, которое хорошенько так завалялось. Здесь я, видимо, хотел сделать ассистента по типу Яндекс Алисы, но что-то пошло не так

# Проект "Великий Адам" ● Project AdamAI
Искуственный интелект с именем Адам, созданный в корпоративных целях для управления различными системами и данными.

___

### Используемые технологии
- Python

___

### Структура
```mermaid
erDiagram
    ADAM ||--|{ STT : Voice
    STT ||--|{ Lexer : Text
    Token ||--|{ Lexer : Class
    TokenList ||--|{ Lexer : TokenList
    TokenList }|--|| TokenType : Class
    Lexer ||--|{ Parser : TokenList
    Lexer ||..|{ LongTermMemory : TokenValue
    Parser ||--|{ Executor : NodeList
    Parser ||..|{ ShortTermMemory : Value
    Parser ||..|{ LongTermMemory : Value
    Node ||--|{ Parser : Class
    Executor }|--|{ OS : Managing
    Executor ||--|{ TTS : Text
    Executor ||..|{ ShortTermMemory : Value
    ADAM }|--|| TTS : Voice
```
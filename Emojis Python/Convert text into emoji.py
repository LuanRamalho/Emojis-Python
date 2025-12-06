import emoji

def text_to_emoji(text):
    """
    Converte aliases de emoji em texto (ex: :snake:) para o caractere emoji real.
    A linguagem "alias" é usada para reconhecer os aliases padrão do tipo ":nome:".
    """
    return emoji.emojize(text, language="alias")

# Exemplo de uso
text = "I love Python :snake:"
print(text_to_emoji(text))

input()
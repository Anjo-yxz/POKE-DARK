class Pokemon:
    def __init__(self, nome: str, tipo: str, hp: int, id: int, habi: str):
        self.nome = nome
        self.tipo = tipo
        self.hp = hp
        self.id = id
        self.habilidade = habi

    def __str__(self):
        return (
            f"Nome: {self.nome}\n"
            f"Tipo(s): {self.tipo}\n"
            f"HP: {self.hp}\n"
            f"ID: {self.id}\n"
            f"Habilidade(s): {self.habilidade}"
        )

    def __repr__(self):
        return f"<Pokemon {self.nome} (id={self.id})>"
import json
from pathlib import Path


class Produto:
    """Representa um produto de uma loja com nome, preço e quantidade."""

    def __init__(self, nome: str, preco: float, quantidade: int) -> None:
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def to_dict(self) -> dict:
        """Converte os atributos do objeto para um dicionário serializável."""
        return {
            "nome": self.nome,
            "preco": self.preco,
            "quantidade": self.quantidade,
        }

    @classmethod
    def from_dict(cls, dados: dict) -> "Produto":
        """Reconstrói um objeto Produto a partir de um dicionário."""
        return cls(
            nome=dados["nome"],
            preco=dados["preco"],
            quantidade=dados["quantidade"],
        )

    def __str__(self) -> str:
        return (
            f"Produto(nome='{self.nome}', "
            f"preco=R$ {self.preco:.2f}, "
            f"quantidade={self.quantidade})"
        )


def main() -> None:
    arquivo_json = Path(__file__).resolve().parent / "produto.json"

    # 2. Criar um objeto da classe Produto
    produto_original = Produto(
        nome="Teclado Mecânico",
        preco=299.90,
        quantidade=15,
    )

    # 3. Serializar os atributos do objeto para JSON
    dados_json = json.dumps(
        produto_original.to_dict(),
        indent=4,
        ensure_ascii=False,
    )

    # 4. Salvar os dados em um arquivo chamado produto.json
    with open(arquivo_json, "w", encoding="utf-8") as arquivo:
        arquivo.write(dados_json)

    # 5. Ler o arquivo e desserializar os dados
    with open(arquivo_json, "r", encoding="utf-8") as arquivo:
        dados_recuperados = json.load(arquivo)

    # 6. Criar um novo objeto Produto com os dados recuperados
    produto_reconstruido = Produto.from_dict(dados_recuperados)

    # 7. Exibir os dados do objeto reconstruído
    print("Dados do produto reconstruído a partir de produto.json:")
    print(f"Nome: {produto_reconstruido.nome}")
    print(f"Preço: R$ {produto_reconstruido.preco:.2f}")
    print(f"Quantidade: {produto_reconstruido.quantidade}")
    print(f"Representação: {produto_reconstruido}")
    print(f"Mesma instância que o original? {produto_original is produto_reconstruido}")


if __name__ == "__main__":
    main()

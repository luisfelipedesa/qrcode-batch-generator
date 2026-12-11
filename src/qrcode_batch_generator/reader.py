import csv
from dataclasses import dataclass
from pathlib import Path

#Criar uma classe para parametrizar a leitura dos objetos

@dataclass(frozen=True)
class QRCodeReader: #Atributos necessários para a leitura do QRCode
    plataforma: str
    url: str
    categoria: str

#Criar uma função de retorno do Qrcode
def ler_linhas(csv_path: Path) -> list[QRCodeReader]:
    resultado = []
    with open(csv_path, "r", encoding="utf-8", newline="") as file:

        #Limpar os dados e retornar uma lista de objetos
        for campos in csv.reader(file, delimiter=";"):
            campos_limpos = [campo.strip() for campo in campos]
            if len(campos_limpos) != 3: # Verifica se a linha possui 3 campos, caso contrário, ignora a linha
                continue
            plataforma, url, categoria = campos_limpos
            resultado.append(QRCodeReader(plataforma, url, categoria.lower()))
    return resultado

#Caminho de leitura do CSV e teste da função (só roda se o arquivo for executado direto)
if __name__ == "__main__":
    for reader in ler_linhas(Path("data/links.csv")):
        print(f"Lendo QRCode {reader}")

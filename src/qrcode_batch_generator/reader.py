from dataclasses import dataclass
from pathlib import Path

#Criar uma classe para parametrizar a leitura dos objetos

@dataclass(frozen=True)
class QRCodeReader: #Atributos necessários para a leitura do QRCode
    plataforma: str
    url: str 
    categoria: str

#Criar uma função de retorno do Qrcode
def ler_linhas(csv_path: "data.links.csv") -> list[QRCodeReader]:
    with open(csv_path, "r") as file:
        linhas = file.readlines()

#Limpar os dados e retornar uma lista de objetos
    resultado = []
    for linha in linhas:
         campos = linha.split(";")
         campos_limpos = [campo.strip() for campo in campos]
         plataforma, url, categoria = campos_limpos
         resultado.append(QRCodeReader(plataforma, url, categoria.lower()))
    return resultado

   
for reader in ler_linhas("data/links.csv"):
        print(f"Lendo QRCode {reader}")

#Caminho de leitura do CSV
csv_path = Path("data/links.csv")

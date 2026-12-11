from http import client

from app.db.local import LocalDataBase
from app.models.client import Client, ClientCreateUpdate

class ClientRepository():
    def __init__(self, banco_de_dados: LocalDataBase):
        self.db = banco_de_dados

    async def list_client(self) -> list[Client]:
        with self.db.conect() as conexao:
            cursor = conexao.cursor()
            cursor.execute('SELECT id, nome, email, telefone FROM clientes')
            linhas = cursor.fetchall()
            clients = [
                Client(id_=linha[0], nome=linha[1], email=linha[2], telefone=linha[3])
                for linha in linhas
            ]
            return clients

    async def get_client(self, client_id: int) -> Client | None:
        with self.db.conect() as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                'SELECT id, nome, email, telefone FROM clientes WHERE id = ?',
                (client_id,),
            )
            linha = cursor.fetchone()
            if linha:
                return Client(id_=linha[0], nome=linha[1], email=linha[2], telefone=linha[3])
        return None

    async def create_client(self, client: ClientCreateUpdate)-> Client | None:
        with self.db.conect() as conexao:
                cursor = conexao.cursor()
                cursor.execute(
                    'INSERT INTO clientes (nome, email, telefone) VALUES (?,?,?)',
                    (client.nome, client.email, client.telefone),
                )
                client_id = cursor.lastrowid
                return Client(id_=client_id, nome=client.nome, email=client.email, telefone=client.telefone)

    async def update_client(self, client_id, client: ClientCreateUpdate) -> Client | None:
        with self.db.conect() as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                'UPDATE clientes SET nome = ?, email = ?, telefone = ? WHERE id = ?',
                (client.nome, client.email, client.telefone, client_id),
            )
            if cursor.rowcount == 0:
                return None
            
            return Client(id_=client_id, nome=client.nome, email=client.email, telefone=client.telefone)

    async def delete_client(self, client_id: int) -> bool:
        with self.db.conect() as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                'DELETE FROM clientes WHERE id = ?',
                (client_id,),
            )
            return cursor.rowcount > 0

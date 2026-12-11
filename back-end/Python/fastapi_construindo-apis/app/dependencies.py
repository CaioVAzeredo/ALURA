from typing import Annotated
from fastapi import Depends

from app.db.local import LocalDataBase
from app.db.client_repository import ClientRepository

banco_de_dados = LocalDataBase()

def get_db() -> LocalDataBase:
    return banco_de_dados

def get_client_repository(local_database: Annotated[LocalDataBase, Depends(get_db)]) -> ClientRepository:
    return ClientRepository(local_database)
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from app.models.client import Client, ClientCreateUpdate
from app.db.client_repository import ClientRepository
from app.dependencies import get_client_repository

router = APIRouter(
    prefix='/clients'
)

CLIENT_LIST = [Client(id_=1, nome="Raphael", email="raphael@rossi.com", telefone="991144223344"),
                    Client(id_=2, nome="Caio", email="caio@viana.com", telefone="846155223355")]

@router.get('/', response_model=list[Client], status_code=201)
async def listar_clientes(client_repository: Annotated[ClientRepository, Depends(get_client_repository)]):
    return await client_repository.list_client()

@router.get('/{client_id}', response_model=Client | None)
async def get_client_by_one(client_id: int, 
                    client_repository: Annotated[ClientRepository, Depends(get_client_repository)]):
    client = await client_repository.get_client(client_id)

    if not client: 
        raise HTTPException(status_code=404, detail='Client not found')

    return client


@router.post('/', status_code=201)
async def create_client(client:ClientCreateUpdate, client_repository: Annotated[ClientRepository, Depends(get_client_repository)]):
    return await client_repository.create_client(client)

@router.put('/{client_id}', response_model=Client | None)
async def update_client(
    client_id: int,
    client: ClientCreateUpdate,
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)]):
    
    updated_client = await client_repository.update_client(client_id, client)
    if not updated_client:
        raise HTTPException(status_code=404, detail='Client not found')
    return updated_client

@router.delete('/{client_id}', status_code=204)
async def delete_client(client_id: str, 
                        client_repository: Annotated[ClientRepository, Depends(get_client_repository)]):
    success = await client_repository.delete_client(client_id)
    if not success:
        raise HTTPException(status_code=404, detail='Client not found')
    return success
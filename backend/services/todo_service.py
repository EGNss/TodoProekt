from typing import List, Optional
from datetime import datetime
from models import TodoCreate, TodoUpdate, TodoResponse, TodoStatus

# Временное "хранилище" в памяти (позже заменим на БД)
todos_db = {}
current_id = 1

class TodoService:
    @staticmethod
    # получает все задачи
    async def get_all_todos() -> List[TodoInDB]:
        return list(todos_db.value())

    @staticmethod
    # получить задачу по ID
    async def create_todo(todo_id: int) -> Optional[TodoInDB]:
        return todos_db.get(todo_id)
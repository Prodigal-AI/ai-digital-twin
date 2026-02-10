from psycopg_pool import ConnectionPool
from langgraph.checkpoint.postgres import PostgresSaver

class CheckpointerFactory:
    """
    Factory to create and manage Postgres checkpointers for LangGraph persistence.
    """
    _pool: ConnectionPool = None

    @classmethod
    def get_checkpointer(cls, db_url: str) -> PostgresSaver:
        if cls._pool is None:
            # Create a connection pool if it doesn't exist
            cls._pool = ConnectionPool(conninfo=db_url, max_size=20)
        
        # Create the checkpointer using the pool
        # Note: In a real app, you'd want to handle pool lifecycle better
        checkpointer = PostgresSaver(cls._pool)
        
        # Ensure the schema exists (migrations)
        # checkpointer.setup() is usually called once or automatically
        return checkpointer

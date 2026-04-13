from app.db.create_pool import get_connection_pool

async def get_connection():
    connection = await get_connection_pool().acquire()

    return connection


async def release_connection(connection):
    await get_connection_pool().release(connection)
    

async def close_all_connections():
    await get_connection_pool().close()


def open_and_close_connection(func):
    # the decorator in which to wrap the functions of working with the database
    async def wrapper(*args, **kwargs):
        connection = await get_connection()
        try:
            kwargs['connection'] = connection
            result = await func(*args, **kwargs)
            return result
        except Exception as e:
            raise
        finally:
            await release_connection(connection)

    return wrapper


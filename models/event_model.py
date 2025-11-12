from database.db_connection import get_connection

# =============== CREATE ===============
def create_event(**kwargs):
    """
        Cria um novo evento no banco de dados.
        Exemplo de uso:
        create_event(name="Python Day", date="2025-06-01", theme="IA")
    """
    conn, cursor = get_connection()
    try:
        cursor.execute("""
                    INSERT INTO events (name, date, theme)
                    VALUES (:name, :date, :theme)
                    """,kwargs)
        conn.commit()
        print("evento criado com sucesso!")

    except Exception as e:
        print("Erro ao criar evento:", {e})
    finally:
        conn.close()

# =============== READ ===============
def list_events():
    """
    Lista todos os eventos cadastrados no banco de dados.
    """
    conn, cursor = get_connection()
    cursor.execute("SELECT * FROM events")
    eventos = cursor.fetchall()
    conn.close()
    return eventos

# =============== UPDATE ===============
def update_event(event_id, **kwargs):
    """"
        atuliza os dados de um evento existente no banco de dados.
    """
    conn, cursor = get_connection()
    campos =  ",".join([f"{col}=:{col}" for col in kwargs.keys()])
    
    sql = f"{"UPDATE events SET {campos} WHERRE id=:id"}"
    kwargs["id"] = event_id

    try:
        cursor.execute(sql,kwargs)
        conn.commit()
        print("Evento atualizado com sucesso!")
    except Exception as e:
        print("Erro ao atualizar evento:", {e}) 
    finally:
        conn.close()


#============ DELETE ===============
def delete_event(event_id):
    """
    Deleta um evento do banco de dados pelo seu ID.
    """
    conn, cursor = get_connection()
    try:
        cursor.execute("DELETE FROM events WHERE id=?", (event_id,))
        conn.commit()
        print("Evento {event_id} deletado  com sucesso!")
    except Exception as e:
        print("Erro ao deletar evento:", {e})
    finally:
        conn.close()
        

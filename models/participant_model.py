from database.db_connection import get_connection

# ============ CREATE ============
def create_participant(**kwargs):
    """
    Cadastra um novo participante.
    Exemplo:
        create_participant(full_name="Lucas Sobral", email="lucas@email.com", preferences="IA, Web")
    """
    conn, cursor = get_connection()
    try:
        cursor.execute("""
            INSERT INTO participants (full_name, email, preferences)
            VALUES (:full_name, :email, :preferences)
        """, kwargs)
        conn.commit()
        print(f"Participante '{kwargs.get('full_name')}' criado com sucesso!")
    except Exception as e:
        print(f"Erro ao criar participante: {e}")
    finally:
        conn.close()

# ============ READ ============
def list_participants():
    """
    Retorna todos os participantes cadastrados.
    """
    conn, cursor = get_connection()
    cursor.execute("SELECT * FROM participants")
    data = cursor.fetchall()
    conn.close()
    return data

# ============ UPDATE ============
def update_participant(participant_id, **kwargs):
    """
    Atualiza os dados de um participante.
    """
    conn, cursor = get_connection()
    campos = ", ".join([f"{col}=:{col}" for col in kwargs.keys()])
    kwargs["id"] = participant_id

    try:
        cursor.execute(f"UPDATE participants SET {campos} WHERE id=:id", kwargs)
        conn.commit()
        print(f"Participante ID {participant_id} atualizado com sucesso!")
    except Exception as e:
        print(f"Erro ao atualizar participante: {e}")
    finally:
        conn.close()

# ============ DELETE ============
def delete_participant(participant_id):
    """
    Remove um participante do banco de dados.
    """
    conn, cursor = get_connection()
    try:
        cursor.execute("DELETE FROM participants WHERE id=?", (participant_id,))
        conn.commit()
        print(f"Participante ID {participant_id} removido.")
    except Exception as e:
        print(f"Erro ao deletar participante: {e}")
    finally:
        conn.close()

# ============ RELACIONAMENTO ============
def add_participant_to_event(event_id, participant_id):
    """
    Inscreve um participante em um evento,
    evitando duplicatas (mesmo participante no mesmo evento).
    """
    conn, cursor = get_connection()
    try:
        
        cursor.execute("""
            SELECT 1 FROM event_participants
            WHERE event_id = ? AND participant_id = ?
        """, (event_id, participant_id))
        already_exists = cursor.fetchone()

        if already_exists:
            print(" Participante já está inscrito neste evento.")
            return False 

        cursor.execute("""
            INSERT INTO event_participants (event_id, participant_id)
            VALUES (?, ?)
        """, (event_id, participant_id))
        conn.commit()
        print(f"Participante {participant_id} inscrito no evento {event_id}.")
        return True

    except Exception as e:
        print(f"Erro ao inscrever participante: {e}")
        return False
    finally:
        conn.close()

def list_participants_by_event(event_id):
    """
    Lista todos os participantes de um determinado evento.
    """
    conn, cursor = get_connection()
    cursor.execute("""
        SELECT p.id, p.full_name, p.email
        FROM participants p
        JOIN event_participants ep ON p.id = ep.participant_id
        WHERE ep.event_id = ?
    """, (event_id,))
    participantes = cursor.fetchall()
    conn.close()
    return participantes

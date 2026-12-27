
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.database import get_connection

from datetime import datetime
from psycopg.errors import ForeignKeyViolation

app = FastAPI(title="Equipment Maintenance Tracker")


@app.get("/")
def home():
    return {"message": "Equipment Maintenance Tracker API is running"}


#Equipment

@app.get("/equipment")
def get_equipment():
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT
                        "equipment_id",
                        "name",
                        "model",
                        "location",
                        "operational_status"
                    FROM "Equipment"
                    ORDER BY "equipment_id";
                """)
                rows = cursor.fetchall()

        equipment = []
        for row in rows:
            equipment.append({
                "equipment_id": row[0],
                "name": row[1],
                "model": row[2],
                "location": row[3],
                "operational_status": row[4]
            })

        return equipment

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve equipment"
        ) from error


@app.get("/equipment/{equipment_id}")
def get_equipment_by_id(equipment_id: int):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT
                        "equipment_id",
                        "name",
                        "model",
                        "location",
                        "operational_status"
                    FROM "Equipment"
                    WHERE "equipment_id" = %s;
                """, (equipment_id,))
                row = cursor.fetchone()

        if row is None:
            raise HTTPException(
                status_code=404,
                detail="Equipment not found"
            )

        return {
            "equipment_id": row[0],
            "name": row[1],
            "model": row[2],
            "location": row[3],
            "operational_status": row[4]
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve equipment"
        ) from error

class EquipmentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=32)
    model: str = Field(min_length=1, max_length=32)
    location: str = Field(min_length=1, max_length=32)
    operational_status: Literal[
        "Operational", "Under Maintenance", "Out of Order"
    ]

@app.post("/equipment", status_code=201)
def create_equipment(equipment: EquipmentCreate):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO "Equipment"
                        ("name", "model", "location", "operational_status")
                    VALUES (%s, %s, %s, %s)
                    RETURNING "equipment_id";
                """, (
                    equipment.name,
                    equipment.model,
                    equipment.location,
                    equipment.operational_status
                ))
                row = cursor.fetchone()

            connection.commit()

        return {"equipment_id": row[0]}


    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Failed to create equipment"
        ) from error


@app.put("/equipment/{equipment_id}")
def update_equipment(equipment_id: int, equipment: EquipmentCreate):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE "Equipment"
                    SET "name" = %s,
                        "model" = %s,
                        "location" = %s,
                        "operational_status" = %s
                    WHERE "equipment_id" = %s
                    RETURNING "equipment_id";
                """, (
                    equipment.name,
                    equipment.model,
                    equipment.location,
                    equipment.operational_status,
                    equipment_id
                ))
                row = cursor.fetchone()

            if row is None:
                raise HTTPException(
                    status_code=404,
                    detail="Equipment not found"
                )

            connection.commit()

        return {"equipment_id": row[0], "message": "Equipment updated"}

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Failed to update equipment"
        ) from error



@app.delete("/equipment/{equipment_id}")
def delete_equipment(equipment_id: int):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    DELETE FROM "Equipment"
                    WHERE equipment_id = %s
                    RETURNING equipment_id
                """, (equipment_id,))

                row = cursor.fetchone()

                if row is None:
                    raise HTTPException(
                        status_code=404,
                        detail="Equipment not found"
                    )

            connection.commit()

        return {"message": "Equipment deleted successfully"}

    except ForeignKeyViolation:
        raise HTTPException(
            status_code=409,
            detail="Equipment has linked requests"
        )

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to delete equipment"
        )

# Requests

@app.get("/requests")
def get_requests():
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT request_id, equipment_id, problem_description,
                           category, priority, status
                    FROM "Request"
                    ORDER BY request_id
                """)
                rows = cursor.fetchall()

            requests = []                    

            for row in rows:
                requests.append({
                    "request_id": row[0],
                    "equipment_id": row[1],
                    "problem_description": row[2],
                    "category": row[3],
                    "priority": row[4],
                    "status": row[5]
                })

            return requests
        
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve requests"
        )

@app.get("/requests/{request_id}")
def get_request_by_id(request_id: int):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT request_id, equipment_id, problem_description,
                           category, priority, status
                    FROM "Request"
                    WHERE request_id = %s
                """, (request_id,))

                row = cursor.fetchone()

                if row is None:
                    raise HTTPException(
                        status_code=404,
                        detail="Request not found"
                    )

                return {
                    "request_id": row[0],
                    "equipment_id": row[1],
                    "problem_description": row[2],
                    "category": row[3],
                    "priority": row[4],
                    "status": row[5]
                }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve request"
        )

class RequestCreate(BaseModel):
    equipment_id: int
    problem_description: str = Field(min_length=1)
    category: str = Field(min_length=1)
    priority: Literal["Low", "Medium", "High"]
    status: str = Field(min_length=1)

@app.post("/requests", status_code=201)
def create_request(request: RequestCreate):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO "Request" (
                        equipment_id, problem_description,
                        category, priority, status
                    )
                    VALUES (%s, %s, %s, %s, %s)
                    RETURNING request_id, equipment_id,
                              problem_description, category,
                              priority, status
                """, (
                    request.equipment_id,
                    request.problem_description,
                    request.category,
                    request.priority,
                    request.status
                ))

                row = cursor.fetchone()

            connection.commit()

        return {
            "request_id": row[0],
            "equipment_id": row[1],
            "problem_description": row[2],
            "category": row[3],
            "priority": row[4],
            "status": row[5]
        }

    except ForeignKeyViolation:
        raise HTTPException(
            status_code=409,
            detail="Equipment ID does not exist"
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to create request"
        )

@app.put("/requests/{request_id}")
def update_request(request_id: int, request: RequestCreate):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE "Request"
                    SET equipment_id = %s,
                        problem_description = %s,
                        category = %s,
                        priority = %s,
                        status = %s
                    WHERE request_id = %s
                    RETURNING request_id, equipment_id,
                              problem_description, category,
                              priority, status
                """, (
                    request.equipment_id,
                    request.problem_description,
                    request.category,
                    request.priority,
                    request.status,
                    request_id
                ))

                row = cursor.fetchone()

                if row is None:
                    raise HTTPException(
                        status_code=404,
                        detail="Request not found"
                    )

            connection.commit()

        return {
            "request_id": row[0],
            "equipment_id": row[1],
            "problem_description": row[2],
            "category": row[3],
            "priority": row[4],
            "status": row[5]
        }

    except HTTPException:
        raise

    except ForeignKeyViolation:
        raise HTTPException(
            status_code=409,
            detail="Equipment ID does not exist"
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to update request"
        )



@app.delete("/requests/{request_id}")
def delete_request(request_id: int):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    DELETE FROM "Request"
                    WHERE request_id = %s
                    RETURNING request_id
                """, (request_id,))

                row = cursor.fetchone()

                if row is None:
                    raise HTTPException(
                        status_code=404,
                        detail="Request not found"
                    )

            connection.commit()

        return {"message": "Request deleted successfully"}

    except HTTPException:
        raise

    except ForeignKeyViolation:
        raise HTTPException(
            status_code=409,
            detail="Request has linked actions"
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to delete request"
        )

#Actions

@app.get("/actions")
def get_actions():
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT action_id, request_id, technician_name,
                           action_description, action_date
                    FROM "Action"
                    ORDER BY action_id
                """)
                rows = cursor.fetchall()

                actions = []

                for row in rows:
                    actions.append({
                        "action_id": row[0],
                        "request_id": row[1],
                        "technician_name": row[2],
                        "action_description": row[3],
                        "action_date": row[4]
                    })

        return actions

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve actions"
        )

@app.get("/actions/{action_id}")
def get_action_by_id(action_id: int):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT action_id, request_id, technician_name,
                           action_description, action_date
                    FROM "Action"
                    WHERE action_id = %s
                """, (action_id,))

                row = cursor.fetchone()

                if row is None:
                    raise HTTPException(
                        status_code=404,
                        detail="Action not found"
                    )

                return {
                    "action_id": row[0],
                    "request_id": row[1],
                    "technician_name": row[2],
                    "action_description": row[3],
                    "action_date": row[4]
                }

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve action"
        )

class ActionCreate(BaseModel):
    request_id: int
    technician_name: str = Field(min_length=1, max_length=32)
    action_description: str = Field(min_length=1, max_length=225)
    action_date: datetime


@app.post("/actions", status_code=201)
def create_action(action: ActionCreate):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO "Action" (
                        request_id, technician_name,
                        action_description, action_date
                    )
                    VALUES (%s, %s, %s, %s)
                    RETURNING action_id
                """, (
                    action.request_id,
                    action.technician_name,
                    action.action_description,
                    action.action_date
                ))

                row = cursor.fetchone()
                connection.commit()

                return {"action_id": row[0]}

    except ForeignKeyViolation:
        raise HTTPException(
            status_code=409,
            detail="Request not found"
        )
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to create action"
        )

@app.put("/actions/{action_id}")
def update_action(action_id: int, action: ActionCreate):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE "Action"
                    SET request_id = %s,
                        technician_name = %s,
                        action_description = %s,
                        action_date = %s
                    WHERE action_id = %s
                    RETURNING action_id
                """, (
                    action.request_id,
                    action.technician_name,
                    action.action_description,
                    action.action_date,
                    action_id
                ))

                row = cursor.fetchone()

                if row is None:
                    raise HTTPException(
                        status_code=404,
                        detail="Action not found"
                    )

                connection.commit()
                return {"action_id": row[0], "message": "Action updated"}

    except HTTPException:
        raise
    except ForeignKeyViolation:
        raise HTTPException(
            status_code=409,
            detail="Request not found"
        )
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to update action"
        )

@app.delete("/actions/{action_id}")
def delete_action(action_id: int):
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    DELETE FROM "Action"
                    WHERE action_id = %s
                    RETURNING action_id
                """, (action_id,))

                row = cursor.fetchone()

                if row is None:
                    raise HTTPException(
                        status_code=404,
                        detail="Action not found"
                    )

                connection.commit()

                return {
                    "action_id": row[0],
                    "message": "Action deleted"
                }

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to delete action"
        )

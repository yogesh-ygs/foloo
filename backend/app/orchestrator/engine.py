
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from app.models.task import Task
from app.models.agent import Agent


def execute_task(task_id: str, db: Session):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return None

    if task.status not in ["assigned", "created"]:
        raise ValueError(f"Task cannot execute from status: {task.status}")

    task.status = "in_progress"
    db.commit()

    assignments = task.assigned_agents or []

    if len(assignments) < 3:
        task.status = "failed"
        task.result = {
            "error": "Three agents are required for this workflow.",
            "available_agents": len(assignments)
        }
        db.commit()
        return task

    outputs = []

    roles = [
        {
            "role": "researcher",
            "instruction": "Collect and structure relevant information."
        },
        {
            "role": "analyst",
            "instruction": "Analyze the research findings and identify insights."
        },
        {
            "role": "writer",
            "instruction": "Create a final report from the analysis."
        }
    ]

    for index, role_data in enumerate(roles):
        assignment = assignments[index]

        agent = db.query(Agent).filter(
            Agent.id == assignment["agent_id"]
        ).first()

        if not agent or agent.status != "active":
            task.status = "failed"
            task.result = {
                "error": f"Agent unavailable: {assignment['agent_id']}"
            }
            db.commit()
            return task

        previous_output = outputs[-1]["output"] if outputs else None

        output = {
            "agent_id": agent.id,
            "agent_name": agent.name,
            "role": role_data["role"],
            "instruction": role_data["instruction"],
            "input": previous_output,
            "output": (
                f"{role_data['role'].title()} processed task: "
                f"{task.title}. "
                f"Description: {task.description}. "
                f"Previous output: {previous_output or 'No previous output'}"
            )
        }

        outputs.append(output)

    task.status = "completed"
    task.result = {
        "task_id": task.id,
        "workflow": "researcher_analyst_writer",
        "agent_outputs": outputs,
        "completed_at": datetime.now(timezone.utc).isoformat()
    }

    db.commit()
    db.refresh(task)

    return task
